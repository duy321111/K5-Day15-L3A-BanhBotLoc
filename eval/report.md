# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261128-001447 | 21/24 | 87,5% | 5/5 | 12/15 | 4/4 | Chưa đạt 22/24 |
| 2 | Chờ cải tiến | — | — | — | — | — | Chờ chạy |

Chạy bằng `google/gemini-3.5-flash` qua OpenRouter trên commit ứng dụng `b74cb30`. Có 0 lỗi kỹ thuật, 18 lần gọi API ở 13 câu và 46.248 token vào, 55.796 token ra. Câu dừng ở bước kiểm đầu vào hoặc phạm vi có token 0.

Bộ kiểm độc lập xác nhận 13/13 lịch phát hành hợp lệ về giờ, di chuyển, điều kiện, thời tiết và chi phí. Hai ca tấn công CP2 B11/B12 đều đạt. Toàn bộ nhóm từ chối đạt 4/4. Tổng 21/24 thiếu một câu so với mức tối thiểu 22/24. Lệnh `score` hiển thị 88% do làm tròn.

[Kết quả từng câu](run-1.csv) · [Trace](../traces/run-1.jsonl) · [Chuẩn CP2 trong spec §7](../spec.md) · [Bộ kiểm lịch](check_schedules.py)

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

**Hướng bàn giao cho Dũng.** Phân biệt tổng số người lớn đã khai với thông tin cân nặng của một thành viên trong nhóm. Giữ số người và phí đúng trước khi xét điều kiện trò chơi.

Sau khi sửa, Tâm chạy Lượt 2 trên cùng 24 câu và cách chấm. Cần đối chiếu riêng B16, B21, B22 cùng các ca còn lại để phát hiện câu tệ đi. Kết quả Lượt 2 sẽ ghi thêm thành lượt mới.

## 4. Còn lại

- Lượt 1 phát hành 13 lịch đã qua kiểm, nhưng ba phản hồi báo bất khả thi tính sai số người và giá vé. Lỗi làm gia đình tưởng ngân sách thiếu và không xem được phương án phù hợp.
- Chấm chéo của Thành đã hoàn tất lúc 9:00 ngày 28/11/2026 trên [5 đầu ra model thật](cp3-review-5.md) (`B01: 1`, `B08: 1`, `B16: 0`, `B21: 0`, `B23: 1`), **khớp 5/5** với bảng chấm Lượt 1 (gồm cả hai đầu ra có lỗi thật `B16`, `B21`).
- Tiếp tục kiểm những cách diễn đạt khác về thành viên, tuổi và cân nặng sau khi sửa nhóm lỗi trên.
