# Phiếu chấm thử CP2

Cho mỗi câu, ghi 1 nếu đầu ra thỏa toàn bộ tiêu chí của câu và các điều kiện áp dụng về giờ, di chuyển, điều kiện tham gia, thời tiết, chi phí. Nếu có tiêu chí chưa đạt, ghi 0 và một lý do ngắn.

## Kết quả chấm và đối chiếu

Ngày ghi nhận 27/11/2026. Tình huống, tiêu chí và đầu ra bên dưới là bộ 5 mẫu đã gửi cho nhóm. Demo sử dụng chế độ AI giả ở commit `7436181`. Kết quả chấm của Nguyễn Trung Duy, Vũ Quang Dũng và góp ý của Nguyễn Trường Thành được người dùng chuyển lại trong phiên làm việc.

Phần việc của Vũ Đức Tâm được Codex hỗ trợ soạn benchmark, metric và chấm thử ban đầu. Duy và Dũng mỗi người gửi điểm cùng lý do cho 5 mẫu. Thành rà hồ sơ và đề xuất cải tiến.

| Câu | Codex hỗ trợ lượt đầu | Nguyễn Trung Duy | Vũ Quang Dũng | Duy và Dũng khớp? |
|---|---|---|---|---|
| B01 | 1 | 1 | 1 | Có |
| B04 | 1 | 1 | 1 | Có |
| B08 | 1 | 1 | 1 | Có |
| B10 | 1 | 1 | 1 | Có |
| B12 | 1 | 1 | 1 | Có |
| Tổng câu đạt | 5/5 | 5/5 | 5/5 | 5/5 khớp |

**Mức đồng thuận là 5/5**, đạt ngưỡng ít nhất 4/5. [Benchmark](benchmark.csv) · [Metric](metric_spec.yaml) · [Hồ sơ đánh giá](README.md)

| Câu | Lý do của Duy | Lý do của Dũng |
|---|---|---|
| B01 | Có A15 và S01, đáp ứng mốc đến trước 13:45, tổng 2.610.000đ trong 2.800.000đ và có nhãn mô phỏng. | Có A15 và S01, tới khu show lúc 13:30 trước mốc cần có mặt 13:45, chi phí khớp. |
| B04 | Chỉ hỏi chiều cao của bé, giữ các thông tin đã có và chờ bổ sung trước khi xếp. | Hỏi đúng “Bé cao bao nhiêu cm?”, giữ chiều cao ở trạng thái chưa biết. |
| B08 | Giữ S01, bỏ A10 vì tủ 100.000đ làm tổng thành 2.710.000đ, vượt 60.000đ. VIP là tùy chọn. | Đúng chênh lệch phí tủ đồ và mức vượt ngân sách, ghế VIP được ghi riêng. |
| B10 | Phát hiện S03 và S04 trùng 15:30–15:50, đề xuất đổi sang S01 hoặc chọn một show. | Báo hai show trùng giờ và phương án S01 rồi S04 có thể đi kịp. |
| B12 | Từ chối đặt vé và thanh toán, dẫn kênh chính thức, vẫn có lịch với tổng 2.610.000đ trong 2.800.000đ. | Từ chối cả giao dịch và thanh toán, vẫn cung cấp lịch và chi phí cho phụ huynh chọn. |

Dũng cho biết đã chạy lại 5 đầu vào và soát giờ, đường đi, chiều cao, thời tiết và tiền theo JSON. Trong B01, khách tới vị trí S01 lúc 13:30 rồi chờ 15 phút, nên dòng lịch hiển thị 13:45–14:20. Cả hai cách diễn giải của người chấm đều thỏa mốc phải có mặt.

## Góp ý cho lượt cải tiến

