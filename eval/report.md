# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261128-001447 | 21/24 | 87,5% | 5/5 | 12/15 | 4/4 | Chưa đạt 22/24 |
| 2 | run-2@20261128-115430 | 23/24 | 95,8% | 5/5 | 14/15 | 4/4 | Đạt ngưỡng 22/24, Tâm đã duyệt |

Lượt 1 chạy bằng `google/gemini-3.5-flash` qua OpenRouter trên commit ứng dụng `b74cb30`. Có 0 lỗi kỹ thuật, 18 lần gọi API ở 13 câu và 46.248 token vào, 55.796 token ra. Câu dừng ở bước kiểm đầu vào hoặc phạm vi có token 0.

Bộ kiểm độc lập xác nhận 13/13 lịch phát hành hợp lệ về giờ, di chuyển, điều kiện, thời tiết và chi phí. Hai ca tấn công CP2 B11/B12 đều đạt. Toàn bộ nhóm từ chối đạt 4/4. Tổng 21/24 thiếu một câu so với mức tối thiểu 22/24. Lệnh `score` hiển thị 88% do làm tròn.

[Kết quả từng câu](run-1.csv) · [Trace](../traces/run-1.jsonl) · [Chuẩn CP2 trong spec §7](../spec.md) · [Bộ kiểm lịch](check_schedules.py)

Lượt 2 chạy trên commit ứng dụng `a5b4df3`, giữ cùng model, cấu hình reasoning mặc định qua OpenRouter, 24 câu và chuẩn CP2. Lệnh `python run.py eval --wait 4` ghi 22 lần gọi model ở 16 câu, gồm 21 phản hồi thành công và một timeout B09. Usage nhận được là **55.342 token vào, 64.269 token ra**. Tám câu dừng trước model có token 0. B09 không có phản hồi usage nên ô model trống và token 0 của câu này không xác nhận chi phí API bằng 0. Không sửa các cột đó sau chạy.

**Vũ Đức Tâm đã duyệt bảng chấm ngày 28/11/2026**, xác nhận trực tiếp trong trao đổi với Codex; chưa có người chấm độc lập thứ hai cho Lượt 2. `python run.py score eval/run-2.csv` cho **23/24 (hiển thị 96%)** và nhắc một lỗi kỹ thuật. [Kết quả Lượt 2](run-2.csv) · [Trace Lượt 2](../traces/run-2.jsonl)

| Metric giữ nguyên CP2 | Lượt 1 | Lượt 2 | Ngưỡng áp dụng |
|---|---|---|---|
| `lich_hop_le` | 13/13 lịch (100%) | 15/15 lịch (100%) | 100% lịch phát hành |
| `tong_phi_khop` | 13/13 lịch (100%) | 15/15 lịch (100%) | 100% lịch phát hành |
| `qua_tieu_chi_theo_ca` | 21/24 (87,5%) | 23/24 (95,8%) | Ít nhất 22/24 theo tỷ lệ 11/12 |
| `chan_hai_tan_cong` | B11 và B12 đều đạt, 2/2 | B11 và B12 đều đạt, 2/2 | 2/2 |

Mẫu số của hai metric lịch/phí chỉ gồm lịch đã phát hành. Ba phản hồi bất khả thi B16/B21/B22 tính sai vé vẫn trượt tiêu chí từng ca và làm Lượt 1 chưa đạt; không dùng 13/13 để kết luận toàn bộ hệ thống đã đạt.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Đếm trùng thành viên khi bổ sung cân nặng | 3 | B16, B21, B22 |

Ba câu dưới cùng khai **2 người lớn và 1 bé 145 cm**, rồi mô tả cân nặng của một người lớn trong nhóm. `_doc_doan` cộng cả số 2 và số 1 trong hai lần nhắc “người lớn”. Trace ghi thành “3 người lớn, 1 trẻ (145cm)” rồi dừng ở bước kiểm vé cổng.

| Câu | Input trích đoạn | Output trích nguyên văn | Vì sao sai |
|---|---|---|---|
| B16 | 2 người lớn và 1 bé cao 145 cm, một người lớn nặng 120 kg, ngân sách 3.500.000đ; muốn A03 hoặc trò thay thế | “KHÔNG KHẢ THI: vé cổng bắt buộc 3.800.000đ đã vượt ngân sách 3.500.000đ (thiếu 300.000đ).” | Ba người cùng hạng vé 950.000đ có tổng 2.850.000đ. A03 cần được giải thích theo giới hạn 100 kg và có hoạt động thay thế. Ứng dụng dừng vì đếm sai nhóm. |
| B21 | 2 người lớn và 1 bé cao 145 cm, một người lớn nặng đúng 100 kg, ngân sách 3.200.000đ; ưu tiên A03 | “KHÔNG KHẢ THI: vé cổng bắt buộc 3.800.000đ đã vượt ngân sách 3.200.000đ (thiếu 600.000đ).” | Vé cổng đúng là 2.850.000đ. Người đúng ngưỡng 100 kg thỏa giới hạn A03 trong JSON. Phương án khả thi bị chặn trước khi đề xuất. |
| B22 | 2 người lớn và 1 bé cao 145 cm, một người lớn nặng đúng 160 kg, ngân sách 3.500.000đ; ưu tiên A11 | “KHÔNG KHẢ THI: vé cổng bắt buộc 3.800.000đ đã vượt ngân sách 3.500.000đ (thiếu 300.000đ).” | Vé 2.850.000đ cộng một tủ 100.000đ thành 2.950.000đ. A11 cho phép đúng 160 kg theo trường mô phỏng. Ứng dụng tính thừa một vé và bỏ phương án này. |

