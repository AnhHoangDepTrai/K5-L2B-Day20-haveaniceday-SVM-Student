# Nhóm Day 20

- Level học: L2
- Hình thức: nhóm
- Mã nhóm hoặc mã cá nhân Coach cấp: HAVEANICEDAY
- Làm cá nhân: không áp dụng

| Thành viên | Vai Vòng 1 (Task 1–5) | Vai Vòng 2 & QA (Task 6–7) | Phụ trách chính & Đầu ra |
|---|---|---|---|
| Đỗ Anh Hoàng (Lead) | Guideline Owner + Data Lead | Điều phối CR/v1, chạy `verify`, làm Slide | Chạy `session assign`, giữ `guideline_v0/v1.pdf`, `changelog.md`, gửi ≥ 3 CR cho Coach duyệt, quản lý GitHub/push bài, tổng hợp `present.pdf` (5 slide). |
| Giang Nguyễn Xuân Bách | Annotator 1 (bí danh `bach`) | Annotator 1 (v1) → Kiểm chéo QA clip riêng của Bình/Bảo | Gán độc lập overlap clip (v0 & v1), review pre-label (Task 2, ≤ 10 track đầu) + gán 2 clip riêng, ghi ca khó vào `edge_cases.csv`. |
| Cao Quý Bình | Annotator 2 (bí danh `binh`) | Annotator 2 (v1) → Kiểm chéo QA clip riêng của Bách/Bảo | Gán độc lập overlap clip (v0 & v1), gán 2 clip riêng, xuất XML v0/v1, hỗ trợ phân tích bất đồng trong `iaa_report.md`. |
| Hoàng Gia Bảo | Annotator 3 (bí danh `bao`) | Annotator 3 (v1) → Kiểm chéo QA clip riêng của Bách/Bình | Gán độc lập overlap clip (v0 & v1), gán 2 clip riêng, điền `clip_metadata.csv`, kiểm tra `check_tracks` cho các XML. |
| Phạm Trung Thành | Reviewer / QA (hỗ trợ IAA v0) | Trọng tài `team-gold` & QA Lead | Chạy `iaa_video` v0, chọn 3 ca bất đồng; ở Task 6 tạo task phân xử `team-gold` từ các bản v1, lập `qc2_sheet.csv` (≥ 60 nhãn), chạy `gold_compare` ra `gold_report.md` và viết `decision.md`. |

Nếu lớp yêu cầu đối chiếu MSSV, điền thông tin đó qua kênh nộp của lớp.
