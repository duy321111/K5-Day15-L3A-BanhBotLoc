# Data card — dữ liệu bản chạy thử dùng

> Điền theo guide bước 2.4 (chấm ở rubric R4). Mọi dữ liệu chạy thử đều để trong `data/`; không chứa dữ liệu cá nhân thật của bất kỳ ai.

## Dataset 1 · Review công khai VinWonders Phú Quốc (Google Maps)

| | |
|---|---|
| Dùng để làm gì | Đào bằng chứng pain (`evidence/data-mining.md`) · lấy tình huống thật để tạo ≥1/3 câu thử trong `eval/benchmark.csv` |
| Từ đâu | Trang Google Maps công khai của VinWonders Phú Quốc (4,8★ · 19.752 bài đánh giá) |
| Xử lý những bước gì | Lấy 2 mẫu tách biệt: 60 review mới nhất có chữ (bỏ 21 review chỉ bấm sao) + 50 review thấp nhất (1–2★); ẩn danh hoàn toàn (bỏ tên tài khoản, link hồ sơ), rút gọn ≤2 câu/review, gắn nhãn 6 nhóm pain, đếm bằng `evidence/count_reviews.py` |
| Số dòng / số đoạn | 110 review đã gắn nhãn (`evidence/reviews_labeled.csv`) |
| Phiên bản / ngày lấy | 27/11/2026 |
| Nhãn | **thật** (đã ẩn danh) |
| Giới hạn | Mẫu A (mới nhất) thiên về 5★ khen nhân viên; Mẫu B (1–2★) thiên về khách đang bực. Google Maps chỉ hiện thời gian tương đối (tính từ 27/11/2026). Cần kiểm chéo bằng phỏng vấn ≥3 người thật. |

## Dataset 2 · Bộ dữ liệu khu vui chơi mô phỏng VinWonders Phú Quốc

| | |
|---|---|
| Dùng để làm gì | Nguồn tra cứu cho 5 công cụ của agent (`tra_diem_choi`, `tra_lich_show`, `tra_thoi_tiet`, `uoc_thoi_gian_di`, `kiem_lich_trinh`) · chạy `run.py eval` và `run.py simulate` |
| Từ đâu | Nhóm tự dựng (`synthetic`) dựa trên thông tin công khai tham khảo của VinWonders Phú Quốc (giờ mở cửa, 6 phân khu, giá vé theo chiều cao, lịch show ONCE / Nàng tiên cá / Cho cá ăn) và các phụ phí/ràng buộc trích từ review thật |
| Xử lý những bước gì | Chuẩn hoá thành 5 file JSON cấu trúc sạch: `data/park_info.json`, `data/attractions.json`, `data/shows.json`, `data/travel_times.json`, `data/weather.json` · 27/11: thêm trường `extra_fee_child_vnd` = 120.000đ cho `A16` (lấy đúng từ ghi chú có sẵn của A16) để code tính tiền ăn trẻ em |
| Số dòng / số đoạn | 17 điểm chơi/ăn uống · 6 show diễn · ma trận đi bộ 6×6 phân khu · 3 kịch bản thời tiết · 7 loại phụ phí |
| Phiên bản / ngày lấy | 27/11/2026 (seed cố định: `20261127`) |
| Nhãn | **`synthetic`** (dữ liệu chạy thử, **không phải bằng chứng pain**) |
| Giới hạn | Thời gian chờ (`wait_min_normal`), thời gian đi bộ và 2 trò đang bảo trì (`A06`, `A12`) là giá trị giả lập cố định để kiểm thử tình huống khó, không kết nối trạng thái thời gian thực của VinWonders. |

**Kiểm tra tay data `synthetic`:** Nhóm tự viết thủ công toàn bộ 5 file JSON (seed `20261127`) và kiểm tay 100% (17/17 điểm chơi, 6/6 show, 3/3 kịch bản thời tiết) để đảm bảo cài đủ 4 lớp tình huống khó: đóng cửa sớm 17:00, trò đang bảo trì, giới hạn chiều cao <1m & cân nặng 100–160kg, trùng giờ show (`S03` vs `S04`), mưa giữa ngày và giông bão chiều tối.
