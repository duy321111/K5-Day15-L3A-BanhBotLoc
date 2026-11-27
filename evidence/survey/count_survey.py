"""Đếm kết quả 2 form khảo sát (nguồn 2) — chạy lại được: python evidence/survey/count_survey.py

Form A: "Khảo sát nhanh (1 phút)" (Duy) → results-form-A.csv
Form B: "Khảo sát lần gần nhất anh/chị đi khu vui chơi lớn (5 phút)" (Thành) → results-form-B.csv
Hai form hỏi khác nhau nên đếm riêng; chỉ gộp câu "thời gian lên lịch" (đã quy về cùng nhóm).
Chỉ dùng thư viện chuẩn.
"""
import csv
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def col(rows, prefix):
    key = next(k for k in rows[0] if k.startswith(prefix))
    return key


def multi(v):
    return [x.strip() for x in (v or "").split(";") if x.strip()]


def table(title, counter, n, order=None):
    print("\n**%s** (n = %d)\n" % (title, n))
    print("| Lựa chọn | x / n | % |")
    print("|---|---:|---:|")
    keys = order or [k for k, _ in counter.most_common()]
    for k in keys:
        x = counter.get(k, 0)
        print("| %s | %d / %d | %.1f%% |" % (k, x, n, 100.0 * x / n if n else 0))


A = load("results-form-A.csv")
B = load("results-form-B.csv")

# ---------- Form A ----------
GROUP = col(A, "1.")
FAM = "Có, đi cùng gia đình (có trẻ nhỏ hoặc người lớn tuổi)"
seg = {
    "gia_dinh": [r for r in A if r[GROUP] == FAM],
    "ban_be_nguoi_yeu": [r for r in A if r[GROUP] == "Có, đi cùng nhóm bạn / người yêu"],
    "mot_minh": [r for r in A if r[GROUP] == "Có, đi một mình"],
}
print("# Form A — n = %d" % len(A))
print("Theo nhóm đi cùng: " + " · ".join("%s %d" % (k, len(v)) for k, v in seg.items()))

SIT = col(A, "3.")
NONE = "Không gặp vấn đề nào ở trên"
SIT_ORDER = [
    "Khu quá rộng, đi lòng vòng/mệt và không chơi hết các khu muốn đi",
    "Lỡ giờ show diễn hoặc tới nơi mới biết phân khu/trò chơi đóng cửa sớm hoặc đang bảo trì",
    "Phát sinh phụ phí không biết trước (tủ gửi đồ, ghế ngồi, xe điện, vé VIP show, đồ ăn...)",
    "Thành viên đi cùng (trẻ nhỏ <1m, người lớn tuổi, giới hạn chiều cao/cân nặng) không chơi được nhiều trò",
    "Gặp nắng gắt hoặc mưa đột xuất làm vỡ kế hoạch",
    NONE,
]
for name, rows in [("TẤT CẢ", A), ("gia_dinh", seg["gia_dinh"]), ("ban_be_nguoi_yeu", seg["ban_be_nguoi_yeu"])]:
    c = Counter(x for r in rows for x in multi(r[SIT]))
    table("Câu 3 — tình huống đã gặp · %s" % name, c, len(rows), SIT_ORDER)
    pain = sum(1 for r in rows if any(x != NONE for x in multi(r[SIT])))
    print("\nGặp ≥1 tình huống: %d / %d (%.1f%%)" % (pain, len(rows), 100.0 * pain / len(rows)))

for prefix, label in [("2.", "Câu 2 — thời gian tự tìm hiểu & xếp lịch"), ("4.", "Câu 4 — hậu quả lớn nhất"),
                      ("5.", "Câu 5 — chi phí phát sinh / nhóm"), ("7.", "Câu 7 — số lần / năm (thói quen)"),
                      ("9.", "Câu 9 — xử lý khi vỡ kế hoạch")]:
    k = col(A, prefix)
    table(label + " · TẤT CẢ", Counter(r[k] for r in A), len(A))
k = col(A, "8.")
table("Câu 8 — cách tìm thông tin (chọn nhiều) · TẤT CẢ", Counter(x for r in A for x in multi(r[k])), len(A))

# Kiểm chất lượng: câu trả lời mâu thuẫn
alone = seg["mot_minh"]
member = SIT_ORDER[3]
odd = [r["ma"] for r in alone if member in multi(r[SIT]) or "Cả nhóm/gia đình" in r[col(A, "4.")]]
print("\nPhiếu 'đi một mình' nhưng chọn ý về thành viên đi cùng / cả nhóm: %s" % (", ".join(odd) or "không có"))
times = sorted(r["Dấu thời gian"] for r in A)
print("Khung thời gian nhận phiếu A: %s → %s" % (times[0], times[-1]))

# ---------- Form B ----------
print("\n# Form B — n = %d" % len(B))
WHO = col(B, "Lần gần nhất")
kids = [r for r in B if "Trẻ em" in r[WHO] or "cháu dưới 12" in r[WHO]]
print("Có trẻ em đi cùng: %d / %d" % (len(kids), len(B)))
k = col(B, "Việc tìm hiểu")
table("Thời gian tìm hiểu & lên lịch · TẤT CẢ", Counter(r[k] or "(bỏ trống)" for r in B), len(B))
k = col(B, "Trước hôm đó")
table("Cách lên kế hoạch (chọn nhiều)", Counter(x for r in B for x in multi(r[k])), len(B))
k = col(B, "Trong 12 tháng")
table("Số lần / 12 tháng", Counter(r[k] or "(bỏ trống)" for r in B), len(B))
CONSENT = col(B, "(câu cũ, đã xoá khỏi form) Đồng ý")
print("\nĐồng ý trích dẫn: " + ", ".join("%s=%s" % (r["ma"], r[CONSENT] or "không được hỏi") for r in B))

# ---------- Gộp A + B: thời gian lên lịch ----------
MAP = {
    "Không tìm hiểu trước, tới nơi mới tính": "khong_tim_hieu",
    "Dưới 30 phút": "duoi_30", "Dưới 15 phút": "duoi_30", "15–30 phút": "duoi_30",
    "30 phút – 1 tiếng": "30_60", "30–60 phút": "30_60",
    "1 – 2 tiếng": "1_2h", "1–2 giờ": "1_2h",
    "Trên 2 tiếng": "tren_2h", "Trên 2 giờ": "tren_2h",
}
merged = Counter(MAP.get(r[col(A, "2.")], "khac") for r in A)
merged.update(MAP.get(r[col(B, "Việc tìm hiểu")], "khong_nho_hoac_trong") for r in B)
n = len(A) + len(B)
table("GỘP A + B — thời gian lên lịch", merged, n,
      ["khong_tim_hieu", "duoi_30", "30_60", "1_2h", "tren_2h", "khong_nho_hoac_trong"])
ge30 = merged["30_60"] + merged["1_2h"] + merged["tren_2h"]
ge60 = merged["1_2h"] + merged["tren_2h"]
print("\nMất ≥30 phút: %d / %d (%.1f%%) · mất ≥1 giờ: %d / %d (%.1f%%)"
      % (ge30, n, 100.0 * ge30 / n, ge60, n, 100.0 * ge60 / n))