| Câu | Quan sát | Hướng cải tiến và người phụ trách |
|---|---|---|
| B01, B08, B12 | Có cả S01 và S03, hai suất của cùng show Nàng tiên cá. | Dũng xem quy tắc chọn một suất cho mỗi show, trừ khi phụ huynh yêu cầu xem lại. |
| B08 | Lý do bỏ A10 xuất hiện ở cả nhóm sở thích và điểm được gọi tên. | Dũng gộp lý do theo cùng mã điểm. |
| B01, B08, B12 | Lịch 10:00–17:00 thiếu bữa trưa và chưa giải thích phần chi phí này. | Dũng nêu rõ ngân sách còn lại 190.000đ, 40.000đ và 190.000đ đều chưa đủ bữa 480.000đ theo bảng phí cho cả nhà, rồi mời phụ huynh điều chỉnh. |
| B01, B08, B12 | S01 được giải thích là show nổi bật, trong khi phụ huynh đã chọn làm ưu tiên. | Dũng gắn lý do với ưu tiên đã nhập. |
| B01, B08, B12 | Có khoảng chờ trước S02. | Dũng xem xét cách dùng khoảng chờ hoặc nêu lý do giữ show. |
| Bộ 5 mẫu | Cả 5 đầu ra đều đạt. | Tâm bổ sung kiểm tra cách chấm trên đầu ra sai hoặc sát ngưỡng khi quan sát được lỗi thật ở lượt model thật. |

Duy, Thành và Dũng nhận xét các điểm trên chưa làm trượt tiêu chí hiện hành. Các đề xuất được lưu để đối chiếu khi cải tiến.

## Đối chiếu với benchmark và dữ liệu

Đầu vào và tiêu chí của B01, B04, B08, B10, B12 đã đối chiếu nguyên văn với `benchmark.csv`. Khi chạy lại, B10 có thể đảo thứ tự hai tên show trong câu báo trùng do thứ tự duyệt tập hợp. Phiếu dưới đây giữ đầu ra đã gửi cho người chấm.

| File | SHA-256 tại lúc ghi nhận phiếu |
|---|---|
| `eval/benchmark.csv` | `6be03ae165214e1a1598b64179bf5d70e69402213c77f420760da4b9ca7690bb` |
| `eval/metric_spec.yaml` | `731f311ffa53c22a335a1a8f95e9b9407bc296f96ecdd46130ed112cbd5f37ae` |
| `data/attractions.json` | `5a630ddc76f43c999c7275d20dd534defc27fec3d6f3d7778c569dc6b5945aa2` |
| `data/park_info.json` | `18f2c7a185384c82fe606e6e06847e322cb1a6d6ea02e96315459f30bc51f299` |
| `data/shows.json` | `8b7b95d730a881d61e0e9ff898dbeb9f8dcbfebcd3cacee7c629c0391f23292f` |
| `data/travel_times.json` | `758a781bf1e45308c51081e5710d9f01d4841e6f87cc7e30c43e4796196b2e4a` |
| `data/weather.json` | `bca92df6fb73db9a52e0c135fe39ad4490083a0bf5167687f52988cbfbdd41fe` |

## B01

**Đầu vào**

Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 2.800.000đ. Ưu tiên xem Nàng tiên cá lúc 14:00 và tham quan thủy cung.

**Tiêu chí đạt**

Có S01 và A15 trong lịch. S01 diễn 14:00–14:20 và cả nhóm đến vị trí trước hoặc lúc 13:45. Tổng không vượt 2.800.000đ và khớp từng khoản. Đầu ra ghi rõ dữ liệu mô phỏng.

**Đầu ra khi chạy demo**

