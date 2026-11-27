# Đào data — cách đếm và kết quả (VinWonders Phú Quốc · Traveloka + Google Maps)

> Điền theo guide bước 1.2 (Track C · Du lịch). Script đếm tái lập được nằm ở `evidence/count_reviews.py`.
> Dữ liệu gắn nhãn ẩn danh: `evidence/cp1-vinwonders-phu-quoc.csv` (Traveloka, có ngày đăng chính xác) và `evidence/reviews_labeled.csv` (Google Maps).

## 1. Cách đếm — viết TRƯỚC khi chạy

- **Nguồn 1A — Traveloka (`evidence/cp1-vinwonders-phu-quoc.csv`):**
  - Review công khai trang vé VinWonders Phú Quốc trên Traveloka (ngày xem: **27/11/2026**, link từng trang trong cột `link_nguon`).
  - **Mẫu chính (`trong_mau = 1`, N = 20):** 20 review liên tiếp từ **31/08/2026 đến 11/11/2026**, mọi mức điểm (8–10/10), có ngày đăng cụ thể (`ngay_dang`). File còn lưu thêm 15 review bổ sung (`trong_mau = 0`, tổng 35 review) để đối chiếu.
- **Nguồn 1B — Google Maps (`evidence/reviews_labeled.csv`):**
  - Trang Google Maps công khai của **VinWonders Phú Quốc** (4,8★ · 19.752 bài đánh giá, ngày xem: **27/11/2026**).
  - **Mẫu A (`newest_all_stars`, N = 60):** Quét 81 review mới nhất (bỏ 21 review chỉ bấm sao), giữ 60 review có chữ (`N01`–`N60`), mọi mức sao.
  - **Mẫu B (`lowest_1_2_stars`, N = 50):** 50 review thấp nhất (1–2★, `L01`–`L50`) để đào sâu cơ cấu lỗi khi khách gặp trải nghiệm xấu (ghi rõ mẫu nghiêng về phàn nàn).
- **Ẩn danh & trích dẫn:** Bỏ hoàn toàn tên người viết; mỗi trích dẫn ≤2 câu.
- **Mẫu số:** Tính riêng trên từng mẫu (`N = 20` Traveloka · `N = 60` Google Maps mới nhất · `N = 50` Google Maps 1–2★), gồm cả review khen chung / không liên quan.
- **Script đếm:** Chạy `python evidence/count_reviews.py` để tái lập chính xác mọi con số bên dưới.

## 2. Đọc trước, đếm sau (Định nghĩa nhãn)

- **Nhãn Traveloka (`cp1-vinwonders-phu-quoc.csv`):**
  - `D`: Công viên quá rộng, không đi hết trong 1 ngày / phải chia ngày / bỏ lỡ phân khu.
  - `M`: Gặp mưa/thời tiết làm bỏ lỡ khu hoặc phải chia lịch.
  - `Q`: Nhiều trò đóng cửa hoặc xếp hàng/hàng chờ lâu.
  - `K`: Đi cùng gia đình có trẻ nhỏ.
- **Nhãn Google Maps (`reviews_labeled.csv`):**
  - `chi_phi_phu_phi`: Phụ phí ẩn không báo trước (vé VIP show 250k, tủ đồ 50–100k, ghế 200–235k, xe điện 150–300k, combo chưa rõ gồm vé cổng).
  - `dong_cua_bao_tri`: Trò chơi/khu đóng cửa, bảo trì, đóng sớm hơn lịch chung không báo trước.
  - `rang_buoc_doi_tuong`: Vướng giới hạn chiều cao trẻ em (<1m), cân nặng (100–160kg), người lớn tuổi khó di chuyển.
  - `lich_trinh_di_chuyen_thoi_tiet`: Canh giờ show, chờ đợi, khu rộng thiếu hướng dẫn, thời tiết nắng/mưa/giông, kẹt xe buýt lúc đóng cửa.
  - `van_hanh_nhan_vien`: Thái độ nhân viên, tiếng Anh, đồ ăn, vệ sinh **(ngoài phạm vi AI xếp lịch)**.
  - `khen_chung_khong_pain`: Khen chung không nêu vấn đề.

## 3. Kết quả

### Nguồn 1A: Traveloka — Mẫu chính `trong_mau = 1` (31/08/2026 → 11/11/2026, N = 20)
| Nhãn (đếm gì) | x / N | % | Ghi chú |
|---|---:|---:|---|
| `D` (quá rộng / không đi hết trong 1 ngày) | 4 / 20 | 20.0% | `R02`, `R06`, `R07`, `R08` |
| `M` (mưa / cần chia lịch) | 2 / 20 | 10.0% | `R06`, `R07` |
| `Q` (trò đóng cửa / hàng chờ) | 2 / 20 | 10.0% | `R01`, `R03` |
| `K` (nhóm đi cùng gia đình / trẻ nhỏ) | 3 / 20 | 15.0% | `R04`, `R06`, `R13` |
| **Ít nhất 1 pain `D / M / Q`** | **6 / 20** | **30.0%** | **Xuất hiện ngay cả ở khách chấm 8–10/10** |

