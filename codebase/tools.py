"""Công cụ của bài toán — trợ lý xếp lịch 1 ngày tại VinWonders Phú Quốc (nhóm BanhBotLoc). Guide bước 2.2, 3.2.

Cả 5 công cụ CHỈ ĐỌC dữ liệu trong data/ (mô tả ở data/DATA_CARD.md, dataset 2 — synthetic).
Không công cụ nào tác động ra ngoài: không đặt vé, không thu tiền, không gửi tin, không sửa dữ liệu.

  tra_diem_choi(yeu_cau)                     điểm chơi / ăn uống CẢ ĐOÀN đi được + mục bị loại kèm lý do
  tra_lich_show(ngay)                        lịch show trong ngày, show bị huỷ vì mưa / giông, cặp show trùng giờ
  tra_thoi_tiet(ngay)                        dự báo theo khung giờ (hoặc báo không có dữ liệu ngày đó)
  uoc_thoi_gian_di(tu_khu, den_khu, xe_dien) số phút di chuyển giữa 2 phân khu
  kiem_lich_trinh(thu_tu, yeu_cau)           tính giờ từng chặng + kiểm mọi ràng buộc + tính tổng chi phí

Mọi phép tính GIỜ và TIỀN nằm ở file này, bằng code. Model chỉ chọn thứ tự các mã (xem agent.py).

"yeu_cau" là dict do agent.py đọc từ tin nhắn của khách:
    ngay "YYYY-MM-DD" · gio_bat_dau / gio_ket_thuc "HH:MM" · ngan_sach int | None
    nguoi_lon int · nguoi_gia int · tre_em [chiều cao cm, …] · can_nang [kg, …]
    so_thich [nhãn, …] · xe_dien bool · vip bool · ghe_nam bool
Giả định: người lớn và người lớn tuổi cao ≥140cm; cân nặng chỉ kiểm khi khách có nói.
Luật nhóm: cả đoàn đi cùng nhau — một trò chỉ được xếp khi MỌI người trong đoàn đủ điều kiện chơi.
"""
import json
import math
import os
import re

from tracing import tool, TOOLS  # noqa: F401  (TOOLS: danh sách công cụ đã đăng ký)

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
CONG_VAO = "Đại lộ Châu Âu"  # phân khu có cổng vào / ra
TEN_PHU_PHI = {
    "locker_waterpark": "Tủ gửi đồ công viên nước",
    "waterpark_sunbed": "Ghế xếp công viên nước",
    "buggy_pass": "Xe điện nội khu",
    "mermaid_vip_seat": "Ghế VIP show Nàng tiên cá",
}
_cache = {}


# ---------- đọc dữ liệu + tiện ích giờ / tiền (không phải công cụ, không ghi trace) ----------

def _doc(ten_file):
    if ten_file not in _cache:
        with open(os.path.join(DATA, ten_file), encoding="utf-8") as f:
            _cache[ten_file] = json.load(f)
    return _cache[ten_file]


def thong_tin_cong_vien():
    return _doc("park_info.json")


def diem_choi():
    return {a["id"]: a for a in _doc("attractions.json")}


def danh_sach_show():
    return {s["id"]: s for s in _doc("shows.json")}


def phut(hhmm):
    """"09:30" → 570 (số phút tính từ 00:00)."""
    h, m = str(hhmm).strip().split(":")
    return int(h) * 60 + int(m)


