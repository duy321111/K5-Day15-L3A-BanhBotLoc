# Reflection — Nguyễn Trung Duy

> Mã học viên: `2A202603387` · Lớp `L3A` · Nhóm **BanhBotLoc** (Track C — Trợ lý xếp lịch 1 ngày tại VinWonders Phú Quốc)

1. **Vai trò + phần mình làm (trỏ tới file / commit):**
   - Mình là Đội trưởng nhóm BanhBotLoc (`TEAMS.md`), phụ trách định hướng sản phẩm, tổng hợp bằng chứng, hoàn thiện tài liệu đặc tả, giao diện trình diễn và điều phối nộp đủ 4 checkpoint CP1–CP4.
   - Phần việc chính trên repo: tổng hợp bằng chứng 2 nguồn tại `evidence/summary.md` (commit `3209376`), cập nhật `spec.md` (§0–§2 Impact `585 triệu đ/tháng`, §7–§10, commits `6fb3487`, `0d9434f`), dọn `README.md`, lập kế hoạch chia file không xung đột `docs/cp4-plan.md` (commit `4a5ee4b`).
   - Trực tiếp thiết kế & triển khai giao diện web local (`codebase/app.py`, `codebase/ui/`, commit `b74cb30`) và bộ slide demo font Lora + xuất `demo-slides.pdf` ở thư mục gốc (`slides/outline.md`, `slides/demo-slides.html`, `demo-slides.pdf`, commit `0d9434f`).

2. **AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):**
   - Mình dùng **Antigravity** để hỗ trợ dựng giao diện web local (HTML/CSS/JS thuần chạy trên `http.server` của Python), đối chiếu checklist từng mốc CP3–CP4, tổng hợp số liệu từ `evidence/survey/ket-qua.md` và tạo khung slide in PDF.
   - **Những chỗ phải kiểm và sửa lại output của AI:** (1) Ban đầu AI tạo giao diện tối màu nhiều hiệu ứng neon/emoji mang cảm giác "dashboard AI" — mình yêu cầu thiết kế lại hoàn toàn sang phong cách trang du lịch editorial sáng, bỏ hết emoji và tách khu lập lịch khỏi khu công cụ kỹ thuật; (2) Khi ghép nền 3D (`hero-3d-bg.jpg`), CSS bị `z-index` che mất nền và quá chói, đồng thời 1 ảnh mục Công viên nước bị lấy nhầm sang ảnh phòng họp — mình mở trình duyệt kiểm tra trực tiếp, chụp lỗi để sửa đúng ảnh và hạ tông sang màu kem cát dịu mắt; (3) Với mọi con số đưa vào `spec.md` và `demo-slides.pdf`, mình đối chiếu lại với `run-1.csv`, `run-2.csv`, `cp3-review-5.md` và `cost-estimate.md` để đảm bảo trung thực 100%.

3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   - Ở Lượt 1 (`run-1@20261128-001447`, `21/24` đạt), ba câu khó `B16`, `B21`, `B22` cùng trượt vì một lỗi tưởng rất nhỏ: đầu vào ghi *"2 người lớn và 1 bé 145 cm, có 1 người lớn nặng 100/120/160 kg"*, bộ đọc regex cộng nhầm cụm mô tả cân nặng thành thêm 1 người lớn nữa → vé cổng bị tính thành `3.800.000đ` thay vì `2.850.000đ` và ứng dụng báo bất khả thi ngay trước bước gọi AI.
   - Sau khi Dũng sửa ở commit `a5b4df3`, cả 3 câu đều đạt ở Lượt 2 (`23/24 = 95,8%`, `run-2@20261128-115430`), nhưng lại phát sinh 1 lỗi kỹ thuật `TimeoutError` ở câu `B09` (nhóm giữ nguyên trong mẫu số 24).
   - **Bài học rút ra:** khi làm sản phẩm AI, lỗi nghiêm trọng thường nằm ở **lớp đọc đầu vào, kiểm ràng buộc và độ ổn định API** chứ không chỉ ở prompt; chỉ khi xây bộ câu thử biên (chiều cao, cân nặng, ngân sách sát ngưỡng), lưu trace từng bước và chấm chéo độc lập (Thành khớp `5/5` với Tâm) thì nhóm mới nhìn thấy đúng chỗ hỏng để sửa thay vì ảo tưởng từ vài lần demo suôn sẻ.