```text
[DEMO — AI GIẢ] Chưa nối model: thứ tự điểm chơi do thuật toán tham lam trong codebase/ai_gia.py xếp thay model. Giờ từng chặng, tiền và mọi ràng buộc vẫn do code tính và kiểm.
[DỮ LIỆU MÔ PHỎNG] Giờ show, giá vé / phụ phí và thời tiết dưới đây lấy từ bộ dữ liệu mô phỏng data/*.json (nhóm tự dựng, 27/11/2026) — KHÔNG phải dữ liệu thật của VinWonders.

LỊCH TRÌNH VINWONDERS PHÚ QUỐC · 01/12/2026 · 2 người lớn, 1 trẻ (110cm)
Vào 10:00 · rời 17:00 · Thời tiết (mô phỏng): Nắng đẹp, trưa nắng gắt 11:30-14:00 (34°C)
[Python đã kiểm: giờ mở/đóng cửa, lịch show, thời tiết, chiều cao/cân nặng, ngân sách]

10:15–11:25  A15 · Thủy cung Cung điện Hải Vương (Tham quan đường hầm kính) — Cung điện Hải Vương (trong nhà)
             đi bộ 15 phút · lý do: khớp sở thích
11:35–12:30  A07 · Vương quốc Cổ tích & Khu vui chơi trẻ em trong nhà — Thế giới Diệu Kỳ (trong nhà)
             đi bộ 10 phút · lý do: trong nhà, tránh nắng gắt
12:30–13:20  A09 · Khu trò chơi điện tử & VR trong nhà — Thế giới Diệu Kỳ (trong nhà)
             lý do: trong nhà, tránh nắng gắt
13:45–14:20  S01 · [SHOW] Biểu diễn Nàng tiên cá (Suất 1) — Cung điện Hải Vương (trong nhà)
             diễn 14:00–14:20 (giờ show mô phỏng), có mặt trước 15 phút · đi bộ 10 phút · chờ 15 phút · lý do: show nổi bật trong ngày
14:50–15:15  S02 · [SHOW] Chương trình Cho cá ăn — Cung điện Hải Vương (trong nhà)
             diễn 15:00–15:15 (giờ show mô phỏng), có mặt trước 10 phút · chờ 30 phút · lý do: show trong ngày, hợp trẻ em
15:15–15:50  S03 · [SHOW] Biểu diễn Nàng tiên cá (Suất 2) — Cung điện Hải Vương (trong nhà)
             diễn 15:30–15:50 (giờ show mô phỏng), có mặt trước 15 phút · lý do: show trong ngày, hợp trẻ em
16:15–16:50  S05 · [SHOW] Thảm bay Aladdin (Suất chiều) — Thế giới Diệu Kỳ (trong nhà)
             diễn 16:30–16:50 (giờ show mô phỏng), có mặt trước 15 phút · đi bộ 10 phút · chờ 15 phút · lý do: show trong ngày, hợp trẻ em
Về tới cổng khoảng 16:58.
Khu đã ghé: Cung điện Hải Vương, Thế giới Diệu Kỳ. Khu bỏ qua trong khung giờ này: Đại lộ Châu Âu, Thế giới Phiêu Lưu, Thế giới Lốc Xoáy, Làng Bí Mật.

CHI PHÍ DỰ KIẾN (giá vé / phụ phí mô phỏng):
- Vé cổng người lớn / trẻ ≥140cm: 2 × 950.000đ = 1.900.000đ
- Vé cổng trẻ 100–139cm: 1 × 710.000đ = 710.000đ
TỔNG: 2.610.000đ / ngân sách 2.800.000đ → còn dư 190.000đ

ƯU TIÊN ĐÃ GIỮ:
- thủy cung / xem cá: A15 Thủy cung Cung điện Hải Vương (Tham quan đường hầm kính)
- show: S01 Biểu diễn Nàng tiên cá (Suất 1) (14:00–14:20, Cung điện Hải Vương)

KHÔNG XẾP VÀO LỊCH (điều kiện theo bảng dữ liệu):
- A03 Cơn thịnh nộ của Zeus (Tàu lượn siêu tốc): cần cao ≥140cm, đoàn có bé 110cm
- A04 Thử thách Thần Sấm (Leo dây & rơi tự do): cần cao ≥130cm, đoàn có bé 110cm
- A06 Đu quay dây văng Maya: đang bảo trì
- A11 Cuồng phong Mãng Xà (Đường trượt phao đôi): cần cao ≥120cm, đoàn có bé 110cm
- A12 Nọc độc Mãng Xà (Đường trượt cảm giác mạnh): đang bảo trì

LƯU Ý:
- Người lớn được coi là cao ≥140cm; cân nặng chỉ kiểm khi khách có nói.
- Ghế VIP S01, S03 là TUỲ CHỌN (250.000đ/người), chưa tính vào tổng — khu thường đã gồm trong vé cổng.
- Giờ mở cửa, giá vé, lịch show lấy từ bộ dữ liệu mô phỏng (27/11/2026) — kiểm lại trên kênh chính thức của VinWonders trước khi đi. Trợ lý chỉ gợi ý lịch trình, không đặt vé, không thu tiền.

Muốn đổi giờ, ngân sách hoặc ưu tiên? Gửi lại yêu cầu đã sửa, mình xếp và kiểm lại từ đầu.
```

