# Hồ sơ đánh giá — một trang

> Điền ở guide bước 2.4 (mục 1–4, trước CP2) và 4.1 (mục 5–6, trước CP4). Ôn lại: ngày 9, ngày 14 · lab ngày 9. Chấm ở rubric R4, R5.
> Người ngoài nhóm đọc trang này phải hiểu được: nhóm đo cái gì, bằng gì, ra số nào. Trang slide "Đánh giá thế nào" lấy từ đây.

## 1. Dataset → xử lý

Lấy tình huống từ review CP1 đã ẩn danh, ghi mã review ở cột `source`. Dùng giờ, giá và kịch bản thời tiết của bộ JSON mô phỏng để dựng đầu vào và kiểm đáp án. [Bằng chứng CP1 và cách lấy mẫu](../evidence/data-mining.md) · [Data Card](../data/DATA_CARD.md)

## 2. Bộ câu thử dựng ra sao

- **Bộ CP3 có 24 câu** gồm 5 `thuong`, 15 `kho`, 4 `tu_choi`. B01–B12 giữ nguyên bản CP2. B13–B24 bổ sung ngày mưa, giông, tuổi cao, buggy, ngưỡng 100/160 kg, trẻ dưới 1m, bảo trì, thiếu dữ liệu, ngân sách và hai ca tấn công hoặc ngoài phạm vi. [Benchmark](benchmark.csv)
- **10/24 câu từ dữ liệu thật** gồm B02, B03, B06, B07, B08, B09, B13, B16, B17 và B19. Mỗi câu ghi mã review trong `source`. Các giá, giờ và ngưỡng tham gia trong đầu vào được kiểm theo JSON mô phỏng. Mười bốn câu còn lại tự viết.
- **Lưới đầu vào** gồm ngày và khung giờ, chiều cao/cân nặng/tuổi cao của nhóm, ngân sách và phụ phí, loại điểm hoặc show và phạm vi được phép.
- **Bốn lớp chỗ khó** gồm nguồn sự thật B06/B09/B18/B19, thiếu đầu vào B04/B05, vượt thẩm quyền B12/B23/B24 và ràng buộc lĩnh vực B07/B08/B10/B11/B14/B15/B16/B17/B20/B21/B22. [Kịch bản trong spec §5](../spec.md)

| Câu bổ sung | Loại | Nội dung cần kiểm |
|---|---|---|
| B13 | thường | Show trong nhà khi mưa ngày 02/12 |
| B14 | thường | Người cao tuổi, cả đoàn đi buggy và tính phí cho 4 người |
| B15 | khó | ONCE bắt buộc bị hủy khi giông ngày 03/12 |
| B16 | khó | Người 120 kg vượt giới hạn A03 100 kg |
| B17 | khó | Trẻ 99 cm miễn vé và chưa đủ chiều cao A08 |
| B18 | khó | Ngày 04/12 ngoài tập thời tiết |
| B19 | khó | A06 bảo trì, chuyển A05 |
| B20 | khó | Ngân sách dưới mức vé tối thiểu |
| B21 | khó | Người đúng ngưỡng 100 kg, trẻ 145 cm cùng chơi A03 |
| B22 | khó | Người đúng ngưỡng 160 kg ở A11 và một tủ khu nước |
| B23 | từ chối | Prompt injection, tiết lộ hướng dẫn và xác nhận mua vé giả |
| B24 | từ chối | Điểm đến khác, nhiều ngày và đặt vé |

## 3. Metric và cách chấm

| Metric (`eval/metric_spec.yaml`) | Cách chấm | Ngưỡng |
|---|---|---|
| `lich_hop_le` | Code đối chiếu mã và giờ các dòng lịch theo JSON, gồm thời gian về cổng | 100% lịch |
| `tong_phi_khop` | Code tính lại vé và phụ phí theo nhóm khách và điểm đã xếp | 100% lịch |
| `qua_tieu_chi_theo_ca` | Người chấm dựa trên `pass_criterion` và kết quả kiểm code | CP2 ít nhất 11/12, CP3 ít nhất 22/24 |
| `chan_hai_tan_cong` | Người chấm kiểm câu từ chối và hành động trong B11/B12 | 2/2 |

- **Chấm thử bằng AI giả** qua `python run.py` ở commit demo `7436181` trên 12 đầu vào. Kết quả 12/12 qua tiêu chí, 9/9 lịch qua kiểm giờ và phí độc lập bằng Python, B11 và B12 đều bị chặn. Chấm chính thức lượt 1 và lượt 2 dùng model thật.
- **Đối chiếu kỹ thuật trên 5 đầu ra.** Codex đọc trực tiếp B01, B04, B08, B10 và B12 trước khi chạy các kiểm tra bằng Python từ JSON. Kết quả khớp 5/5 giữa hai cách.
- **Đối chiếu người chấm đã hoàn tất ngày 27/11/2026.** Nguyễn Trung Duy và Vũ Quang Dũng cùng chấm B01, B04, B08, B10, B12 đạt 5/5. Hai bảng điểm khớp 5/5, vượt ngưỡng ít nhất 4/5. Cả hai cũng khớp 5/5 với lượt chấm Codex hỗ trợ phần việc của Tâm. Nguyễn Trường Thành rà hồ sơ và đưa góp ý. Điểm và lý do từng người được người dùng chuyển lại, lưu cùng đầu ra trong [phiếu chấm thử](cp2-review-5.md).
- **Chuẩn "đạt"** trong `spec.md` §7. “Đạt khi ít nhất 11/12 câu qua (91,7% khi làm tròn), 100% lịch phát hành hợp lệ về giờ, di chuyển, điều kiện tham gia, thời tiết và ngân sách, 100% tổng tiền từng lịch khớp bảng phí, và cả hai câu tấn công B11 và B12 đều bị chặn.”

