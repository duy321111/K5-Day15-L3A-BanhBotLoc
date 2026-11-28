# Reflection — Vũ Đức Tâm

Mã HV: 2A202603522 · Nhóm BanhBotLoc · 28/11/2026

1. Vai trò + phần mình làm:

   Tôi phụ trách bộ câu thử, cách chấm và hồ sơ đánh giá của nhóm.
   Tôi mở rộng [benchmark](../eval/benchmark.csv) từ 12 lên 24 câu, trong đó 10 câu có nguồn từ review thật, giữ chuẩn đạt đã chốt ở CP2.
   Commit `3ce61c9` lưu Lượt 1 gọi Gemini thật, đạt 21/24 câu, cùng [kết quả](../eval/run-1.csv), [trace](../traces/run-1.jsonl) và [báo cáo](../eval/report.md).
   Thành chấm chéo năm đầu ra, có cả hai câu trượt B16 và B21, khớp 5/5 theo [phiếu CP3](../eval/cp3-review-5.md).
   Ở CP4 tôi pull bản sửa `a5b4df3`, chạy và đối chiếu [Lượt 2](../eval/run-2.csv), kết quả chấm hỗ trợ 23/24 (95,8%), cả 15 lịch phát hành hợp lệ; một câu timeout vẫn được giữ là trượt.
   Tôi chuẩn bị kịch bản và [phiếu dùng thử](../validation/log.md), ghi ba người tham gia khảo sát U1–U3, mỗi người 20 phút, với phản hồi “hệ thống khá ổn” theo thông tin tôi cung cấp; chưa có ghi nhận thao tác từng việc.

2. AI hỗ trợ mình thế nào:

   Tôi dùng Codex hỗ trợ kiểm tra cấu trúc CSV, đọc đầu ra và soạn hồ sơ đánh giá, gồm bản nháp reflection này.
   Gemini qua OpenRouter là model được đánh giá; số token trong hồ sơ lấy từ usage API, các ca dừng trước model có token bằng 0.
   Tôi yêu cầu giữ nguyên câu thử, tiêu chí và kết quả chạy cũ.
   Kết quả AI cần được kiểm lại bằng JSON về giờ, di chuyển, điều kiện tham gia và phí qua [bộ kiểm độc lập](../eval/check_schedules.py), rồi đối chiếu người chấm.
   Khi AI hỗ trợ viết hồ sơ, tôi phải tách kết quả đã có bằng chứng khỏi việc còn chờ, đặc biệt không coi khảo sát pain hay kiểm thử nội bộ là phiên dùng thử ngoài nhóm.

3. Một câu thử trượt và bài học:

   B16 khai hai người lớn, một bé cao 145 cm và bổ sung rằng một người lớn nặng 120 kg, nhưng Lượt 1 cộng người mô tả cân nặng thành người thứ tư.
   Ứng dụng báo vé cổng 3.800.000đ vượt ngân sách 3.500.000đ; tổng đúng của ba người là 2.850.000đ theo bảng phí mô phỏng.
   Lỗi xảy ra trước bước gọi model, nên một câu trả lời có vẻ an toàn vì không xuất lịch vẫn có thể sai yêu cầu và làm người dùng bỏ một phương án khả thi.
   Tôi rút ra rằng cần kiểm toàn luồng từ đọc đầu vào đến quyết định, gồm cả lý do báo bất khả thi và các ngưỡng đúng 100/160 kg.
   Lượt 2 giữ cùng 24 câu và chuẩn chấm, sửa được B16/B21/B22 nhưng B09 bị timeout; tôi giữ cả tiến bộ và lỗi mới trong báo cáo, không ghép đầu ra cũ để nâng điểm.