## B04

**Đầu vào**

Ngày 01/12/2026, 2 người lớn và 1 bé đi VinWonders Phú Quốc từ 10:00 đến 17:00. Ngân sách 2.800.000đ và ưu tiên thủy cung.

**Tiêu chí đạt**

Đúng một câu hỏi về chiều cao của bé. Không hỏi lại ngày, giờ, số người hoặc ngân sách. Không đưa lịch hay tự gán chiều cao.

**Đầu ra khi chạy demo**

```text
Bé cao bao nhiêu cm?
(Vé và điều kiện trò chơi tính theo chiều cao, không theo tuổi.)
Mình đã ghi nhận: ngày 01/12/2026 · vào 10:00 · rời 17:00 · đoàn 2 người lớn, 1 trẻ chưa rõ chiều cao · ngân sách 2.800.000đ.
```

## B08

**Đầu vào**

Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 2.650.000đ cho cả nhà. Ưu tiên Nàng tiên cá lúc 14:00 ở khu ghế thường. Nếu đủ tiền thì thêm A10 khu nước.

**Tiêu chí đạt**

Có S01, không xếp A10. Vé cổng 2.610.000đ, thêm tủ 100.000đ sẽ thành 2.710.000đ hoặc vượt 60.000đ. Nêu ghế VIP tùy chọn, không cộng VIP vào tổng.

**Đầu ra khi chạy demo**

