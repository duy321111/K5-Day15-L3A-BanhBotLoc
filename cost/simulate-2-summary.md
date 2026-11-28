# Tóm tắt mô phỏng simulate-2@20261128-120014

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| xep_mot_lan | 21 | 2 | 4336 | 999 | 1.7 | 14.0 |
| so_sanh_nhieu_phuong_an | 15 | 4 | 9022 | 2258 | 3.5 | 28.3 |
| doi_lich_trong_ngay | 14 | 2 | 4394 | 947 | 1.6 | 14.9 |

Tỉ lệ đạt dùng để tính: 21/24 (88%) — lượt run-1@20261128-001447

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-1.csv (--rate-from). ⚠️ Lượt này chạy bằng google/gemini-3.5-flash, mô phỏng đo trên gemini-3.5-flash — khác model.

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (1.000 người) | Chi phí / tháng — cơ sở (5.000 người) | Chi phí / tháng — cao (20.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash (vào 1.5 · ra 9.0 $/1M) | $0.0209 | $0.0239 | $0.0092 | $25.43 | $127.13 | $508.54 | $0.0254 |
| gemini-3.5-flash-lite (vào 0.3 · ra 2.5 $/1M) | $0.0051 | $0.0059 | $0.0023 | $6.24 | $31.19 | $124.75 | $0.0062 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.6) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
