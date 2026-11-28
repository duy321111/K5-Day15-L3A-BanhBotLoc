# Tổng hợp bằng chứng pain

> Điền theo guide bước 1.2 (Track C · VinWonders Phú Quốc). Chấm ở rubric R1.
> Script đếm tái lập được cho Nguồn 1: `python evidence/count_reviews.py`.

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (`x/N`, `%`, cách đếm chạy lại được, ≥5 ví dụ) | ☑ **Đạt ngưỡng** | `evidence/data-mining.md` · `evidence/cp1-vinwonders-phu-quoc.csv` · `evidence/reviews_labeled.csv` · `evidence/count_reviews.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ *(đổi sang Khảo sát ≥20 người)* | — |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☑ **Đạt ngưỡng** (`n = 21` Form A + `n = 6` Form B = `27`; nhóm gia đình `15/27`) | `evidence/survey/ket-qua.md` · `results-form-A.csv` · `results-form-B.csv` · `count_survey.py` |

## 2. Số chính

- **Đào data — Nguồn 1A (Traveloka, mẫu chính `trong_mau = 1`, `31/08/2026 → 11/11/2026`, `N = 20`):**
  - **6/20 (30,0%)** gặp ít nhất 1 pain trong nhóm `D / M / Q` dù chấm 8–10/10: quá rộng không đi hết trong 1 ngày `4/20 (20,0%)` · mưa/cần chia lịch `2/20 (10,0%)` · trò đóng cửa/hàng chờ `2/20 (10,0%)` · có trẻ nhỏ `3/20 (15,0%)`.
- **Đào data — Nguồn 1B (Google Maps VinWonders Phú Quốc, ngày xem `27/11/2026`):**
  - **Mẫu B (50 review thấp nhất 1–2★, `N = 50`):** **36/50 (72,0%)** gặp ít nhất 1 pain trong phạm vi AI xếp lịch — phụ phí ẩn `15/50 (30,0%)` · lịch trình/show/nắng mưa `13/50 (26,0%)` · đóng cửa/bảo trì không báo trước `11/50 (22,0%)` · giới hạn chiều cao/cân nặng/người già `6/50 (12,0%)`. *(Riêng `26/50 = 52,0%` phàn nàn thái độ NV/đồ ăn/vệ sinh — tách riêng vào mục "Không làm".)*
  - **Mẫu A (60 review mới nhất mọi mức sao, `N = 60`):** **7/60 (11,7%)** vẫn nhắc vấn đề lập lịch/canh giờ show/tránh nắng trưa/sự cố trò chơi dù 85% là 5★ khen chung.
- **Khảo sát Google Form (Nguồn 2 — kiểm chéo, `evidence/survey/ket-qua.md`, chạy lại được bằng `python evidence/survey/count_survey.py`):**
  - Form A (`n = 21`, tổng A + B `n = 27`, trong đó `11 + 4 = 15` người thuộc nhóm đi cùng gia đình / trẻ em): **19/21 (90,5%)** gặp ít nhất 1 tình huống vướng mắc (nhóm gia đình **9/11**): khu quá rộng không chơi hết `12/21 (57,1%)` · phụ phí không biết trước `9/21 (42,9%)` (gia đình `6/11`) · lỡ show / đóng sớm, bảo trì `8/21 (38,1%)` · thành viên đi cùng không chơi được nhiều trò `7/21 (33,3%)` (gia đình `4/11`) · nắng gắt / mưa vỡ kế hoạch `6/21 (28,6%)` (gia đình `5/11`).
  - **Thời gian tự tìm hiểu & xếp lịch (gộp A + B, `n = 27`):** `22/27 (81,5%)` mất ≥30 phút, `16/27 (59,3%)` mất ≥1 giờ; trung vị nằm ở nhóm **1–2 giờ**.
  - **Chi phí phát sinh ngoài dự kiến (Form A, `n = 21`):** `10/21` tốn `200–500k`, `7/21` tốn `>500k` mỗi chuyến.
  - **Giới hạn mẫu (khai báo trung thực):** Form A nhận 21 phiếu trong 26 phút giờ học (17:01–17:27 T6 27/11) nên có khả năng nhiều người trả lời là học viên khoá; số liệu phụ huynh đọc riêng theo cột Gia đình (`x/11`) và kiểm chéo với Nguồn 1.

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, đã bỏ tên)

1. *"The area is hideously huge"* — dòng `R02` (Traveloka, 2026-11-11, 8/10, `cp1-vinwonders-phu-quoc.csv`).
2. *"không thể khám phá hết phía bên phải"* (do mưa buổi tối) — dòng `R06` (Traveloka, 2026-10-29, 10/10, `cp1-vinwonders-phu-quoc.csv`).
3. *"We didn’t get to experience the water park"* — dòng `R22` (Traveloka, 2026-10-15, 10/10, `cp1-vinwonders-phu-quoc.csv`).
4. *"Thu thêm vé ngồi VIP 250k cho 20 phút xem show thủy cung mà không hề thông báo khi mua vé ngoài cổng."* — dòng `L47` (Google Maps, 2★, `reviews_labeled.csv`).
5. *"Mua vé combo Safari + VinWonders 1,5 triệu mà không được thông báo rõ rằng hầu hết điểm tham quan đóng cửa sớm hơn lịch trình chính."* — dòng `L33` (Google Maps, 1★, `reviews_labeled.csv`).
6. *"Free vé trẻ dưới 1m nhưng các trò trẻ em đơn giản nhẹ nhàng lại bắt trẻ trên 1m mới được chơi."* — dòng `L18` (Google Maps, 1★, `reviews_labeled.csv`).
7. *"Nên nhanh chân đến khu ngoài trời Thế giới Mạo hiểm ngay khi mở cửa buổi sáng để tránh nắng; buổi trưa vào Thủy cung có điều hòa."* — dòng `N46` (Google Maps, 5★, `reviews_labeled.csv`).
8. *"Không biết công viên nước đóng sớm lúc 17h nên chiều qua tới nơi thì hết giờ, lỡ luôn show diễn."* — phiếu `A18` (Khảo sát Form A, `results-form-A.csv`).
9. *"Gặp mưa xong mấy trò nó đóng và em bé dưới 1m nên ko đc chơi nhiều trò."* — phiếu `A21` (Khảo sát Form A — nhóm gia đình, `results-form-A.csv`).
10. *"Tôi mua vé khá đắt nhưng nhiều trò chơi lại đang bảo trì, không sử dụng được."* — phiếu `A11` (Khảo sát Form A — nhóm gia đình, `results-form-A.csv`).

## 4. Các nguồn có khớp nhau không

- **Đối chiếu giữa 2 nền tảng review (Traveloka vs Google Maps):** Khớp rõ ở 3 điểm: (1) công viên quá rộng nên dễ bỏ sót phân khu/công viên nước trong 1 ngày (`R02`, `R08`, `R22`, `L50`); (2) trò đóng cửa/đóng sớm & thời tiết mưa/nắng làm vỡ kế hoạch (`R01`, `R06`, `L33`, `N46`); (3) khách chấm điểm cao vẫn phải tự dặn nhau mẹo canh giờ show và chia buổi sáng/trưa. Google Maps 1–2★ làm lộ thêm 2 điểm đau lớn ít xuất hiện ở review điểm cao của Traveloka là **phụ phí ẩn (`30%`)** và **giới hạn chiều cao/cân nặng (`12%`)**.
- **Đối chiếu Nguồn 1 (Review) vs Nguồn 2 (Khảo sát Google Form `n = 21 + 6`):**
  - **Khớp:** cả hai nguồn cùng xác nhận 4 vướng mắc trọng tâm: khu rộng dễ bỏ sót phân khu, đóng cửa sớm / bảo trì, phụ phí ẩn và thời tiết. Ở nhóm gia đình (Form A), phụ phí (`6/11`) và giới hạn trẻ nhỏ / người lớn tuổi (`4/11`) cao hơn hẳn nhóm bạn bè (`1/8`, `2/8`) — khớp đúng lát cắt phụ huynh. Khảo sát bổ sung nhu cầu biết trước chi phí ăn uống (`A14`, `A20`, `B05`), khớp góp ý thêm bữa trưa ở `eval/cp2-review-5.md`.
  - **Lệch & phản chứng:** tỉ lệ gặp vấn đề ở Form A (`90,5%`) cao hơn review 1–2★ (`72%`) do câu hỏi liệt kê sẵn các tình huống xấu và có khả năng trùng mẫu học viên. Ở chiều ngược lại, `B01`, `B02`, `A01`, `A07` (gia đình đi quen hoặc có người quen hướng dẫn) không gặp vấn đề nào.

## 5. Kết luận

- Giả thuyết ở `evidence/hypothesis.md`: **được củng cố bởi cả 2 nguồn bằng chứng độc lập** (145 review từ 2 nền tảng + 27 phiếu khảo sát) — khách tự xếp lịch 1 ngày dễ bỏ sót khu/show vì khu rộng, đóng cửa sớm và thời tiết, tốn trung vị **1–2 giờ** chuẩn bị và thường phát sinh thêm `200–500k+`. Dữ liệu cũng khẳng định 2 ràng buộc bắt buộc phải kiểm bằng Python là **phụ phí ẩn** và **chiều cao/cân nặng**.
