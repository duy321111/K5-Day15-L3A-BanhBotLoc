# Reflection — Nguyễn Trường Thành

Mã HV: 2A202603512 · Nhóm BanhBotLoc · 28/11/2026

1. Vai trò + phần mình làm:

   Tôi phụ trách thu thập và tổng hợp khảo sát, đánh giá eval, kiểm thử quy trình prompt và tính chi phí API cho mỗi lượt gọi model.
   Tôi gom nguồn bằng chứng thứ 2 từ hai form khảo sát (n = 21 và n = 6), tổng hợp thành [kết quả khảo sát](../evidence/survey/ket-qua.md) kèm script đếm chạy lại được ([count_survey.py](../evidence/survey/count_survey.py)) — commit `0373c0c`.
   Ở CP3 tôi chấm chéo 5 đầu ra Lượt 1 (B01, B08, B16, B21, B23) trên [phiếu CP3](../eval/cp3-review-5.md) — commit `c59619d`; hai câu B16, B21 tôi chấm 0 vì hệ thống đọc nhầm ngữ cảnh, coi phần mô tả cân nặng của một người lớn là thêm một người nên tính vé vượt ngân sách.
   Ở CP4 tôi dựng [persona chi phí](../cost/personas.yaml), chạy mô phỏng 50 phiên [`simulate-2`](../cost/simulate-2.csv) (0 phiên lỗi) và viết [ước tính chi phí](../cost/cost-estimate.md): ~673đ / gia đình / tháng với `gemini-3.5-flash` — commit `2169668`, `e1ab499`.
   Tôi quay video 30 giây gọi AI thật (CP3) và video demo dự phòng (CP4, link trong [README](../README.md), commit `74a333c`).

2. AI hỗ trợ mình thế nào:

   Tôi dùng chủ yếu Claude Code: gợi ý bộ câu hỏi khảo sát và kịch bản phỏng vấn, tổng hợp hai form khảo sát thành [kết quả](../evidence/survey/ket-qua.md) kèm script đếm, chạy mô phỏng chi phí `simulate-2` và soạn bản nháp bài tự đánh giá này.
   Chỗ phải sửa lại output AI:
   - Câu hỏi khảo sát AI đề xuất quá cụ thể (chỉ nhắm phụ huynh có con dưới 12 tuổi), khó xin đủ 20 phiếu; tôi nới câu lọc đầu tiên cho mọi người từng đi khu vui chơi và giữ câu "đi cùng ai" để tách nhóm khi tổng hợp.
   - AI chỉ chạy web bằng `python run.py web`, nhưng bản giao diện mới phải chạy bằng `python run.py`; tôi phát hiện khi chạy thử.
   - AI dự đoán chi phí mô phỏng ~$0,18, chi phí thật của `simulate-2` cao hơn nhiều (~$1,05) vì ước tính dựa trên 14 phiên còn lại của lượt lỗi [`simulate-1`](../cost/simulate-1.csv).

3. Một câu thử trượt của nhóm và mình học được gì từ nó:

   B16, B21, B22 trượt ở [Lượt 1](../eval/run-1.csv): khi khách mô tả thêm một người trong nhóm (vd "nặng 100 kg") mà không nói rõ đó là người đã khai, bước đọc yêu cầu trong `codebase/agent.py` (chạy trước khi gọi model) hiểu thành một người mới, tính 4 vé 3.800.000đ thay vì 2.850.000đ rồi báo vượt ngân sách.
   Hệ thống chưa hiểu ngữ cảnh về người và gia đình: cần thêm ví dụ cụ thể cho kiểu câu mô tả này, hoặc hỏi lại khi không chắc thay vì trả lời cụt là không đủ ngân sách.
   Một người chấm thứ hai đánh giá lại các đầu ra là cần thiết để bắt những lỗi như vậy — tôi chấm 0 cho B16, B21 trên [phiếu chấm chéo](../eval/cp3-review-5.md), Dũng sửa ở commit `a5b4df3` và cả ba câu đạt ở [Lượt 2](../eval/run-2.csv).
   Lần tới tôi sẽ viết thêm câu thử có mô tả người tương tự (chiều cao, cân nặng, tuổi của một thành viên đã khai) để tìm ra các lỗi cùng loại sớm hơn.
