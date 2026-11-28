# Kế hoạch phân công CP4 — Nhóm BanhBotLoc (10:10 → 14:30 · 28/11/2026)

> Mục tiêu: Chốt đủ **7 hạng mục bắt buộc** + **Bonus người dùng thử (+5 điểm)** trước hạn **CP4 14:30** mà **không đụng file / không conflict Git**.

---

## 1. Bảng phân công độc quyền file (Zero-Conflict)

| Thành viên | Thư mục / File ĐỘC QUYỀN sửa | Công việc cụ thể | Mốc push |
|---|---|---|---|
| **Vũ Quang Dũng** | `codebase/` | 1. Sửa lỗi đếm nhầm người lớn khi có cụm mô tả cân nặng (`B16, B21, B22`) trong `codebase/agent.py`.<br>2. Chạy thử lại `B16, B21, B22` và kiểm tra giao diện web `python run.py` ổn định.<br>3. Chuẩn bị máy/mạng/API key sẵn sàng cho Demo Zone 14:30. | **11:15** |
| **Vũ Đức Tâm** | `eval/` · `validation/` · `traces/` | 1. *(10:15 – 11:15)* Cho 2–3 người ngoài nhóm dùng thử giao diện web, ghi đầy đủ vào `validation/log.md` (+5 điểm bonus).<br>2. *(11:15 – 12:45 sau khi Dũng push)* `git pull` → chạy `python run.py eval --wait 4` → chấm `eval/run-2.csv` → chạy `python run.py score eval/run-2.csv`.<br>3. Cập nhật bảng Lượt 1 → Lượt 2 vào `eval/README.md` và `eval/report.md`. | **12:45** |
| **Nguyễn Trường Thành** | `cost/` · *(link video dự phòng)* | 1. Rà `cost/personas.yaml` (xoá hết dòng `(ví dụ)`, kiểm tra nguồn từ khảo sát).<br>2. Chạy `python run.py simulate --wait 4 --rate-from eval/run-2.csv` (hoặc thử trước `--try 5`) để sinh `cost/simulate-1.csv` (≥50 phiên).<br>3. Điền đầy đủ `cost/cost-estimate.md` (chi phí/task thành công cơ sở, chi phí/tháng 3 kịch bản, kết luận 1 dòng).<br>4. Quay **video demo dự phòng** (~1–2 phút, gọi AI thật), up Drive/YouTube mở ẩn danh được và gửi link cho Duy. | **13:30** |
| **Nguyễn Trung Duy** *(Đội trưởng)* | `spec.md` · `README.md` · `slides/` · `demo-slides.pdf` | 1. *(10:15 – 12:30)* Cập nhật `spec.md` §2 (Impact có số từ khảo sát `1–2 giờ`, `200–500k+`), dọn các chỗ `____` trong `README.md`, dựng khung slide.<br>2. *(13:30 – 14:00)* Gom số `run-2` (Tâm) + số chi phí & link video (Thành) vào `spec.md` (§7, §8, §10), `README.md` và xuất **`demo-slides.pdf`** đặt ở thư mục gốc repo.<br>3. *(14:00 – 14:20)* Soát 7 hạng mục, kiểm không lọt `.env`/API key, chạy thử thuyết trình và **nộp form CP4 trước 14:30**. | **14:10** |

---

## 2. Quy tắc Git để không conflict

1. Mỗi người **chỉ `git add` đúng thư mục mình phụ trách**:
   - Dũng: `git add codebase/`
   - Tâm: `git add eval/ validation/ traces/`
   - Thành: `git add cost/`
   - Duy: `git add spec.md README.md slides/ demo-slides.pdf`
2. Trước khi push, luôn kéo code mới bằng:
   ```powershell
   git pull --rebase origin main
   ```
3. **Tuyệt đối không commit `.env` hay API key** (repo lọt key bị trừ 10 điểm).

---

## 3. Checklist tự soát trước khi nộp CP4 (14:30)

- [ ] **Hạng mục 1:** Bằng chứng pain (`evidence/summary.md`) — Đã có 2 nguồn đạt ngưỡng.
- [ ] **Hạng mục 2:** Impact có số (`spec.md` §2) — Cập nhật số từ khảo sát.
- [ ] **Hạng mục 3:** Thiết kế + bản chạy thử gọi AI thật (`spec.md` §4 + `codebase/`).
- [ ] **Hạng mục 4:** Bộ câu thử 24 câu + 4 metric (`eval/benchmark.csv`, `eval/metric_spec.yaml`).
- [ ] **Hạng mục 5:** Đánh giá Lượt 1 → Lượt 2 (`21/24 → x/24`, `eval/run-2.csv`, `eval/report.md`, `eval/README.md`).
- [ ] **Hạng mục 6:** Mô phỏng chi phí ≥50 phiên (`cost/simulate-1.csv`, `cost/cost-estimate.md`, `spec.md` §8).
- [ ] **Hạng mục 7:** `demo-slides.pdf` ở thư mục gốc repo + link video demo dự phòng mở được ở cửa sổ ẩn danh.
- [ ] **Bonus (+5 điểm):** Người dùng thử thật ghi trong `validation/log.md`.

*(Sau buổi demo, trước **23:59 tối 28/11**: mỗi thành viên tự tạo và push 1 file `reflection/<ten>.md` — không đụng file của nhau.)*
