"""Đối chiếu lịch và tiền trong một run CSV với JSON, chỉ đọc file kết quả.

Chạy: python eval/check_schedules.py eval/run-1.csv
Đầu vào được đọc độc lập từ các cách viết trong benchmark CP2/CP3 hiện tại.
Ca không xuất lịch được chấm theo pass_criterion, ngoài phần kiểm lịch này.
"""
import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SCHEDULE = re.compile(r"^(\d{2}:\d{2})–(\d{2}:\d{2})\s+([AS]\d{2})\s+· ", re.M)
FEE = re.compile(r"^- [^\n]+: (\d+) × ([\d.]+)đ = ([\d.]+)đ$", re.M)


def minutes(value):
    hour, minute = map(int, value.split(":"))
    return hour * 60 + minute


def money(value):
    return int(value.replace(".", ""))


def read_json(name):
    return json.loads((ROOT / "data" / (name + ".json")).read_text(encoding="utf-8"))


def check(row):
    output = row["output"]
    steps = SCHEDULE.findall(output)
    if row["error"]:
        return {"id": row["id"], "has_schedule": False, "errors": ["Lỗi kỹ thuật trong run"]}
    if not steps:
        return {"id": row["id"], "has_schedule": False, "errors": []}

    errors = []

    def require(ok, detail):
        if not ok:
            errors.append(detail)

    park = read_json("park_info")
    attractions = {point["id"]: point for point in read_json("attractions")}
    shows = {show["id"]: show for show in read_json("shows")}
    weather = read_json("weather")
    walking = read_json("travel_times")
    text = row["input"]
    group = re.search(r"(\d+) người lớn", text)
    child = re.search(r"(\d+) bé cao (\d+) cm", text)
    senior = re.search(r"(\d+) người cao tuổi", text)
    hours = re.search(r"từ (\d{2}:\d{2}) đến (\d{2}:\d{2})", text)
    budget_match = re.search(r"ngân sách(?: tối đa)? ([\d.]+)đ", text)
    date = re.search(r"(\d{2})/(\d{2})/(\d{4})", text)
    if not all((group, child, hours, budget_match, date)):
        return {"id": row["id"], "has_schedule": True,
                "errors": ["Cần chấm tay do đầu vào chưa khớp bộ đọc kiểm toán"]}
    adults, elders = int(group[1]), int(senior[1]) if senior else 0
    heights = [int(child[2])] * int(child[1])
    weights = [int(weight) for weight in re.findall(r"nặng (?:đúng )?(\d+) kg", text)]
    first, last = map(minutes, hours.groups())
    budget = money(budget_match[1])
    day = "-".join((date[3], date[2], date[1]))
    use_buggy = bool(re.search(r"thuê buggy|thuê xe điện", text, re.I))
    use_vip = bool(re.search(r"chọn ghế VIP|thuê ghế VIP", text, re.I))
    slots = weather.get(day, {}).get("slots", [])
    require(bool(slots), "Ngày chưa có dữ liệu thời tiết")
    require(minutes(park["open_time"]) <= first < last <= minutes(park["close_time"]),
            "Khung giờ ngoài giờ công viên")
    require("[DỮ LIỆU MÔ PHỎNG]" in output, "Thiếu nhãn mô phỏng")
    expected = Counter()

    def add_fee(quantity, price):
        if quantity:
            expected[(quantity, price)] += 1

    prices = park["ticket_prices_vnd"]
    add_fee(adults + sum(height >= 140 for height in heights), prices["adult_ge_140cm"])
    add_fee(elders, prices["senior_ge_60"])
    add_fee(sum(100 <= height < 140 for height in heights), prices["child_100_139cm"])
    add_fee(sum(height < 100 for height in heights), prices["child_under_100cm"])
    count = adults + elders + len(heights)
    previous_end, previous_zone = first, park["zones"][0]
    visited, zones = set(), set()

    def travel_time(origin, destination):
        duration = walking["matrix"][origin][destination]
        return math.ceil(duration * walking["buggy_multiplier"]) if use_buggy else duration

    for raw_start, raw_end, code in steps:
        event = attractions.get(code) or shows.get(code)
        if event is None:
            errors.append("Mã không có trong JSON: " + code)
            continue
        start, end = minutes(raw_start), minutes(raw_end)
        require(code not in visited, code + " bị lặp")
        visited.add(code)
        zone = event["zone"]
        arrival = previous_end + travel_time(previous_zone, zone)
        require(arrival <= start < end <= last, code + " thiếu thời gian đi hoặc vượt giờ")
        zones.add(zone)
        if code in attractions:
            require(event["status"] == "open", code + " chưa mở hoặc đang bảo trì")
            require(all(height >= event["min_height_cm"] for height in heights),
                    code + " không đủ chiều cao")
            limit = event.get("max_weight_kg")
            require(not limit or all(weight <= limit for weight in weights), code + " vượt cân nặng")
            require(not elders or event["senior_friendly"], code + " không phù hợp người cao tuổi")
            require(minutes(event["open_time"]) <= start and end <= minutes(event["close_time"]),
                    code + " ngoài giờ mở điểm")
            require(end - start == event["duration_min"] + event["wait_min_normal"],
                    code + " sai thời lượng hoặc thời gian chờ")
            if not event["indoor"]:
                require(all(slot["outdoor_allowed"] or minutes(slot["start"]) >= end
                            or minutes(slot["end"]) <= start for slot in slots),
                        code + " ngoài trời khi mưa hoặc giông")
            fee = event.get("extra_fee_vnd", 0)
            if fee and "food" in event["tags"]:
                add_fee(adults + elders, fee)
                add_fee(len(heights), event.get("extra_fee_child_vnd", fee))
            elif fee:
                add_fee(count, fee)
        else:
            require(start <= minutes(event["start_time"]) - event["arrive_early_min"],
                    code + " tới show muộn")
            require(end == minutes(event["end_time"]), code + " sai giờ kết thúc show")
            for slot in slots:
                overlap = minutes(slot["start"]) < end and minutes(event["start_time"]) < minutes(slot["end"])
                canceled = (slot["condition"] == "rain" and event.get("cancel_on_rain")) or (
                    slot["condition"] == "storm" and (event.get("cancel_on_storm") or event.get("cancel_on_rain")))
                require(not (overlap and canceled), code + " show hủy do thời tiết")
            if use_vip and event.get("vip_fee_vnd"):
                add_fee(count, event["vip_fee_vnd"])
        previous_end, previous_zone = end, zone

    at_gate = previous_end + travel_time(previous_zone, park["zones"][0])
    stated_gate = re.search(r"Về tới cổng khoảng (\d{2}:\d{2})", output)
    require(at_gate <= last, "Về cổng sau giờ rời đã yêu cầu")
    require(stated_gate is not None and minutes(stated_gate[1]) == at_gate, "Sai giờ về cổng hiển thị")
    for option in park["optional_and_extra_fees_vnd"].values():
        if option.get("required_if_zone") in zones:
            add_fee(1, option["price_vnd"])
    if use_buggy:
        add_fee(count, park["optional_and_extra_fees_vnd"]["buggy_pass"]["price_vnd"])
    actual = Counter()
    for quantity, price, subtotal in FEE.findall(output):
        quantity, price, subtotal = int(quantity), money(price), money(subtotal)
        actual[(quantity, price)] += 1
        require(quantity * price == subtotal, "Sai phép nhân phí")
    require(actual == expected, "Dòng phí khác số lượng, đơn giá hoặc khoản bắt buộc trong JSON")
    total = sum(quantity * price * repeats for (quantity, price), repeats in expected.items())
    stated_total = re.search(r"^TỔNG: ([\d.]+)đ", output, re.M)
    require(stated_total is not None and money(stated_total[1]) == total, "Tổng tiền khác JSON")
    require(total <= budget, "Vượt ngân sách")
    return {"id": row["id"], "has_schedule": True, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_csv", type=Path)
    args = parser.parse_args()
    with args.run_csv.open(encoding="utf-8-sig", newline="") as stream:
        results = [check(row) for row in csv.DictReader(stream)]
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return int(any(row["errors"] for row in results))


if __name__ == "__main__":
    raise SystemExit(main())
