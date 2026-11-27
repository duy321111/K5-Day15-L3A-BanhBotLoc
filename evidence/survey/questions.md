# Khảo sát (nguồn 2) — bộ câu hỏi, kênh gửi, giờ mở / chốt

> Hai form chạy song song, hỏi khác nhau → đếm riêng (`count_survey.py`). Kết quả: `results-form-A.csv`, `results-form-B.csv`. Tổng hợp: `ket-qua.md`.
> Cả hai form ẩn danh, không thu tên / email / SĐT. File CSV trong thư mục này không có cột nhận ra người trả lời.

## Form A — "Khảo sát nhanh (1 phút): Trải nghiệm đi khu vui chơi giải trí 1 ngày" (Nguyễn Trung Duy)

- Link: https://docs.google.com/forms/d/e/1FAIpQLSfAWCiaQ-CNzrZlQSOa-q71qQk1RxnvGJFJSdhK1OpZ59bFuw/viewform
- Kênh gửi: __ *(Duy điền)* · Phiếu nhận: **27/11/2026 17:01 → 17:27** · Xuất CSV: 27/11/2026 tối · n = 21
- Mô tả form ghi rõ: ẩn danh, phục vụ dự án Hackathon AI20K nhóm BanhBotLoc.

| # | Câu hỏi (nguyên văn) | Kiểu |
|---|---|---|
| 1 | Trong 2 năm gần đây, bạn đã từng đi khu vui chơi giải trí lớn nào trong 1 ngày (như VinWonders, Sun World, Suối Tiên, Đầm Sen...) chưa? | Chọn một: đi cùng gia đình (có trẻ nhỏ hoặc người lớn tuổi) · đi cùng nhóm bạn / người yêu · đi một mình · chưa từng đi |
| 2 | Trước chuyến đi gần nhất, bạn mất khoảng bao lâu để tự tìm hiểu lịch show, giờ mở/đóng cửa, giá vé và sắp xếp lịch trình? | Chọn một |
| 3 | Trong chuyến đi gần nhất đó, bạn ĐÃ GẶP những tình huống nào sau đây? (Chọn tất cả đáp án đúng) | Chọn nhiều (6 lựa chọn) |
| 4 | Hậu quả lớn nhất bạn đã gặp từ những tình huống trên là gì? | Chọn một |
| 5 | Nếu phát sinh chi phí ngoài dự kiến trong khu vui chơi ở chuyến gần nhất, số tiền chênh khoảng bao nhiêu / nhóm? | Chọn một |
| 6 | Kể ngắn 1 câu về lần đi khu vui chơi khiến bạn thấy phiền hoặc tiếc nhất (nếu có): | Đoạn văn, không bắt buộc |
| 7 | Trong 1 năm, bạn thường đi khu vui chơi giải trí lớn hoặc chuyến đi 1 ngày cần tự xếp lịch khoảng mấy lần? | Chọn một |
| 8 | Ở chuyến đi gần nhất, bạn đã dùng cách nào để tìm thông tin giờ mở cửa, lịch show và giá vé? (Chọn tất cả đáp án đúng) | Chọn nhiều |
| 9 | Khi kế hoạch giữa ngày bị vỡ (trời mưa, trò bảo trì, xếp hàng quá lâu), ở chuyến gần nhất bạn đã xử lý thế nào? | Chọn một |

Lựa chọn đầy đủ của từng câu: xem tiêu đề cột và giá trị trong `results-form-A.csv`.

## Form B — "Khảo sát lần gần nhất anh/chị đi khu vui chơi lớn (5 phút)" (Nguyễn Trường Thành)

- Link: https://docs.google.com/forms/d/e/1FAIpQLSfB3PcaIiZEfEcGA1NOf2DLs5vy6naMOlKZAcgCy7XiwechqQ/viewform
- Kênh gửi: người thân, Zalo *(Thành bổ sung)* · Phiếu nhận: **27/11/2026 18:18 → 19:37** · n = 6
- **Form bị sửa trong lúc thu:** B01–B02 trả lời bản đầu (câu 1 là "Anh/chị là:", có câu "đã đi chưa", chiều cao bé, đồng ý trích dẫn — 3 cột cuối trong CSV, đã ghi chú "câu cũ"); B03–B06 trả lời bản sau (câu 1 về 1 năm gần đây, câu 2 "đi cùng ai", không còn câu đồng ý).

| # | Câu hỏi (bản sau, nguyên văn) | Kiểu |
|---|---|---|
| 1 | Trong 1 năm gần đây, bạn đã đi khu vui chơi giải trí lớn hoặc những nơi tương tự như công viên nước, Resorts nào trong 1 ngày chưa (VinWonders, Sun World, Đầm Sen, Suối Tiên…)? | Chọn một |
| 2 | Lần gần nhất, bạn đi cùng ai? (chọn tất cả) | Chọn nhiều |
| 3 | Trước hôm đó, nhà mình tìm hiểu và lên kế hoạch bằng cách nào? | Chọn nhiều |
| 4 | Ai trong nhà là người tìm hiểu và lên lịch? | Trả lời ngắn |
| 5 | Việc tìm hiểu và lên lịch đó mất khoảng bao lâu (cộng cả các lần mở ra xem lại)? | Chọn một |
| 6 | Trong ngày hôm đó, có hoạt động nào phải đổi giờ hoặc bỏ không? Anh/chị kể lại chuyện đã xảy ra. | Đoạn văn |
| 7 | Có khoản tiền nào phải trả mà anh/chị không biết trước không? Là khoản gì, khoảng bao nhiêu? | Đoạn văn |
| 8 | Nếu được làm lại ngày hôm đó, anh/chị sẽ làm khác điều gì? | Đoạn văn |
| 9 | Trong 12 tháng qua, anh/chị đã đi khu vui chơi lớn kiểu này mấy lần? | Chọn một |
| 10 | Có điều gì về việc chuẩn bị cho ngày đó mà form chưa hỏi nhưng anh/chị thấy quan trọng? | Đoạn văn |
