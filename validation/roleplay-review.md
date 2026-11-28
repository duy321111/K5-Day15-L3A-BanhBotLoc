# Rà soát theo vai phụ huynh — case ngân sách

Ngày 28/11/2026 · Ứng dụng `a5b4df3` · Đây là rà soát dựa trên đầu ra thực tế đã lưu.

## Case 2 — giữ show hay thêm khu nước?

**Mục tiêu trong vai phụ huynh:** biết với 2.650.000đ cả nhà có xem được Nàng tiên cá và chơi khu nước không, tổng đã gồm những gì, cần đổi điều gì nếu muốn giữ thêm hoạt động.

**Nguồn tình huống:** B08, [benchmark](../eval/benchmark.csv), dựng từ vấn đề phí ghế VIP trong review Google Maps L47, đối chiếu vé và tủ đồ mô phỏng theo cột `source`. Đầu ra được lấy từ B08 của [Lượt 2](../eval/run-2.csv), run ID `run-2@20261128-115430`; không chạy thêm model và không thay đầu ra cũ.

**Dữ kiện của ca:** ngày 01/12/2026, hai người lớn, một bé 110 cm, 10:00–17:00, ngân sách 2.650.000đ; ưu tiên Nàng tiên cá 14:00, khu nước A10 nếu đủ ngân sách. Giờ, phí và thời tiết là mô phỏng.

## Kết quả đọc từ đầu ra

- Lịch giữ S01, có mặt 13:45 để xem show 14:00–14:20, về cổng 16:41.
- Vé cổng hai người lớn 1.900.000đ, một bé 710.000đ, tổng 2.610.000đ; còn 40.000đ.
- A10 được bỏ vì phải thêm một tủ 100.000đ, thành 2.710.000đ, vượt 60.000đ.
- Ghế VIP được ghi là tùy chọn, không cộng vào tổng.
- Lịch chưa có bữa trưa. Đầu ra có giải thích bữa rẻ nhất cho cả nhà là A16 480.000đ, vượt phần tiền còn lại.

Bộ kiểm độc lập đã xác nhận lịch B08 hợp lệ theo JSON; Tâm đã duyệt điểm 1 của B08 trong bảng chấm Lượt 2. Phần rà soát này không tạo thêm điểm benchmark.

## Quyết định trong vai phụ huynh

Giữ ngân sách hiện tại thì chọn lịch có S01, bỏ khu nước. Tôi cần chủ động xử lý bữa trưa vì 2.610.000đ chưa phải chi phí cả ngày có ăn uống.

Nếu muốn đổi lựa chọn, các mức tiền dưới đây giúp chuẩn bị yêu cầu mới:

| Phương án tính phí mô phỏng | Số tiền | So với ngân sách 2.650.000đ |
|---|---:|---:|
| Vé cổng như lịch đã có | 2.610.000đ | Còn 40.000đ |
| Vé cổng và một tủ khu nước | 2.710.000đ | Thiếu 60.000đ |
| Vé cổng và bữa trưa A16 cả nhà | 3.090.000đ | Thiếu 440.000đ |
| Vé cổng, một tủ và bữa trưa A16 | 3.190.000đ | Thiếu 540.000đ |

Đây là phép cộng phí từ [park_info.json](../data/park_info.json) và [attractions.json](../data/attractions.json). Các phương án thêm hoạt động hoặc bữa ăn chưa được xếp thành lịch mới; cần chạy lại để kiểm thời gian di chuyển, show và giờ đóng cửa. Không suy ra cứ tăng 60.000đ là chèn được A10 vào lịch hiện tại.

**Câu yêu cầu tiếp trong vai phụ huynh, chưa chạy:** “Ngày 01/12/2026, gia đình tôi có 2 người lớn và 1 bé cao 110 cm, đi từ 10:00 đến 17:00, ngân sách 3.200.000đ. Giữ Nàng tiên cá 14:00, thêm khu nước A10 và bữa trưa A16 nếu đủ giờ và tiền. Nếu phải bỏ hoạt động, nói rõ tôi cần chọn gì.”

## Góp ý sau rà soát

- **Điểm rõ:** có số tiền thiếu cụ thể, khoản tủ bắt buộc và ghế VIP tùy chọn; phụ huynh có căn cứ chọn giữ show, bỏ khu nước.
- **Đề xuất trình bày:** đặt ghi chú “chưa gồm ăn trưa” cạnh tổng tiền để người đọc biết ngay phạm vi chi phí. Đây là đề xuất của người rà soát, chưa có đo lường người dùng bỏ sót thông tin.


