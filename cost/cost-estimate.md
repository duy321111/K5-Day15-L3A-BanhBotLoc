# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Chấm ở rubric R6. Người phụ trách: Nguyễn Trường Thành.
> Số **không điền tay**: lấy từ `cost/simulate-2-summary.md` (do `python run.py simulate` sinh ra). Phần quy đổi VND và so với impact là phép tính trên các số đó, ghi rõ tỷ giá.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu — `xep_mot_lan` (0,4 · 1 phiên/tháng · 2 lượt hỏi), `so_sanh_nhieu_phuong_an` (0,3 · 1 phiên · 4 lượt), `doi_lich_trong_ngay` (0,3 · 2 phiên · 2 lượt, chỉ câu khó). Nguồn: khảo sát nguồn 2 (`evidence/survey/ket-qua.md` — 16/27 mất ≥1 giờ lên lịch; 7/21 tự tra điện thoại khi kế hoạch vỡ), review Traveloka 6/20 (`evidence/data-mining.md`); share và số lượt hỏi ghi rõ *(tự ước tính)*.
- **Số người dùng thật** (gia đình dùng trợ lý / tháng): thấp **1.000** · cơ sở **5.000** · cao **20.000**. Nguồn: mốc ~1 triệu lượt khách Phú Quốc / tháng ([Báo Lao Động](https://news.laodong.vn/du-lich/tin-tuc/phu-quoc-don-gan-7-trieu-luot-khach-chi-sau-7-thang-1742886.html), xem 27/11/2026) × tỉ lệ dùng 0,1% / 0,5% / 2% *(tự ước tính)*. Mức cơ sở 5.000 trùng quy mô dùng ở `spec.md` §2.
- **Giá** (USD / 1 triệu token, mức Standard): `gemini-3.5-flash` vào 1,50 · ra 9,00 ([OpenRouter](https://openrouter.ai/google/gemini-3.5-flash), xem 28/11/2026) · `gemini-3.5-flash-lite` vào 0,30 · ra 2,50 ([Google AI Studio pricing](https://aistudio.google.com/docs/pricing), giá ra gồm token suy nghĩ, xem 28/11/2026).
- **Tỉ lệ đạt** dùng để tính: **21/24 (88%) — lượt `run-1@20261128-001447` (lượt 1)**. Lượt 2 (`eval/run-2.csv`) chưa có lúc chạy mô phỏng; khi có, chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt lượt 2 (xem mục 2).
- **Đo token trên** `gemini-3.5-flash` (gọi thẳng Gemini API, `MODEL_THINKING=low`), **tính giá** `gemini-3.5-flash` và `gemini-3.5-flash-lite`. Lượt 1 chạy cùng model qua OpenRouter (tên `google/gemini-3.5-flash`), nên khung báo "khác model" — cùng model gốc, khác đường gọi.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-2.csv` · run ID `simulate-2@20261128-120014` · **50 phiên, 0 phiên lỗi** · seed 42 · trace `traces/simulate-2.jsonl`

| Persona | Số phiên | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| xep_mot_lan | 21 | 2 | 4336 | 999 | 1.7 | 14.0 |
| so_sanh_nhieu_phuong_an | 15 | 4 | 9022 | 2258 | 3.5 | 28.3 |
| doi_lich_trong_ngay | 14 | 2 | 4394 | 947 | 1.6 | 14.9 |

| Model | Chi phí / phiên | Chi phí / task thành công | / tháng — thấp (1.000) | / tháng — cơ sở (5.000) | / tháng — cao (20.000) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|
| gemini-3.5-flash | $0.0209 | $0.0239 | $25.43 | $127.13 | $508.54 | $0.0254 |
| gemini-3.5-flash-lite | $0.0051 | $0.0059 | $6.24 | $31.19 | $124.75 | $0.0062 |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt (88%) — **không coi như đạt 100%**.

**Quy đổi VND** (1 USD ≈ 26.500đ — làm tròn lên từ giá bán Vietcombank 26.490đ ngày 31/7/2026, [Vietbao](https://vietbao.vn/ty-gia-usd-hom-nay-317-dxy-giam-081-usd-trong-nuoc-trai-chieu-601112.html); chọn mức cao để không đánh giá thấp chi phí):

| Model | / task thành công | / người / tháng (cơ sở) | / tháng — thấp | / tháng — cơ sở | / tháng — cao |
|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash | ~633đ | ~673đ | ~674.000đ | ~3,37 triệu đ | ~13,5 triệu đ |
| gemini-3.5-flash-lite | ~156đ | ~164đ | ~165.000đ | ~827.000đ | ~3,31 triệu đ |

**Vì sao có `simulate-1`:** lượt đầu (`cost/simulate-1.csv`, 28/11 10:24) chạy bằng key gói miễn phí và **36/50 phiên lỗi HTTP 429 (hết hạn mức)**; 14 phiên còn lại nghiêng về phiên ít lượt hỏi nên chi phí / phiên thấp giả ($0.0035). Giữ nguyên file, không dùng số. Chạy lại `simulate-2` bằng key trả phí Tier 1, đủ 50 phiên không lỗi.

## 3. So với impact

- **Impact / người / tháng** (`spec.md` §2): ~**117.000đ / nhóm / tháng** bình quân trên 5.000 nhóm (≈ 390.000đ cho mỗi nhóm gặp pain — gồm ~1,5 giờ tự tìm hiểu, theo trung vị 1–2 giờ của khảo sát `evidence/survey/ket-qua.md`). Phần giá trị tiền của impact là *(tự ước tính)*.
- **Chi phí / người / tháng** (cơ sở, `gemini-3.5-flash`): ~**673đ** ($0.0254) — khoảng **0,6%** impact; tổng ~3,37 triệu đ / tháng so với impact ~585 triệu đ / tháng.
- **Kết luận một dòng — đáng làm không:** **Đáng làm** — chi phí model ở quy mô cơ sở chỉ ~673đ / gia đình / tháng, nhỏ hơn impact ước tính ~170 lần; kể cả kịch bản cao (20.000 gia đình, ~13,5 triệu đ / tháng) vẫn rất nhỏ so với giá một vé cổng (950.000đ).

## 4. *(Muốn sâu hơn, không bắt buộc)*

- **Cần gạt rõ nhất:** đổi sang `gemini-3.5-flash-lite` rẻ hơn ~4 lần (~164đ / người / tháng) — **nhưng chưa chạy eval trên flash-lite**, chưa biết tỉ lệ đạt; chỉ cân nhắc sau khi có lượt eval riêng.
- Persona `so_sanh_nhieu_phuong_an` (4 lượt hỏi) tốn token gấp ~2 lần hai persona còn lại → giới hạn số lần sửa lịch / phiên, hoặc chỉ gọi lại model cho phần đổi, là chỗ cắt chi phí kế tiếp.
- Chưa tính: hosting web, lưu trace, giờ công người duyệt / cập nhật dữ liệu giờ show, giá vé (dữ liệu hiện là mô phỏng).