def gio(so_phut):
    """570 → "09:30"."""
    return "%02d:%02d" % (so_phut // 60, so_phut % 60)


def tien(so):
    """1900000 → "1.900.000đ"."""
    return "{:,}".format(int(so)).replace(",", ".") + "đ"


def ten_goc_show(ten):
    """"Biểu diễn Nàng tiên cá (Suất 2)" → "Biểu diễn Nàng tiên cá" — để nhận ra 2 suất của cùng một show."""
    return re.sub(r"\s*\(Suất[^)]*\)", "", ten).strip()


def so_nguoi(yc):
    return yc.get("nguoi_lon", 0) + yc.get("nguoi_gia", 0) + len(yc.get("tre_em") or [])


def _thoi_tiet(ngay):
    return _doc("weather.json").get(ngay or "")


def ngay_co_du_lieu():
    """{"YYYY-MM-DD": tóm tắt thời tiết} của các ngày có trong bộ dữ liệu mô phỏng."""
    return {d: v["summary"] for d, v in sorted(_doc("weather.json").items())}


def _khung_chong(ngay, bd, kt):
    """Các khung thời tiết của ngày chồng lên đoạn [bd, kt) (tính bằng phút)."""
    tt = _thoi_tiet(ngay)
    if not tt:
        return []
    return [k for k in tt["slots"] if phut(k["start"]) < kt and bd < phut(k["end"])]


def _ly_do_huy_show(s, ngay):
    """Show bị huỷ vì thời tiết ngày đó? → chuỗi lý do, hoặc None nếu vẫn diễn / không có dự báo."""
    for k in _khung_chong(ngay, phut(s["start_time"]), phut(s["end_time"])):
        if k["condition"] == "rain" and s.get("cancel_on_rain"):
            return "mưa %s–%s" % (k["start"], k["end"])
        if k["condition"] == "storm" and (s.get("cancel_on_storm") or s.get("cancel_on_rain")):
            return "giông %s–%s" % (k["start"], k["end"])
    return None


def _ly_do_khong_hop(a, yc):
    """Vì sao đoàn KHÔNG chơi được điểm a? → chuỗi lý do, hoặc None nếu cả đoàn chơi được."""
    if a.get("status") != "open":
        return "đang bảo trì" if a.get("status") == "maintenance" else "đang đóng (%s)" % a.get("status")
    can_cao = a.get("min_height_cm") or 0
    thap = [h for h in (yc.get("tre_em") or []) if h < can_cao]
    if thap:
        return "cần cao ≥%dcm, đoàn có bé %s" % (can_cao, ", ".join("%dcm" % h for h in thap))
    toi_da = a.get("max_weight_kg")
    nang = [w for w in (yc.get("can_nang") or []) if toi_da and w > toi_da]
    if nang:
        return "giới hạn %dkg, đoàn có người %s" % (toi_da, ", ".join("%dkg" % w for w in nang))
    if yc.get("nguoi_gia") and not a.get("senior_friendly", True):
        return "không phù hợp người lớn tuổi"
    return None


def _phut_di(tu_khu, den_khu, xe_dien=False):
    m = _doc("travel_times.json")
    p = m["matrix"][tu_khu][den_khu]
    return int(math.ceil(p * m.get("buggy_multiplier", 1))) if xe_dien else p


# ---------- 5 công cụ (mỗi lần gọi được ghi vào trace) ----------

@tool
def tra_diem_choi(yeu_cau: dict) -> dict:
    """tra_diem_choi — tra điểm chơi / ăn uống mà CẢ ĐOÀN đi được.
    Input: yeu_cau (dict, dùng các khoá tre_em, nguoi_gia, can_nang, so_thich).
    Output: {"phu_hop": [điểm rút gọn, có cờ khop_so_thich], "bi_loai": [{"id", "ten", "ly_do"}]}.
            Bị loại khi: đang bảo trì · có bé thấp hơn chiều cao tối thiểu · có người quá cân · không hợp người lớn tuổi.
    Tác động ra ngoài: không (chỉ đọc data/attractions.json)."""
    so_thich = set(yeu_cau.get("so_thich") or [])
    phu_hop, bi_loai = [], []
    for a in diem_choi().values():
        ly_do = _ly_do_khong_hop(a, yeu_cau)
        if ly_do:
            bi_loai.append({"id": a["id"], "ten": a["name"], "ly_do": ly_do})
            continue
        phu_hop.append({
            "id": a["id"], "ten": a["name"], "khu": a["zone"],
            "mo": a["open_time"], "dong": a["close_time"],
            "cho": a["wait_min_normal"], "choi": a["duration_min"],
            "trong_nha": a["indoor"], "phu_phi": a["extra_fee_vnd"], "nhan": a["tags"],
            "khop_so_thich": bool(so_thich & set(a["tags"])), "ghi_chu": a.get("notes", ""),
        })
    return {"phu_hop": phu_hop, "bi_loai": bi_loai}


@tool
def tra_lich_show(ngay: str) -> dict:
    """tra_lich_show — lịch show của một ngày, đánh dấu show bị huỷ theo dự báo thời tiết ngày đó.
    Input: ngay ("YYYY-MM-DD").
    Output: {"ngay", "shows": [{"id", "ten", "khu", "bat_dau", "ket_thuc", "co_mat_truoc", "trong_nha",
             "phi_vip", "dien" (bool), "ly_do_huy"}], "trung_gio": [[mã, mã], …]}.
    Tác động ra ngoài: không (chỉ đọc data/shows.json, data/weather.json)."""
    ds = list(danh_sach_show().values())
    shows = []
    for s in ds:
        huy = _ly_do_huy_show(s, ngay)
        shows.append({
            "id": s["id"], "ten": s["name"], "khu": s["zone"],
            "bat_dau": s["start_time"], "ket_thuc": s["end_time"], "co_mat_truoc": s["arrive_early_min"],
            "trong_nha": s["indoor"], "phi_vip": s.get("vip_fee_vnd", 0),
            "dien": huy is None, "ly_do_huy": huy,
        })
    trung = []
    for i, a in enumerate(ds):
        for b in ds[i + 1:]:
            if phut(a["start_time"]) < phut(b["end_time"]) and phut(b["start_time"]) < phut(a["end_time"]):
                trung.append([a["id"], b["id"]])
    return {"ngay": ngay, "shows": shows, "trung_gio": trung}


@tool
def tra_thoi_tiet(ngay: str) -> dict:
    """tra_thoi_tiet — dự báo thời tiết theo khung giờ của một ngày.
    Input: ngay ("YYYY-MM-DD").
    Output: {"co_du_lieu": True, "ngay", "tom_tat", "khung": [{start, end, condition, outdoor_allowed, note}]}
            hoặc {"co_du_lieu": False, "ngay", "ngay_co_du_lieu": [...]} — không bịa dự báo.
    Tác động ra ngoài: không (chỉ đọc data/weather.json)."""
    tt = _thoi_tiet(ngay)
    if not tt:
        return {"co_du_lieu": False, "ngay": ngay, "ngay_co_du_lieu": sorted(_doc("weather.json"))}
    return {"co_du_lieu": True, "ngay": ngay, "tom_tat": tt["summary"], "khung": tt["slots"]}


@tool
def uoc_thoi_gian_di(tu_khu: str, den_khu: str, xe_dien: bool = False) -> int:
    """uoc_thoi_gian_di — số phút di chuyển giữa 2 phân khu.
    Input: tu_khu, den_khu (tên phân khu đúng như data/park_info.json), xe_dien (bool: đi xe điện thì ×0,5).
    Output: số phút (int).
    Tác động ra ngoài: không (chỉ đọc data/travel_times.json)."""
    return _phut_di(tu_khu, den_khu, xe_dien)


@tool
def kiem_lich_trinh(thu_tu: list, yeu_cau: dict) -> dict:
    """kiem_lich_trinh — tính giờ từng chặng theo thứ tự mã, kiểm MỌI ràng buộc và tính tổng chi phí. Toàn bộ bằng code.
    Input: thu_tu (list mã điểm chơi "A.." / show "S.." theo thứ tự đi), yeu_cau (dict, xem đầu file).
    Output: {"hop_le": bool, "lich": [chặng có giờ], "loi": [{"id", "loi"}], "canh_bao": [str],
             "chi_phi": {"dong": [...], "tong": int}, "ve_toi_cong": "HH:MM"}.
            Lỗi kiểm: mã không có thật · lặp mã · đang bảo trì · chiều cao / cân nặng / người lớn tuổi ·
            kết thúc sau giờ đóng cửa · quá giờ về của khách · không kịp có mặt trước show · show bị huỷ ·
            hai suất của cùng một show (vd S01 + S03 Nàng tiên cá) ·
            trò ngoài trời trong lúc mưa / giông · tổng chi phí vượt ngân sách.
    Tác động ra ngoài: không (chỉ tính toán trên dữ liệu đọc từ data/)."""
    return _kiem(thu_tu, yeu_cau)


def _kiem(thu_tu, yeu_cau):
    """Thân của kiem_lich_trinh, không ghi trace — để ai_gia.py thử nhiều phương án mà không làm phồng số lần gọi công cụ."""
    dc, ds = diem_choi(), danh_sach_show()
    ngay = yeu_cau.get("ngay")
    xe = bool(yeu_cau.get("xe_dien"))
    gio_ve = phut(yeu_cau.get("gio_ket_thuc") or "19:30")
    t, khu = phut(yeu_cau.get("gio_bat_dau") or "09:00"), CONG_VAO
    lich, loi, canh_bao, da_xep, nang_gat, show_da_xem, da_neo = [], [], [], set(), [], {}, 0

    for ma in thu_tu:
        ma = str(ma).strip().upper()
        if ma in da_xep:
            loi.append({"id": ma, "loi": "bị xếp lặp lại"})
            continue
        if ma in dc:
            a = dc[ma]
            ly_do = _ly_do_khong_hop(a, yeu_cau)
            if ly_do:
                loi.append({"id": ma, "loi": ly_do})
                continue
            loai, ten, khu_moi, ngoai_troi = "diem", a["name"], a["zone"], not a["indoor"]
            di = _phut_di(khu, khu_moi, xe)
            toi = t + di
            bd = max(toi, phut(a["open_time"]))
            kt = bd + a["wait_min_normal"] + a["duration_min"]
            if kt > phut(a["close_time"]):
                han = phut(a["close_time"]) - a["wait_min_normal"] - a["duration_min"]
                loi.append({"id": ma, "loi": "kết thúc %s, sau giờ đóng cửa %s" % (gio(kt), a["close_time"]),
                            "goi_y": "phải bắt đầu xếp hàng trước %s (hiện %s) — đưa lên sớm hơn hoặc bỏ" % (gio(han), gio(bd))})
            if ngoai_troi:
                for k in _khung_chong(ngay, bd, kt):
                    if not k["outdoor_allowed"]:
                        loi.append({"id": ma, "loi": "trò ngoài trời nhưng %s lúc %s–%s"
                                    % ("mưa" if k["condition"] == "rain" else "giông", k["start"], k["end"]),
                                    "goi_y": "trong %s–%s chỉ chọn điểm trong nhà" % (k["start"], k["end"])})
                        break
                    if k["condition"] == "hot_sun":
                        nang_gat.append(a["name"])
                        break
        elif ma in ds:
            s = ds[ma]
            huy = _ly_do_huy_show(s, ngay)
            if huy:
                loi.append({"id": ma, "loi": "show bị huỷ do %s" % huy})
                continue
            goc = ten_goc_show(s["name"])
            if goc in show_da_xem:  # mỗi show chỉ xem một suất trong ngày
                loi.append({"id": ma, "loi": "trùng show: đã xếp %s, cùng là \"%s\" — mỗi show chỉ xem một suất"
                            % (show_da_xem[goc], goc)})
                continue
            show_da_xem[goc] = ma
            loai, ten, khu_moi, ngoai_troi = "show", s["name"], s["zone"], not s["indoor"]
            di = _phut_di(khu, khu_moi, xe)
            toi = t + di
            co_mat = phut(s["start_time"]) - s["arrive_early_min"]
            if toi > co_mat:
                truoc = [m for m in lich[da_neo:] if m["loai"] == "diem"]  # các điểm từ show trước (hoặc giờ vào) tới show này
                ten_truoc = ", ".join("%s (%s–%s)" % (m["id"], m["bat_dau"], m["ket_thuc"]) for m in truoc) or "không có"
                loi.append({"id": ma, "loi": "không kịp show: tới nơi %s, cần có mặt trước %s" % (gio(toi), gio(co_mat)),
                            "goi_y": "trễ %d phút; các điểm đang đặt trước %s: %s — đặt %s TRƯỚC những điểm này "
                                     "(dời chúng ra SAU show) hoặc bỏ bớt" % (toi - co_mat, ma, ten_truoc, ma)})
            bd, kt = max(toi, co_mat), phut(s["end_time"])
        else:
            loi.append({"id": ma, "loi": "mã không có trong dữ liệu"})
            continue
        if kt > gio_ve:
            loi.append({"id": ma, "loi": "kết thúc %s, quá giờ về của khách %s" % (gio(kt), gio(gio_ve)),
                        "goi_y": "vượt %d phút — bỏ điểm này hoặc đổi điểm ngắn hơn" % (kt - gio_ve)})
        lich.append({"id": ma, "loai": loai, "ten": ten, "khu": khu_moi, "di_chuyen": di, "cho": bd - toi,
                     "bat_dau": gio(bd), "ket_thuc": gio(kt), "trong_nha": not ngoai_troi})
        if loai == "show":
            da_neo = len(lich)
        da_xep.add(ma)
        t, khu = kt, khu_moi

    ve_cong = t + _phut_di(khu, CONG_VAO, xe)
    if lich and ve_cong > gio_ve:
        canh_bao.append("Đi bộ về tới cổng khoảng %s, trễ hơn giờ về %s." % (gio(ve_cong), gio(gio_ve)))
    if nang_gat:
        canh_bao.append("Trưa nắng gắt: %s ở ngoài trời — mang nón, nước." % ", ".join(nang_gat))
    if ngay and not _thoi_tiet(ngay):
        canh_bao.append("Không có dự báo thời tiết cho ngày %s — lịch CHƯA kiểm mưa / giông." % ngay)

    chi_phi = _chi_phi(lich, yeu_cau)
    ngan_sach = yeu_cau.get("ngan_sach")
    if ngan_sach is not None and chi_phi["tong"] > ngan_sach:
        co_phi = ["%s %s" % (d["muc"], tien(d["thanh_tien"])) for d in chi_phi["dong"] if not d["muc"].startswith("Vé cổng")]
        loi.append({"id": None, "loi": "tổng chi phí %s vượt ngân sách %s (thiếu %s)"
                    % (tien(chi_phi["tong"]), tien(ngan_sach), tien(chi_phi["tong"] - ngan_sach)),
                    "goi_y": "bỏ bớt mục có phí cho đủ %s: %s" % (tien(chi_phi["tong"] - ngan_sach), "; ".join(co_phi))})
    return {"hop_le": not loi, "lich": lich, "loi": loi, "canh_bao": canh_bao,
            "chi_phi": chi_phi, "ve_toi_cong": gio(ve_cong)}


def _chi_phi(lich, yc):
    """Vé cổng theo chiều cao / tuổi + phụ phí từng điểm + phụ phí bắt buộc theo phân khu + tuỳ chọn khách yêu cầu."""
    p = thong_tin_cong_vien()
    gia, phi = p["ticket_prices_vnd"], p["optional_and_extra_fees_vnd"]
    dc, ds = diem_choi(), danh_sach_show()
    tre = yc.get("tre_em") or []
    n = so_nguoi(yc)
    n_lon = yc.get("nguoi_lon", 0) + sum(1 for h in tre if h >= 140)
    n_tre_cao = sum(1 for h in tre if 100 <= h < 140)
    n_tre_nho = sum(1 for h in tre if h < 100)
    n_gia = yc.get("nguoi_gia", 0)
    dong = []

    def them(muc, so_luong, don_gia):
        if so_luong:
            dong.append({"muc": muc, "so_luong": so_luong, "don_gia": don_gia, "thanh_tien": so_luong * don_gia})

    them("Vé cổng người lớn / trẻ ≥140cm", n_lon, gia["adult_ge_140cm"])
    them("Vé cổng trẻ 100–139cm", n_tre_cao, gia["child_100_139cm"])
    them("Vé cổng người lớn tuổi (≥60)", n_gia, gia["senior_ge_60"])
    them("Vé cổng trẻ dưới 100cm (miễn phí)", n_tre_nho, gia["child_under_100cm"])

    for m in lich:
        if m["loai"] == "diem":
            a = dc[m["id"]]
            f = a.get("extra_fee_vnd") or 0
            if not f:
                continue
            if "food" in a["tags"]:
                them("%s — người lớn" % a["name"], yc.get("nguoi_lon", 0) + n_gia, f)
                them("%s — trẻ em" % a["name"], len(tre), a.get("extra_fee_child_vnd", f))
            else:
                them("Phụ phí %s (%s)" % (a["name"], a.get("notes", "").rstrip(".")), n, f)
        elif yc.get("vip") and ds[m["id"]].get("vip_fee_vnd"):
            them("Ghế VIP %s" % m["ten"], n, ds[m["id"]]["vip_fee_vnd"])

    cac_khu = {m["khu"] for m in lich}
    for ma, f in phi.items():  # phí bắt buộc theo khu: tính 1 lần dù có nhiều điểm trong khu (giả định demo: 1 tủ / cả nhà)
        if f.get("required_if_zone") and f["required_if_zone"] in cac_khu:
            them("%s (bắt buộc khi vào %s; giả định 1 tủ cho cả nhà)" % (TEN_PHU_PHI.get(ma, ma), f["required_if_zone"]),
                 1, f["price_vnd"])
    if yc.get("xe_dien"):
        them(TEN_PHU_PHI["buggy_pass"], n, phi["buggy_pass"]["price_vnd"])
    if yc.get("ghe_nam") and "Thế giới Lốc Xoáy" in cac_khu:
        them(TEN_PHU_PHI["waterpark_sunbed"], 1, phi["waterpark_sunbed"]["price_vnd"])
    return {"dong": dong, "tong": sum(d["thanh_tien"] for d in dong)}