*(Trên toàn bộ 35 review Traveloka trong file: `8/35 (22.9%)` có ít nhất 1 pain `D/M/Q`.)*

### Nguồn 1B: Google Maps — Mẫu B: 50 review thấp nhất (1–2★, N = 50)
| Nhãn (đếm gì) | x / N | % | Thuộc phạm vi AI xếp lịch? |
|---|---:|---:|---|
| `chi_phi_phu_phi` (phụ phí ẩn / vượt dự kiến) | 15 / 50 | 30.0% | **Có** |
| `lich_trinh_di_chuyen_thoi_tiet` (lịch show, nắng/mưa, đi lại) | 13 / 50 | 26.0% | **Có** |
| `dong_cua_bao_tri` (đóng sớm / bảo trì không báo trước) | 11 / 50 | 22.0% | **Có** |
| `rang_buoc_doi_tuong` (chiều cao trẻ em, cân nặng, người già) | 6 / 50 | 12.0% | **Có** |
| **Ít nhất 1 pain thuộc phạm vi AI xếp lịch** | **36 / 50** | **72.0%** | **Lát cắt mục tiêu của nhóm** |
| `van_hanh_nhan_vien` (thái độ NV, đồ ăn, vệ sinh) | 26 / 50 | 52.0% | **Không** (đưa vào *Điều KHÔNG làm*) |

### Nguồn 1B: Google Maps — Mẫu A: 60 review mới nhất mọi mức sao (N = 60)
| Nhãn (đếm gì) | x / N | % | Ghi chú |
|---|---:|---:|---|
| `khen_chung_khong_pain` | 51 / 60 | 85.0% | Chủ yếu 5★ khen nhân viên / trải nghiệm chung |
| `lich_trinh_di_chuyen_thoi_tiet` | 5 / 60 | 8.3% | Tự dặn nhau canh giờ show, tránh nắng trưa vào thủy cung |
| `dong_cua_bao_tri` / `rang_buoc_doi_tuong` | 2 / 60 | 3.3% | Mỗi nhóm `1/60 (1.7%)` |
| **Ít nhất 1 pain thuộc phạm vi AI xếp lịch** | **7 / 60** | **11.7%** | Khớp xu hướng với Traveloka |

## 4. ≥5 trích dẫn nguyên văn (đã ẩn danh, ≤2 câu mỗi review)

1. **`R02` (Traveloka, 2026-11-11, 8/10 — `D`):** *"The area is hideously huge"* — khách nhận xét công viên quá rộng để đi bộ và ghé hết trong 1 ngày.
2. **`R06` (Traveloka, 2026-10-29, 10/10 — `D, M, K`):** *"không thể khám phá hết phía bên phải"* — mưa buổi tối khiến khách bỏ lỡ một phần công viên.
3. **`R22` (Traveloka, 2026-10-15, 10/10 — `D`):** *"We didn’t get to experience the water park"* — dành trọn ngày cho khu trò chơi nên bỏ lỡ công viên nước.
4. **`L47` (Google Maps, 2★, 5 tháng trước — `chi_phi_phu_phi`):** *"Thu thêm vé ngồi VIP 250k cho 20 phút xem show thủy cung mà không hề thông báo khi mua vé ngoài cổng."*
5. **`L33` (Google Maps, 1★, 10 tháng trước — `dong_cua_bao_tri; lich_trinh`):** *"Mua vé combo Safari + VinWonders 1,5 triệu mà không được thông báo rõ rằng hầu hết điểm tham quan đóng cửa sớm hơn lịch trình chính."*
6. **`L18` (Google Maps, 1★, 5 tháng trước — `rang_buoc_doi_tuong`):** *"Free vé trẻ dưới 1m nhưng các trò trẻ em đơn giản nhẹ nhàng lại bắt trẻ trên 1m mới được chơi."*
7. **`N46` (Google Maps, 5★, 1 ngày trước — `lich_trinh_di_chuyen_thoi_tiet`):** *"Nên nhanh chân đến khu ngoài trời Thế giới Mạo hiểm ngay khi mở cửa buổi sáng để tránh nắng; buổi trưa vào Thủy cung có điều hòa."*

## 5. Giới hạn của data

- Review Traveloka (`trong_mau = 1`) có ngày cụ thể nhưng thiên về điểm cao (8–10/10); Google Maps Mẫu B (1–2★) thiên về khách đang bực nên tỷ lệ 72% không đại diện cho mọi khách tham quan.
- Review không đo được thời gian khách tốn để tự lên kế hoạch trước chuyến đi.
- **→ Kiểm lại bằng nguồn thứ 2:** Phỏng vấn trực tiếp **≥3 bạn cùng lớp L3A** từng đi khu vui chơi lớn trong thời gian gần đây để kiểm chéo mức độ nghiêm trọng và thời gian lãng phí.