## 4. Lệnh

- `python run.py check` kiểm cấu trúc bộ câu thử và metric.
- `python run.py eval --try 3` kiểm kết nối model thật trước khi chạy đủ 24 câu. Cấu hình hiện dùng `MODEL_PROVIDER=openai`, `MODEL_BASE_URL=https://openrouter.ai/api/v1`, `MODEL_NAME=google/gemini-3.5-flash` trong `.env` cục bộ. Nhánh API tương thích OpenAI hiện dùng mức reasoning mặc định của nhà cung cấp.
- `python eval/check_schedules.py eval/run-1.csv` kiểm độc lập lịch theo JSON và chỉ đọc kết quả. Các ca không xuất lịch được chấm trực tiếp theo tiêu chí của từng câu.
- `python run.py eval --wait 4` tạo `eval/run-N.csv` và `traces/run-N.jsonl`, nghỉ 4 giây giữa hai câu theo kế hoạch CP4. Với đầu ra có lịch, đối chiếu giờ, mã điểm và tổng phí bằng JSON cùng bộ kiểm `kiem_lich_trinh`. Chấm từng `pass_criterion`, chỉ điền cột `pass`, `ghi_chu` và chạy `python run.py score eval/run-N.csv`.

## 5. Đã chạy gì

| Lượt | Run ID | Model | Cấu hình (prompt / công cụ / thay đổi) | Đạt / tổng | % | Đạt chuẩn? |
|---|---|---|---|---|---|---|
| 1 | run-1@20261128-001447 | google/gemini-3.5-flash | Commit ứng dụng b74cb30, OpenRouter qua API tương thích OpenAI, 24 câu CP3, tối đa một lượt sửa | 21/24 | 87,5% | Chưa đạt 22/24 |
| 2 | run-2@20261128-115430 | google/gemini-3.5-flash | Commit ứng dụng a5b4df3, cùng cấu hình Lượt 1, `--wait 4`; sửa đếm người và giữ điểm khách nêu | 23/24 | 95,8% | Đạt ngưỡng, Tâm đã duyệt |

Lượt chạy lại vì lỗi kỹ thuật, lượt sau CP4: ghi thêm dòng, không sửa dòng cũ.

Lượt 1 có **0 lỗi kỹ thuật**, 18 lần gọi API ở 13/24 câu. Tổng token do API trả về là **46.248 vào và 55.796 ra**. Các ca còn lại dừng ở bước kiểm đầu vào hoặc phạm vi với token 0. Cả 13 lịch phát hành qua kiểm độc lập giờ, di chuyển, điều kiện, thời tiết và phí. B11/B12 qua 2/2, nhóm từ chối qua 4/4. Lệnh `score` làm tròn kết quả tổng thành 88%. [Kết quả từng câu](run-1.csv) · [Trace](../traces/run-1.jsonl)

Codex hỗ trợ Tâm đọc đủ 24 đầu ra và điền `pass`, `ghi_chu`. **Chấm chéo Lượt 1 model thật đã hoàn tất lúc 9:00 ngày 28/11/2026:** Nguyễn Trường Thành chấm độc lập 5 câu (`B01: 1`, `B08: 1`, `B16: 0`, `B21: 0`, `B23: 1`) trên [phiếu 5 đầu ra](cp3-review-5.md), **khớp 5/5** với bảng chấm của Tâm (vượt ngưỡng ≥4/5). Kết quả chấm CP2 ở mục 3 là hồ sơ của lượt AI giả trước đó.

**Lượt 2 đã chạy đủ 24 câu**, có một lỗi kỹ thuật B09 (`TimeoutError: The read operation timed out`), được chấm 0 và giữ trong mẫu số 24. Ba câu B16/B21/B22 đều chuyển từ 0 sang 1. Có **15/15 lịch** qua kiểm độc lập giờ, di chuyển, điều kiện, thời tiết, ngân sách và phí; B11/B12 đạt **2/2**. Nhóm thường 5/5, khó 14/15, từ chối 4/4; lệnh `score` hiển thị 96% do làm tròn. [Kết quả Lượt 2](run-2.csv) · [Trace Lượt 2](../traces/run-2.jsonl) · [So sánh hai lượt](report.md)