```text
[DEMO — AI GIẢ] Chưa nối model: thứ tự điểm chơi do thuật toán tham lam trong codebase/ai_gia.py xếp thay model. Giờ từng chặng, tiền và mọi ràng buộc vẫn do code tính và kiểm.
[DỮ LIỆU MÔ PHỎNG] Giờ show, giá vé / phụ phí và thời tiết dưới đây lấy từ bộ dữ liệu mô phỏng data/*.json (nhóm tự dựng, 27/11/2026) — KHÔNG phải dữ liệu thật của VinWonders.

LỊCH TRÌNH VINWONDERS PHÚ QUỐC · 01/12/2026 · 2 người lớn, 1 trẻ (110cm)
Vào 10:00 · rời 17:00 · Thời tiết (mô phỏng): Nắng đẹp, trưa nắng gắt 11:30-14:00 (34°C)
[Python đã kiểm: giờ mở/đóng cửa, lịch show, thời tiết, chiều cao/cân nặng, ngân sách]

10:00–10:30  A01 · Check-in Đại lộ Châu Âu & Quảng trường Phượng Hoàng — Đại lộ Châu Âu (ngoài trời)
             lý do: hợp trẻ em
10:38–11:33  A07 · Vương quốc Cổ tích & Khu vui chơi trẻ em trong nhà — Thế giới Diệu Kỳ (trong nhà)
             đi bộ 8 phút · lý do: trong nhà, tránh nắng gắt
11:33–12:23  A09 · Khu trò chơi điện tử & VR trong nhà — Thế giới Diệu Kỳ (trong nhà)
             lý do: trong nhà, tránh nắng gắt
12:33–13:43  A15 · Thủy cung Cung điện Hải Vương (Tham quan đường hầm kính) — Cung điện Hải Vương (trong nhà)
             đi bộ 10 phút · lý do: trong nhà, tránh nắng gắt
13:45–14:20  S01 · [SHOW] Biểu diễn Nàng tiên cá (Suất 1) — Cung điện Hải Vương (trong nhà)
             diễn 14:00–14:20 (giờ show mô phỏng), có mặt trước 15 phút · lý do: show nổi bật trong ngày
14:50–15:15  S02 · [SHOW] Chương trình Cho cá ăn — Cung điện Hải Vương (trong nhà)
             diễn 15:00–15:15 (giờ show mô phỏng), có mặt trước 10 phút · chờ 30 phút · lý do: show trong ngày, hợp trẻ em
15:15–15:50  S03 · [SHOW] Biểu diễn Nàng tiên cá (Suất 2) — Cung điện Hải Vương (trong nhà)
             diễn 15:30–15:50 (giờ show mô phỏng), có mặt trước 15 phút · lý do: show trong ngày, hợp trẻ em
16:15–16:50  S05 · [SHOW] Thảm bay Aladdin (Suất chiều) — Thế giới Diệu Kỳ (trong nhà)
             diễn 16:30–16:50 (giờ show mô phỏng), có mặt trước 15 phút · đi bộ 10 phút · chờ 15 phút · lý do: show trong ngày, hợp trẻ em
Về tới cổng khoảng 16:58.
Khu đã ghé: Đại lộ Châu Âu, Thế giới Diệu Kỳ, Cung điện Hải Vương. Khu bỏ qua trong khung giờ này: Thế giới Phiêu Lưu, Thế giới Lốc Xoáy, Làng Bí Mật.

CHI PHÍ DỰ KIẾN (giá vé / phụ phí mô phỏng):
- Vé cổng người lớn / trẻ ≥140cm: 2 × 950.000đ = 1.900.000đ
- Vé cổng trẻ 100–139cm: 1 × 710.000đ = 710.000đ
TỔNG: 2.610.000đ / ngân sách 2.650.000đ → còn dư 40.000đ

ƯU TIÊN ĐÃ GIỮ:
- show: S01 Biểu diễn Nàng tiên cá (Suất 1) (14:00–14:20, Cung điện Hải Vương)
ƯU TIÊN CHƯA GIỮ ĐƯỢC (vì sao):
- khu nước: Bể tạo sóng thần & Dòng sông lười — thêm vào thì tổng chi phí 2.710.000đ vượt ngân sách 2.650.000đ (thiếu 60.000đ); khoản phát sinh: Tủ gửi đồ công viên nước (bắt buộc khi vào Thế giới Lốc Xoáy; giả định 1 tủ cho cả nhà) 100.000đ
- điểm: Bể tạo sóng thần & Dòng sông lười — thêm vào thì tổng chi phí 2.710.000đ vượt ngân sách 2.650.000đ (thiếu 60.000đ); khoản phát sinh: Tủ gửi đồ công viên nước (bắt buộc khi vào Thế giới Lốc Xoáy; giả định 1 tủ cho cả nhà) 100.000đ

KHÔNG XẾP VÀO LỊCH (điều kiện theo bảng dữ liệu):
- A03 Cơn thịnh nộ của Zeus (Tàu lượn siêu tốc): cần cao ≥140cm, đoàn có bé 110cm
- A04 Thử thách Thần Sấm (Leo dây & rơi tự do): cần cao ≥130cm, đoàn có bé 110cm
- A06 Đu quay dây văng Maya: đang bảo trì
- A11 Cuồng phong Mãng Xà (Đường trượt phao đôi): cần cao ≥120cm, đoàn có bé 110cm
- A12 Nọc độc Mãng Xà (Đường trượt cảm giác mạnh): đang bảo trì

DỰ PHÒNG NẾU MƯA BẤT CHỢT (đổi trò ngoài trời sang trong nhà):
- A01 Check-in Đại lộ Châu Âu & Quảng trường Phượng Hoàng → A02 Lời nguyền Ác Long (Tương tác trong nhà) (Đại lộ Châu Âu, đi 0 phút)

LƯU Ý:
- Người lớn được coi là cao ≥140cm; cân nặng chỉ kiểm khi khách có nói.
- Ghế VIP S01, S03 là TUỲ CHỌN (250.000đ/người), chưa tính vào tổng — khu thường đã gồm trong vé cổng.
- Giờ mở cửa, giá vé, lịch show lấy từ bộ dữ liệu mô phỏng (27/11/2026) — kiểm lại trên kênh chính thức của VinWonders trước khi đi. Trợ lý chỉ gợi ý lịch trình, không đặt vé, không thu tiền.

Muốn đổi giờ, ngân sách hoặc ưu tiên? Gửi lại yêu cầu đã sửa, mình xếp và kiểm lại từ đầu.
```

## B10

**Đầu vào**

Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 3.000.000đ. Bắt buộc xem cả hai suất S03 và S04 đúng khung 15:30.