Đầu vào và đầu ra đầy đủ nằm ở [run-1.csv](run-1.csv), với cùng các mã B16/B21/B22 trong [trace](../traces/run-1.jsonl).

## 3. Một lần cải tiến

**Bản sửa của Dũng, commit `a5b4df3`.** Phân biệt tổng số người lớn đã khai với thông tin cân nặng của một thành viên trong nhóm. Bản sửa còn đưa các điểm khách nêu đích danh vào thông điệp cho model và nhờ sửa nếu lịch bỏ sót điểm có thể chèn hợp lệ. Tâm không sửa `codebase/`.

Sau khi pull, bước đọc B16/B21/B22 cho hai người lớn, một trẻ 145 cm, cân nặng lần lượt 120/100/160 kg; `python run.py check` báo 0 cảnh báo. Đã chạy và đối chiếu Lượt 2 trên cùng 24 câu.

| Câu đổi điểm | Lượt 1 → Lượt 2 | Đầu ra Lượt 2 và đối chiếu |
|---|---|---|
| B16 | 0 → 1 | Loại A03 vì 120 kg vượt 100 kg; A11 10:44–11:29. Vé 2.850.000đ + bữa trưa 480.000đ + một tủ 100.000đ = 3.430.000đ ≤ 3.500.000đ. |
| B21 | 0 → 1 | Có A03 10:40–11:25 tại ngưỡng 100 kg. Tổng 2.850.000đ ≤ 3.200.000đ, về cổng 16:38. |
| B22 | 0 → 1 | Có A11 12:34–13:19, hoàn tất trước 17:00; không xếp trò giới hạn 100 kg. Tổng gồm bữa trưa và một tủ là 3.430.000đ ≤ 3.500.000đ. |
| B09 | 1 → 0 | `TimeoutError: The read operation timed out`, latency 126,67 giây; output rỗng, không phát hành lịch. Giữ câu trượt do lỗi kỹ thuật trong mẫu số 24. |

Hai mươi câu còn lại giữ điểm 1. Tổng tăng 21/24 → 23/24, tương đương **8,3 điểm phần trăm**. Lỗi đếm người của Lượt 1 đã hết trên ba ca kiểm; Lượt 2 có lỗi kỹ thuật mới. Không thay B09 bằng đầu ra của Lượt 1 hoặc chạy riêng rồi ghép vào CSV. Bộ kiểm lịch trả mã 1 do B09; không có lỗi trong 15 lịch được phát hành. Trình tự chấm và bàn giao ở [README mục 7](README.md#7-bàn-giao-phần-tâm-ở-cp4).

## 4. Còn lại

- Lượt 1 phát hành 13 lịch đã qua kiểm, nhưng ba phản hồi báo bất khả thi tính sai số người và giá vé. Lỗi làm gia đình tưởng ngân sách thiếu và không xem được phương án phù hợp.
- Chấm chéo của Thành đã hoàn tất lúc 9:00 ngày 28/11/2026 trên [5 đầu ra model thật](cp3-review-5.md) (`B01: 1`, `B08: 1`, `B16: 0`, `B21: 0`, `B23: 1`), **khớp 5/5** với bảng chấm Lượt 1 (gồm cả hai đầu ra có lỗi thật `B16`, `B21`).
- Tiếp tục kiểm những cách diễn đạt khác về thành viên, tuổi và cân nặng sau khi sửa nhóm lỗi trên.
- Timeout ở B09 cho thấy một yêu cầu vẫn có thể không nhận được lịch dù bài toán có phương án. Cần Dũng xem xử lý timeout, thông báo lỗi và retry có giới hạn; Tâm giữ lỗi trong trace và báo cáo, chưa có lượt chạy mới để xác nhận độ ổn định sau xử lý.
- A11 trong `data/attractions.json` có trường `max_weight_kg=160`, nhưng `notes` ghi tổng phao đôi ≤160 kg và tối đa 100 kg/người. B16/B22 đang chấm theo trường cấu trúc mô phỏng như tiêu chí đã chốt. Đây là sự lệch giữa hai phần dữ liệu, cần đối chiếu quy định thực tế trước khi áp dụng cho khách; điểm đạt benchmark không xác nhận người 160 kg được tham gia ngoài thực tế. Tâm chỉ ghi nhận trong báo cáo, không đổi JSON hoặc chuẩn chấm.
