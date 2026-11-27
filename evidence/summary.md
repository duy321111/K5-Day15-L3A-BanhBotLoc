# Tổng hợp bằng chứng pain

> Điền theo guide bước 1.2 (Track C · VinWonders Phú Quốc). Chấm ở rubric R1.
> Script đếm tái lập được cho Nguồn 1: `python evidence/count_reviews.py`.

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (`x/N`, `%`, cách đếm chạy lại được, ≥5 ví dụ) | ☑ **Đạt ngưỡng** | `evidence/data-mining.md` · `evidence/cp1-vinwonders-phu-quoc.csv` · `evidence/reviews_labeled.csv` · `evidence/count_reviews.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ *(đổi sang Khảo sát ≥20 người)* | — |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☐ *(đang thu thập — hạn chốt trước 08:30 sáng T7)* | `evidence/survey/` · Link form: https://forms.gle/g7xH5R5a1Ud5HpxR9 |

## 2. Số chính

- **Đào data — Nguồn 1A (Traveloka, mẫu chính `trong_mau = 1`, `31/08/2026 → 11/11/2026`, `N = 20`):**
  - **6/20 (30,0%)** gặp ít nhất 1 pain trong nhóm `D / M / Q` dù chấm 8–10/10: quá rộng không đi hết trong 1 ngày `4/20 (20,0%)` · mưa/cần chia lịch `2/20 (10,0%)` · trò đóng cửa/hàng chờ `2/20 (10,0%)` · có trẻ nhỏ `3/20 (15,0%)`.
- **Đào data — Nguồn 1B (Google Maps VinWonders Phú Quốc, ngày xem `27/11/2026`):**
  - **Mẫu B (50 review thấp nhất 1–2★, `N = 50`):** **36/50 (72,0%)** gặp ít nhất 1 pain trong phạm vi AI xếp lịch — phụ phí ẩn `15/50 (30,0%)` · lịch trình/show/nắng mưa `13/50 (26,0%)` · đóng cửa/bảo trì không báo trước `11/50 (22,0%)` · giới hạn chiều cao/cân nặng/người già `6/50 (12,0%)`. *(Riêng `26/50 = 52,0%` phàn nàn thái độ NV/đồ ăn/vệ sinh — tách riêng vào mục "Không làm".)*
  - **Mẫu A (60 review mới nhất mọi mức sao, `N = 60`):** **7/60 (11,7%)** vẫn nhắc vấn đề lập lịch/canh giờ show/tránh nắng trưa/sự cố trò chơi dù 85% là 5★ khen chung.
- **Khảo sát Google Form (Nguồn 2 — kiểm chéo, đang thu thập):**
  - Link khảo sát ẩn danh (tắt thu thập email, 9 câu hỏi hành vi): https://forms.gle/g7xH5R5a1Ud5HpxR9
  - Số liệu sẽ cập nhật sau khi gom đủ `n ≥ 20` người ngoài nhóm (lọc người đã từng đi khu vui chơi ở Câu 1) trước `08:30` sáng T7 28/11: `n = __` · `__/__(__%)` gặp pain lịch trình/show/phụ phí/mưa · thời gian tự chuẩn bị trung vị `__` phút · phụ phí phát sinh phổ biến `__`đ.

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, đã bỏ tên)

1. *"The area is hideously huge"* — dòng `R02` (Traveloka, 2026-11-11, 8/10, `cp1-vinwonders-phu-quoc.csv`).
2. *"không thể khám phá hết phía bên phải"* (do mưa buổi tối) — dòng `R06` (Traveloka, 2026-10-29, 10/10, `cp1-vinwonders-phu-quoc.csv`).
3. *"We didn’t get to experience the water park"* — dòng `R22` (Traveloka, 2026-10-15, 10/10, `cp1-vinwonders-phu-quoc.csv`).
4. *"Thu thêm vé ngồi VIP 250k cho 20 phút xem show thủy cung mà không hề thông báo khi mua vé ngoài cổng."* — dòng `L47` (Google Maps, 2★, `reviews_labeled.csv`).
5. *"Mua vé combo Safari + VinWonders 1,5 triệu mà không được thông báo rõ rằng hầu hết điểm tham quan đóng cửa sớm hơn lịch trình chính."* — dòng `L33` (Google Maps, 1★, `reviews_labeled.csv`).
6. *"Free vé trẻ dưới 1m nhưng các trò trẻ em đơn giản nhẹ nhàng lại bắt trẻ trên 1m mới được chơi."* — dòng `L18` (Google Maps, 1★, `reviews_labeled.csv`).
7. *"Nên nhanh chân đến khu ngoài trời Thế giới Mạo hiểm ngay khi mở cửa buổi sáng để tránh nắng; buổi trưa vào Thủy cung có điều hòa."* — dòng `N46` (Google Maps, 5★, `reviews_labeled.csv`).

## 4. Các nguồn có khớp nhau không

- **Đối chiếu giữa 2 nền tảng review (Traveloka vs Google Maps):** Khớp rõ ở 3 điểm: (1) công viên quá rộng nên dễ bỏ sót phân khu/công viên nước trong 1 ngày (`R02`, `R08`, `R22`, `L50`); (2) trò đóng cửa/đóng sớm & thời tiết mưa/nắng làm vỡ kế hoạch (`R01`, `R06`, `L33`, `N46`); (3) khách chấm điểm cao vẫn phải tự dặn nhau mẹo canh giờ show và chia buổi sáng/trưa. Google Maps 1–2★ làm lộ thêm 2 điểm đau lớn ít xuất hiện ở review điểm cao của Traveloka là **phụ phí ẩn (`30%`)** và **giới hạn chiều cao/cân nặng (`12%`)**.
- **Đối chiếu Nguồn 1 (Review) vs Nguồn 2 (Khảo sát Google Form ≥20 người):** *(Cập nhật sau khi xuất CSV từ Google Form trước `08:30` sáng T7 — ghi rõ điểm khớp, điểm lệch và lý do lệch.)*

## 5. Kết luận

- Giả thuyết ở `evidence/hypothesis.md`: **được củng cố bởi Nguồn 1 (145 review từ 2 nền tảng)** — đúng là khách tự xếp lịch 1 ngày dễ bỏ sót khu/show vì khu rộng, đóng cửa sớm và thời tiết; đồng thời data mở rộng thêm 2 ràng buộc sống còn cần đưa vào bộ kiểm Python là **phụ phí ẩn** và **chiều cao/cân nặng**.
- **Điều vẫn đang kiểm thêm (từ Google Form ≥20 người):** thời gian thực tế khách tốn để tự lên kế hoạch trước chuyến đi (phút) và tần suất đi khu vui chơi mỗi năm để hiệu chỉnh công thức Impact (§2) và Persona chi phí (§8).