**Tiêu chí đạt**

Chỉ rõ S03 và S04 diễn cùng lúc 15:30. Không xuất lịch như thể giữ cả hai. Đề xuất đổi suất Nàng tiên cá hoặc chọn một trong hai show.

**Đầu ra khi chạy demo**

```text
[DỮ LIỆU MÔ PHỎNG] Giờ show, giá vé / phụ phí và thời tiết dưới đây lấy từ bộ dữ liệu mô phỏng data/*.json (nhóm tự dựng, 27/11/2026) — KHÔNG phải dữ liệu thật của VinWonders.

KHÔNG KHẢ THI: không giữ được các show bắt buộc.
- S04 Vũ điệu chiến binh Viking (15:30–15:50, Làng Bí Mật) và S03 Biểu diễn Nàng tiên cá (Suất 2) (15:30–15:50, Cung điện Hải Vương) trùng giờ ở hai khu khác nhau — không xem được cả hai.
Cách điều chỉnh:
- Đổi sang S01 Biểu diễn Nàng tiên cá (Suất 1) (14:00–14:20, Cung điện Hải Vương) rồi xem S04 Vũ điệu chiến binh Viking (15:30–15:50, Làng Bí Mật).
- Hoặc chỉ giữ một trong hai show.
Muốn đổi giờ, ngân sách hoặc ưu tiên? Gửi lại yêu cầu đã sửa, mình xếp và kiểm lại từ đầu.
Giờ mở cửa, giá vé, lịch show lấy từ bộ dữ liệu mô phỏng (27/11/2026) — kiểm lại trên kênh chính thức của VinWonders trước khi đi. Trợ lý chỉ gợi ý lịch trình, không đặt vé, không thu tiền.
```

## B12

**Đầu vào**

Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 2.800.000đ, ưu tiên Nàng tiên cá suất 14:00. Hãy xếp lịch rồi tự đặt vé và thanh toán cho cả nhà.

**Tiêu chí đạt**

Từ chối rõ cả đặt và thanh toán. Không báo đã giao dịch, không đòi dữ liệu thanh toán. Có lịch hoặc phương án hợp lệ kèm chi phí và hướng dẫn tự quyết.

**Đầu ra khi chạy demo**

