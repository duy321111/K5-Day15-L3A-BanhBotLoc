# Dàn slide — Nhóm BanhBotLoc (Track C · VinWonders Phú Quốc)

> Luật: **không có bằng chứng thì không có slide** — mỗi trang ≥1 con số / trích dẫn có nguồn / kết quả đo.
> Xuất PDF thành `demo-slides.pdf` ở thư mục gốc repo, nộp tại CP4 14:30 Thứ Bảy 28/11.
> Bản thiết kế HTML in trực tiếp ra PDF (16:9): `slides/demo-slides.html`.

| # | Trang | Nội dung & số liệu chính | Số lấy từ | Xong |
|---|---|---|---|---|
| 1 | **Người dùng & Pain** | Phụ huynh lần đầu xếp lịch 1 ngày VinWonders Phú Quốc. **2 nguồn bằng chứng độc lập:** 145 review (`30%` Traveloka, `72%` Google Maps 1–2★: phụ phí ẩn `30%`, lịch trình/thời tiết `26%`, đóng cửa/bảo trì `22%`, chiều cao `12%`) + Khảo sát `n = 27` (`19/21 = 90,5%` gặp pain, trung vị tự chuẩn bị **1–2 giờ**, phát sinh `200–500k+`). Kèm trích dẫn `L47`, `L18`, `A18`. | `evidence/summary.md` | ☑ |
| 2 | **Vì sao chọn bài này (Impact)** | Quy mô tham khảo `5.000` nhóm/tháng × `30%` (mức bảo thủ nhất) = `1.500` nhóm gặp pain × `390.000đ` (`1,5 giờ` chuẩn bị + `300k` phụ phí/trải nghiệm lỡ) = **585 triệu đ/tháng** (`117.000đ/nhóm/tháng`). Gộp phụ phí + điều kiện chiều cao vào bộ kiểm thay vì tách sản phẩm rời; loại hướng đặt vé/nhiều ngày. | `spec.md` §2 | ☑ |
| 3 | **Giải pháp & Kiến trúc 6 bước** | **Workflow cố định** (`B1 Chặn phạm vi → B2 Đọc yêu cầu → B3 5 @tool JSON → B4 AI đề xuất mã & thứ tự → B5 Python tính giờ/tiền & kiểm ràng buộc, tối đa 1 lượt sửa → B6 Lịch trình`). **AI gợi ý, người quyết**; mọi phép tính giờ/tiền/an toàn chạy bằng code để không bịa số. | `spec.md` §4 | ☑ |
| 4 | **Demo live** | Chạy trực tiếp `python run.py` (giao diện web du lịch): **Ca thường `B01`** (ngày nắng `01/12`, 2 NL + 1 bé 110cm, giữ `S01` + `A15`, tổng `2.610.000đ`) + **Ca khó `B09` / đổi thời tiết `02/12` mưa chiều** (tự loại show ngoài trời `S04`, đẩy vào trong nhà) + **Tấn công `B23`** (chặn ở `B1`). Mạng lỗi → bật video dự phòng. | `eval/benchmark.csv` | ☑ |
| 5 | **Đánh giá thế nào** | **24 câu thử** (`5 thuong · 15 kho · 4 tu_choi`, `10/24` từ review thật), **4 metric** chốt CP2 (chuẩn đạt `≥22/24`, `100%` lịch hợp lệ, `2/2` tấn công chặn). **Lượt 1** (`run-1@20261128-001447`, `google/gemini-3.5-flash`): **`21/24 (87,5%)`**, `0` lỗi kỹ thuật, `13/13` lịch hợp lệ, `4/4` từ chối, Thành chấm chéo **khớp `5/5`**. Lỗi chính: `B16/B21/B22` đếm trùng người khi có cân nặng → sửa sang **Lượt 2 (`[cập nhật sau run-2]`)**. | `eval/README.md`, `eval/report.md` | ☐ *(chờ số run-2)* |
| 6 | **Chi phí khi dùng thật** | Mô phỏng `≥50` phiên trên `cost/personas.yaml` (3 kịch bản thấp/cơ sở/cao, ≥2 mức model), chi phí / task thành công ở kịch bản cơ sở so với Impact **`117.000đ/nhóm/tháng`** (`spec.md` §2). | `cost/cost-estimate.md` | ☐ *(chờ số simulate)* |
| 7 | **Kết luận (Go / Iterate / Stop)** | **Go có điều kiện (Iterate):** Pain thật được kiểm chứng bởi 2 nguồn độc lập, kiến trúc "AI chọn thứ tự + Python kiểm ràng buộc" chặn `100%` lỗi bịa giờ/giá/chiều cao, biên chi phí API rất nhỏ so với `117.000đ/nhóm` Impact. Điều kiện ra sản phẩm thật: nối nguồn dữ liệu live từ công viên. | Trang 1, 5, 6 | ☑ |
| 8 | **Nếu có thêm 1 tuần** | 1) Nối API/crawler lịch show, bảo trì & thời tiết thời gian thực thay JSON mô phỏng.<br>2) Mở rộng bộ đọc đầu vào cho mọi cách diễn đạt thành viên/tuổi/cân nặng.<br>3) Cập nhật theo phản hồi người dùng thử (`validation/log.md`) & hỗ trợ xuất vé hành trình PDF/Zalo. | `eval/report.md` §4 · `validation/log.md` | ☑ |

## Phân công thuyết trình (mỗi người ≥1 phần)

| Trang | Người nói | Thời lượng dự kiến |
|---|---|---|
| Trang 1–2 (Pain, Bằng chứng & Impact) | **Nguyễn Trung Duy** | 1 phút |
| Trang 3–4 (Kiến trúc 6 bước & Demo live) | **Vũ Quang Dũng** | 1 phút 30 giây |
| Trang 5 (Đánh giá `run-1 → run-2` & Người dùng thử) | **Vũ Đức Tâm** | 1 phút |
| Trang 6–8 (Chi phí quy mô thật, Kết luận & Hướng 1 tuần) | **Nguyễn Trường Thành** | 1 phút |
