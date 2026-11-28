# Tóm tắt mô phỏng simulate-1@20261128-102706

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| xep_mot_lan | 6 | 2 | 435 | 195 | 0.2 | 6.5 |
| so_sanh_nhieu_phuong_an | 1 | 4 | 9885 | 2232 | 4.0 | 34.0 |
| doi_lich_trong_ngay | 7 | 2 | 0 | 0 | 0.0 | 5.0 |

Tỉ lệ đạt dùng để tính: 21/24 (88%) — lượt run-1@20261128-001447

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-1.csv (--rate-from). ⚠️ Lượt này chạy bằng google/gemini-3.5-flash, mô phỏng đo trên gemini-3.5-flash — khác model.

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (1.000 người) | Chi phí / tháng — cơ sở (5.000 người) | Chi phí / tháng — cao (20.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash (vào 1.5 · ra 9.0 $/1M) | $0.0035 | $0.0040 | $0.0019 | $11.44 | $57.20 | $228.78 | $0.0114 |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.00088 | $0.0010 | $0.00047 | $2.81 | $14.06 | $56.22 | $0.0028 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.1) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 36/50.