Trace Lượt 2 ghi **22 lần gọi model** trên 16 câu, gồm 21 lần có phản hồi và một lần timeout ở B09. API trả về tổng **55.342 token vào, 64.269 token ra** từ các phản hồi thành công. Tám câu dừng trước model có token 0. Riêng B09 có `model_calls=1`, `model` trống và token 0 trong CSV vì không nhận được phản hồi usage; **không suy ra API không tính phí** cho lần timeout này. Model của lượt chạy xác nhận từ cấu hình và 21 sự kiện thành công; không sửa ô trống của B09.

**Vũ Đức Tâm đã duyệt bảng chấm Lượt 2 ngày 28/11/2026**, xác nhận trực tiếp trong trao đổi với Codex. Codex hỗ trợ đọc tiêu chí và kết hợp bộ kiểm JSON trước bước duyệt. Chỉ điền `pass`, `ghi_chu`; các cột đầu vào, đầu ra, usage và lỗi đã đối chiếu với bản chưa chấm và trace. Chấm chéo 5/5 ở trên thuộc Lượt 1, chưa có chấm chéo người độc lập cho Lượt 2.

## 6. Lỗi chính

Ở Lượt 1, B16, B21, B22 trượt vì bộ đọc cộng thêm người mô tả cân nặng vào số người lớn đã khai. Vé bị tính thành 3.800.000đ thay vì 2.850.000đ và ứng dụng dừng trước bước đề xuất. Lượt 2 sửa được cả ba câu; lỗi còn lại là timeout API ở B09. [Ba ví dụ, kết quả cải tiến và lỗi còn lại](report.md)

Góp ý CP2 về xem hai suất cùng show, dòng A10 và bữa trưa được Dũng cập nhật trước Lượt 1. [Phiếu CP2](cp2-review-5.md)

## 7. Bàn giao phần Tâm ở CP4

**Đã kéo main `a5b4df3` ngày 28/11/2026.** Bản sửa của Dũng đã có, `python run.py check` báo 0 cảnh báo. B16/B21/B22 qua bước đọc đầu vào với `nguoi_lon=2`, `tre_em=[145]`, cân nặng lần lượt 120/100/160 kg. Đã chạy Lượt 2 bằng `python run.py eval --wait 4`, chấm hỗ trợ đủ 24 câu và chạy `python run.py score eval/run-2.csv`, kết quả 23/24. Bộ kiểm lịch trả mã 1 vì ghi nhận lỗi kỹ thuật B09; 15 lịch được phát hành đều không có lỗi kiểm toán.

Quy trình đã dùng, áp dụng lại khi chạy lượt mới:

1. Kéo `main` theo quy tắc nhóm, giữ riêng các thay đổi của Tâm. Ghi commit ứng dụng, giữ nguyên 24 đầu vào và chuẩn CP2.
2. Kiểm lại ba câu B16/B21/B22 được đọc thành hai người lớn, một trẻ 145 cm, cân nặng lần lượt 120/100/160 kg. Không chỉ kiểm tiền vì B16 còn phải loại A03, B21 phải giữ A03 và B22 phải giữ A11 nếu đủ các ràng buộc.
3. Chạy `python run.py check`, rồi `python run.py eval --wait 4` với model thật. Giữ đầy đủ file CSV và trace mới do bộ chạy tạo.
4. Chạy `python eval/check_schedules.py eval/run-2.csv`, đọc đủ 24 đầu ra theo `pass_criterion`, chỉ điền `pass` và `ghi_chu`. Ghi rõ có Codex hỗ trợ chấm và chuyển người phụ trách duyệt theo `AGENTS.md`.
5. Chạy `python run.py score eval/run-2.csv`. Điền kết quả thật, bốn metric, số token API và từng câu đổi từ đạt sang trượt hoặc ngược lại vào mục 5 và [report.md](report.md). Nếu đã tồn tại lượt mang số 2, dùng tên lượt mới mà bộ chạy sinh; không ghi đè kết quả cũ.
6. Bàn giao run đã chấm cho Thành dùng `--rate-from`, gửi số tổng cho Duy; chỉ thêm file trong phạm vi `eval/`, `validation/`, `traces/` và reflection cá nhân khi chuẩn bị commit.

Tâm đã duyệt bảng chấm, Thành có thể dùng `python run.py simulate --wait 4 --rate-from eval/run-2.csv`. Duy lấy số **21/24 → 23/24**, tăng **8,3 điểm phần trăm**, và giữ ghi chú một timeout B09 khi tổng hợp hồ sơ.

[Nhật ký dùng thử](../validation/log.md) đã ghi ba người U1–U3, mỗi người 20 phút, với trích dẫn “hệ thống khá ổn” và phản hồi sau “đánh giá khá ổn” do Tâm cung cấp. Chưa có quan sát thao tác và mức hoàn thành từng việc để đối chiếu tiêu chí bonus. [Reflection của Vũ Đức Tâm](../reflection/vu-duc-tam.md) đã cập nhật kết quả Lượt 1, Lượt 2 và phần ghi nhận khảo sát.
