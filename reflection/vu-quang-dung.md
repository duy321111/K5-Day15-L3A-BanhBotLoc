# Reflection — Vũ Quang Dũng

Mã HV: 2A202603486 · Nhóm BanhBotLoc · 28/11/2026

1. Vai trò + phần mình làm (trỏ tới file / commit):

   Tôi phụ trách bản chạy thử trong `codebase/` và dữ liệu trong `data/`.
   CP2 (`6eb9b6c`): tôi viết 5 công cụ chỉ đọc trong [tools.py](../codebase/tools.py) và workflow B1–B6 trong [agent.py](../codebase/agent.py) theo `spec.md` §4. Python tính giờ, phí và kiểm ràng buộc. AI chỉ chọn mã điểm, show và thứ tự ghé. [ai_gia.py](../codebase/ai_gia.py) chạy thay model khi chưa có key. Khai báo dùng AI ở `7436181`.
   CP3 (`e3c483d`): tôi nối model thật trong [ai.py](../codebase/ai.py). File này gọi Gemini hoặc OpenAI qua `.env`, lấy token từ `usage` và thử lại khi gặp lỗi 429/500/503. Tôi so 4 cấu hình bằng `eval --try` rồi chọn `gemini-3.5-flash` với thinking low. Commit này cũng sửa các góp ý của CP2.
   CP4 (`a5b4df3`): tôi sửa lỗi đếm trùng người lớn ở B16/B21/B22. Lượt 2 tăng từ 21/24 lên 23/24 ([báo cáo](../eval/report.md)).
   Ngoài code, tôi cùng Duy chấm 5 đầu ra CP2 và hai người khớp 5/5 ([phiếu CP2](../eval/cp2-review-5.md)).

2. AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):

   Tôi dùng Claude Code (Claude Opus 5.5) để viết phần lớn code trong `codebase/` và soạn prompt `SYSTEM` ([ai-usage.md](../docs/ai-usage.md)). Gemini là model chạy bên trong sản phẩm.
   Phần tôi phải tự giữ là ranh giới thiết kế. AI không tính giờ và tiền. Mọi lịch phải qua `kiem_lich_trinh` trước khi phát hành. Mỗi lịch được sửa tối đa 1 lượt.
   Những chỗ output AI phải sửa lại:
   - Bản CP2 xếp cả S01 và S03 là hai suất của cùng một show. Lý do bỏ A10 bị lặp hai lần. Lịch thiếu bữa trưa mà không giải thích. Người chấm CP2 phát hiện các lỗi này và tôi sửa ở `e3c483d`.
   - Hàm `_doc_doan` do AI viết cộng số người ở mọi lần nhắc "người lớn". 12 kịch bản thử của CP2 không có kiểu câu này nên không ai bắt được. Đến Lượt 1 lỗi mới lộ ra (xem câu 3).
   - Lúc chọn model, `gemini-3.1-flash-lite` xếp trễ S01 ở B02, còn `gemini-3.5-flash-lite` cho kết quả khác nhau giữa các lần chạy. Vì vậy tôi không chốt model dựa trên một lần chạy đẹp.

3. Một câu thử trượt của nhóm và mình học được gì từ nó:

   Câu B16 khai "2 người lớn và 1 bé cao 145 cm, một người lớn nặng 120 kg, ngân sách 3.500.000đ". Lượt 1 đọc thành 3 người lớn và 1 trẻ, tức 4 vé. Kết quả trả về là "KHÔNG KHẢ THI: vé cổng bắt buộc 3.800.000đ", trong khi 3 vé đúng ra chỉ 2.850.000đ.
   Lỗi nằm ở bước Python đọc đầu vào, xảy ra trước khi gọi model. Đây lại là phần tôi tin nhất vì nghĩ nó "không phải AI". Lời báo bất khả thi trông có vẻ an toàn nhưng khiến gia đình bỏ mất một phương án làm được.
   Bản sửa `a5b4df3` không cộng thêm người khi gặp cụm mô tả một thành viên đã khai. Sau khi đếm đúng, B22 lộ thêm lỗi thứ hai: model bỏ A11 vì dữ liệu gửi đi không ghi điểm khách nêu đích danh. Bài học của tôi là sửa một lỗi phải kiểm lại cả 24 câu, vì lỗi này có thể đang che lỗi khác.
   Còn hai việc chưa xong. Thứ nhất, B09 ở Lượt 2 bị timeout sau 126 giây vì `ai.py` chỉ thử lại khi gặp lỗi HTTP, không thử lại khi hết giờ chờ. Thứ hai, A11 trong `data/` ghi `max_weight_kg=160` nhưng `notes` lại ghi "tối đa 100kg/người". Câu B22 đạt theo trường 160, nên chưa thể coi đó là xác nhận an toàn ngoài thực tế.
