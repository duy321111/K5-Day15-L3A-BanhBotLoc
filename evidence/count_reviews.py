"""Dem va thong ke review cong khai VinWonders Phu Quoc (Traveloka + Google Maps).

Chay:
    python evidence/count_reviews.py
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

PLANNER_LABELS = {
    "chi_phi_phu_phi",
    "dong_cua_bao_tri",
    "rang_buoc_doi_tuong",
    "lich_trinh_di_chuyen_thoi_tiet",
}

ALL_LABELS = [
    ("chi_phi_phu_phi", "Phụ phí ẩn / chi phí ngoài dự kiến (VIP, tủ đồ, ghế, xe điện, combo)"),
    ("dong_cua_bao_tri", "Trò chơi đóng cửa / bảo trì / đóng sớm không báo trước"),
    ("rang_buoc_doi_tuong", "Vướng giới hạn chiều cao trẻ em, cân nặng, người lớn tuổi"),
    ("lich_trinh_di_chuyen_thoi_tiet", "Canh giờ show, chờ đợi, khu rộng thiếu hướng dẫn, thời tiết/nắng mưa"),
    ("van_hanh_nhan_vien", "Thái độ nhân viên, đồ ăn, vệ sinh, chính sách (ngoài phạm vi AI)"),
    ("khen_chung_khong_pain", "Khen chung / không nêu vấn đề"),
]

TRAVELOKA_LABELS = [
    ("D", "Quá rộng / không đi hết trong 1 ngày / phải chia ngày"),
    ("M", "Mưa / thời tiết hoặc cần chia lịch"),
    ("Q", "Trò đóng cửa / xếp hàng / hàng chờ lâu"),
    ("K", "Đi cùng gia đình / trẻ nhỏ"),
]


def summarize_gmaps(rows: list[dict[str, str]], title: str) -> None:
    n = len(rows)
    counts: Counter[str] = Counter()
    planner_any = 0
    for r in rows:
        labels = {x.strip() for x in r["labels"].split(";") if x.strip()}
        for lb in labels:
            counts[lb] += 1
        if labels & PLANNER_LABELS:
            planner_any += 1

    print(f"\n=== {title} (N = {n}) ===")
    for key, desc in ALL_LABELS:
        x = counts[key]
        pct = (x / n * 100) if n else 0.0
        print(f"  - {key:32s}: {x:2d}/{n} ({pct:5.1f}%) | {desc}")
    pct_any = (planner_any / n * 100) if n else 0.0
    print(f"  => IT NHAT 1 PAIN TRONG PHAM VI AI : {planner_any:2d}/{n} ({pct_any:5.1f}%)")


def summarize_traveloka(csv_path: Path) -> None:
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    in_sample = [r for r in rows if r["trong_mau"].strip() == "1"]
    for label, subset in [
        ("Traveloka (trong_mau=1, 2026-08-31 -> 2026-11-11)", in_sample),
        ("Traveloka (toan bo file)", rows),
    ]:
        n = len(subset)
        counts: Counter[str] = Counter()
        any_pain = 0
        for r in subset:
            tags = {x.strip() for x in r["nhan"].split(",") if x.strip()}
            for t in tags:
                counts[t] += 1
            if tags & {"D", "M", "Q"}:
                any_pain += 1
        print(f"\n=== {label} (N = {n}) ===")
        for key, desc in TRAVELOKA_LABELS:
            x = counts[key]
            pct = (x / n * 100) if n else 0.0
            print(f"  - {key:4s}: {x:2d}/{n} ({pct:5.1f}%) | {desc}")
        print(f"  => IT NHAT 1 PAIN D/M/Q : {any_pain:2d}/{n} ({any_pain / n * 100:5.1f}%)")


def main() -> None:
    base = Path(__file__).parent
    tvk_path = base / "cp1-vinwonders-phu-quoc.csv"
    if tvk_path.exists():
        summarize_traveloka(tvk_path)

    gmaps_path = base / "reviews_labeled.csv"
    with gmaps_path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    newest = [r for r in rows if r["sample"] == "newest_all_stars"]
    lowest = [r for r in rows if r["sample"] == "lowest_1_2_stars"]
    summarize_gmaps(lowest, "Google Maps - Mau B: 50 review thap nhat (1-2 sao)")
    summarize_gmaps(newest, "Google Maps - Mau A: 60 review moi nhat (moi muc sao)")


if __name__ == "__main__":
    main()
