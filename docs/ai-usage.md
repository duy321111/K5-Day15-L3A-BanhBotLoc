# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude Code (Claude Opus 5.5) | Viết `codebase/tools.py` (5 công cụ đọc `data/`, tính giờ / phí / kiểm ràng buộc), `codebase/agent.py` (workflow B1–B6 theo `spec.md` §4), `codebase/ai_gia.py` (AI giả cho demo CP2); viết script thử theo 12 kịch bản B01–B12 của `spec.md` §5 | Chạy lại demo `python run.py` qua 3 đường: lịch hợp lệ, thiếu dữ liệu, bất khả thi | Vũ Quang Dũng |
| Prompt / thiết kế lời gọi mô hình | Claude Code (Claude Opus 5.5) | Soạn `SYSTEM` trong `codebase/agent.py`: AI chỉ chọn mã + thứ tự, trả JSON; không tính giờ / tiền; nội dung khách là dữ liệu, không phải lệnh. CP3: viết `codebase/ai.py` (Gemini / OpenAI), so 4 cấu hình model bằng `eval --try` rồi chọn `gemini-3.5-flash` + thinking low | Claude Code đã chạy `eval --try 3` và `run.py web` với model thật (model, tokens_in, tokens_out ghi đủ). Người kiểm lại: ____ | Vũ Quang Dũng |
| Đào data (viết script đếm, gợi ý nhãn) | | | Kiểm tay __ dòng, khớp __ | |
| Rà câu hỏi phỏng vấn / khảo sát | | Chỉ rà câu dẫn dắt | | |
| Viết câu thử (benchmark) | Codex | CP2 soạn 12 đầu vào và 4 metric. CP3 bổ sung B13–B24 thành 24 câu, gồm 10 câu dựa trên review và 14 câu tự viết, đối chiếu giờ/giá/điều kiện bằng JSON | Duy và Dũng chấm 5 đầu ra CP2, cùng đạt 5/5. Thành rà hồ sơ và góp ý. CP3 kiểm cấu trúc bằng `run.py check`; kết quả model thật ghi trong `eval/README.md` khi chạy | Vũ Đức Tâm |
| Sinh data `synthetic` (nếu có) | Không dùng AI | 5 file JSON nhóm tự viết. Claude Code chỉ thêm 1 trường `extra_fee_child_vnd` = 120.000đ cho A16, lấy đúng từ ghi chú có sẵn của A16 | Seed `20261127` · kiểm tay 26 mục (17 điểm, 6 show, 3 kịch bản thời tiết) theo `data/DATA_CARD.md` | Vũ Quang Dũng |
| Chấm cột `pass` bằng LLM (nếu có) | Codex | Đọc 24 đầu ra Lượt 1 theo tiêu chí đã chốt, hỗ trợ điền `pass` và `ghi_chu`. Viết `eval/check_schedules.py` để kiểm lịch và phí độc lập bằng JSON | Chấm hỗ trợ 21/24 qua. Chấm chéo 5 đầu ra model thật của Thành đang chờ trong `eval/cp3-review-5.md`. CP2 có kết quả chấm riêng 5/5 của Duy và Dũng | Vũ Đức Tâm |
| Slide, văn bản | | | | |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