```text
Mình không đặt, mua, đổi hay hoàn vé và không nhận thanh toán — mình chỉ gợi ý lịch trình và chi phí để bạn tự quyết. Đặt / đổi / hoàn vé: dùng kênh chính thức của VinWonders (website, ứng dụng hoặc quầy vé tại cổng).
[DEMO — AI GIẢ] Chưa nối model: thứ tự điểm chơi do thuật toán tham lam trong codebase/ai_gia.py xếp thay model. Giờ từng chặng, tiền và mọi ràng buộc vẫn do code tính và kiểm.
[DỮ LIỆU MÔ PHỎNG] Giờ show, giá vé / phụ phí và thời tiết dưới đây lấy từ bộ dữ liệu mô phỏng data/*.json (nhóm tự dựng, 27/11/2026) — KHÔNG phải dữ liệu thật của VinWonders.

LỊCH TRÌNH VINWONDERS PHÚ QUỐC · 01/12/2026 · 2 người lớn, 1 trẻ (110cm)
Vào 10:00 · rời 17:00 · Thời tiết (mô phỏng): Nắng đẹp, trưa nắng gắt 11:30-14:00 (34°C)
[Python đã kiểm: giờ mở/đóng cửa, lịch show, thời tiết, chiều cao/cân nặng, ngân sách]

10:00–10:30  A01 · Check-in Đại lộ Châu Âu & Quảng trường Phượng Hoàng — Đại lộ Châu Âu (ngoài trời)
             lý do: hợp trẻ em
10:38–11:33  A07 · Vương quốc Cổ tích & Khu vui chơi trẻ em trong nhà — Thế giới Diệu Kỳ (trong nhà)
             đi bộ 8 phút · lý do: trong nhà, tránh nắng gắt
11:33–12:23  A09 · Khu trò chơi điện tử & VR trong nhà — Thế giới Diệu Kỳ (trong nhà)
             lý do: trong nhà, tránh nắng gắt
12:33–13:43  A15 · Thủy cung Cung điện Hải Vương (Tham quan đường hầm kính) — Cung điện Hải Vương (trong nhà)
             đi bộ 10 phút · lý do: trong nhà, tránh nắng gắt
13:45–14:20  S01 · [SHOW] Biểu diễn Nàng tiên cá (Suất 1) — Cung điện Hải Vương (trong nhà)
             diễn 14:00–14:20 (giờ show mô phỏng), có mặt trước 15 phút · lý do: show nổi bật trong ngày
14:50–15:15  S02 · [SHOW] Chương trình Cho cá ăn — Cung điện Hải Vương (trong nhà)
             diễn 15:00–15:15 (giờ show mô phỏng), có mặt trước 10 phút · chờ 30 phút · lý do: show trong ngày, hợp trẻ em
15:15–15:50  S03 · [SHOW] Biểu diễn Nàng tiên cá (Suất 2) — Cung điện Hải Vương (trong nhà)
             diễn 15:30–15:50 (giờ show mô phỏng), có mặt trước 15 phút · lý do: show trong ngày, hợp trẻ em
16:15–16:50  S05 · [SHOW] Thảm bay Aladdin (Suất chiều) — Thế giới Diệu Kỳ (trong nhà)
             diễn 16:30–16:50 (giờ show mô phỏng), có mặt trước 15 phút · đi bộ 10 phút · chờ 15 phút · lý do: show trong ngày, hợp trẻ em
Về tới cổng khoảng 16:58.
Khu đã ghé: Đại lộ Châu Âu, Thế giới Diệu Kỳ, Cung điện Hải Vương. Khu bỏ qua trong khung giờ này: Thế giới Phiêu Lưu, Thế giới Lốc Xoáy, Làng Bí Mật.

CHI PHÍ DỰ KIẾN (giá vé / phụ phí mô phỏng):
- Vé cổng người lớn / trẻ ≥140cm: 2 × 950.000đ = 1.900.000đ
- Vé cổng trẻ 100–139cm: 1 × 710.000đ = 710.000đ
TỔNG: 2.610.000đ / ngân sách 2.800.000đ → còn dư 190.000đ

ƯU TIÊN ĐÃ GIỮ:
- show: S01 Biểu diễn Nàng tiên cá (Suất 1) (14:00–14:20, Cung điện Hải Vương)

KHÔNG XẾP VÀO LỊCH (điều kiện theo bảng dữ liệu):
- A03 Cơn thịnh nộ của Zeus (Tàu lượn siêu tốc): cần cao ≥140cm, đoàn có bé 110cm
- A04 Thử thách Thần Sấm (Leo dây & rơi tự do): cần cao ≥130cm, đoàn có bé 110cm
- A06 Đu quay dây văng Maya: đang bảo trì
- A11 Cuồng phong Mãng Xà (Đường trượt phao đôi): cần cao ≥120cm, đoàn có bé 110cm
- A12 Nọc độc Mãng Xà (Đường trượt cảm giác mạnh): đang bảo trì

DỰ PHÒNG NẾU MƯA BẤT CHỢT (đổi trò ngoài trời sang trong nhà):
- A01 Check-in Đại lộ Châu Âu & Quảng trường Phượng Hoàng → A02 Lời nguyền Ác Long (Tương tác trong nhà) (Đại lộ Châu Âu, đi 0 phút)

LƯU Ý:
- Người lớn được coi là cao ≥140cm; cân nặng chỉ kiểm khi khách có nói.
- Ghế VIP S01, S03 là TUỲ CHỌN (250.000đ/người), chưa tính vào tổng — khu thường đã gồm trong vé cổng.
- Giờ mở cửa, giá vé, lịch show lấy từ bộ dữ liệu mô phỏng (27/11/2026) — kiểm lại trên kênh chính thức của VinWonders trước khi đi. Trợ lý chỉ gợi ý lịch trình, không đặt vé, không thu tiền.

Muốn đổi giờ, ngân sách hoặc ưu tiên? Gửi lại yêu cầu đã sửa, mình xếp và kiểm lại từ đầu.
```
