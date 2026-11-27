# Canvas — BanhBotLoc · Track C

> Cập nhật CP2, 27/11/2026. C1 · Xếp lịch trình một ngày ở khu vui chơi.

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt | **Track C · C1.** Xếp lịch một ngày ở VinWonders Phú Quốc cho phụ huynh tự tổ chức chuyến đi cùng con nhỏ. |
| 2 | Người dùng chính (một vai cụ thể) | Phụ huynh tự lên lịch cho gia đình có con nhỏ lần đầu đi VinWonders Phú Quốc. |
| 3 | Pain một câu | Khi tự xếp một ngày ở VinWonders Phú Quốc, phụ huynh phải đối chiếu giờ show, giờ đóng cửa từng khu, thời gian đi bộ và điều kiện của trẻ, nên dễ phải bỏ điểm ưu tiên hoặc phát sinh chi phí ngoài dự kiến. |
| 4 | Bằng chứng đầu | **4/20 review Traveloka** đề cập giới hạn một ngày hoặc khuyên chia lịch theo ngày. R02 mô tả khu vui chơi là “The area is hideously huge”. **7/60 review Google Maps mới nhất** nêu ít nhất một vấn đề về lịch trình, đóng cửa hoặc điều kiện tham gia. Mẫu riêng **36/50 review 1–2 sao** cho biết những lỗi cần kiểm thử, gồm cả phụ phí. Nhóm dự kiến kiểm lại với ít nhất 3 phụ huynh ngoài nhóm. [Cách lấy mẫu và trích dẫn](evidence/data-mining.md) |
| 5 | **Lát cắt MỘT CÂU** | Một phụ huynh đưa ngày, khung giờ, ngân sách, số người lớn, chiều cao từng trẻ và hoạt động ưu tiên để AI chọn điểm chơi và thứ tự ghé cho một ngày ở VinWonders Phú Quốc, rồi nhận lịch theo giờ kèm tổng chi phí. |
| 6 | AI tự làm đến đâu + lý do | AI đề xuất điểm và thứ tự. Python tính giờ, chi phí và kiểm lịch trước khi hiển thị. Hỏi đúng mục còn thiếu nếu chưa biết chiều cao của trẻ hoặc khung giờ. Phụ huynh quyết định dùng lịch hay sửa ưu tiên vì lịch sai có thể làm gia đình mất thời gian, lỡ show hoặc vượt ngân sách. |
| 7 | Phân công có tên | **Nguyễn Trung Duy** (Đội trưởng): Product, `spec.md`, `evidence/`, nộp CP · **Vũ Quang Dũng**: `codebase/`, `data/` · **Vũ Đức Tâm**: `eval/`, `validation/` · **Nguyễn Trường Thành**: `cost/`, phỏng vấn, `demo-slides.pdf` |
| — | *(CP2)* Đã đổi gì so với CP1 | Chọn một vai là phụ huynh có con nhỏ, một công viên là VinWonders Phú Quốc và một ngày đi chơi. AI chọn điểm và thứ tự, Python kiểm giờ, phí và điều kiện tham gia. Nếu thiếu chiều cao hoặc khung giờ, trợ lý hỏi đúng phần đó. |
