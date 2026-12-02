# Lab Day 20 — tóm tắt nhiệm vụ (bản cho học viên)

Buổi 240′, 14:00–18:00. Nhóm 4–5 người. Mỗi nhóm: 1 overlap clip + 6 clip riêng (10 s, 5 fps, gán mọi frame).
Clip tải trước buổi từ pool coach upload; đầu buổi coach đọc session code, nhóm chạy `python3 -m svmlab.session assign` để biết clip của mình (ghi `submission/session.md`).
Lab không dạy lại taxonomy hay QCVN 41; trọng tâm là quy trình nhóm: thống nhất quy tắc, đo đồng thuận,
đổi quy tắc có kiểm soát, bàn giao bằng số liệu.

Quy tắc buổi: (1) mọi quyết định về quy tắc phải ghi lại; (2) không sửa guideline miệng, mọi thay đổi đi qua form; (3) mọi chỉ số phải có số liệu, không "khoảng".

## Vai (round 1, đổi ở Task 6)

| Vai | Việc chính |
|---|---|
| Annotator ×2–3 | Review/sửa pre-label trên overlap clip và clip riêng; không bàn với nhau trên overlap clip cho đến Task 5 |
| Reviewer / QA | Kiểm chéo clip người khác; adjudicate overlap clip thành team-gold; chạy QA mẫu |
| Guideline owner (+ Data lead nếu nhóm 4 người) | Giữ guideline v0/v1, changelog; gửi form đề xuất; quản lý tệp, tên clip |

## Nhiệm vụ

| Task | Thời gian | Việc | Đầu ra | Script hỗ trợ |
|---|---|---|---|---|
| 1 Guideline v0 | 20′ | Chọn 4–5 lớp cốt lõi + lý do; 5 quy tắc video có Rule ID; gán thử 3 frame | guideline v0, edge-case log ≥ 3 dòng | `templates/guideline_v0.md` |
| 2 Pre-label | 20′ | Chạy model trên 1 clip riêng được phân, review 10 track đầu: accept / edit / delete / missed | prelabel_report.md | `svmlab.prelabel_acceptance` |
| 3 Round 1 | 35′ | Gán độc lập overlap clip rồi clip riêng; giữ ID; đổi màu đèn đúng frame | export CVAT từng người | `svmlab.check_tracks` |
| 4 IAA v0 | 20′ | F1, độ lệch polyline, kappa, α, ID switch, flicker; chọn 3 điểm thấp nhất | iaa_report.md (v0) | `svmlab.iaa_video` |
| 5 Triage + guideline | 20′ | Phân loại A/B/C; edge-case log ≥ 5; ≥ 3 form đề xuất; v1 + changelog | edge_cases.csv, CR, changelog | `templates/` |
| 6 Round 2 + QA | 25′ | Đổi vai; sửa theo v1; team-gold; IAA v1; QA ≥ 60 nhãn; quyết định | qc2_sheet.csv, decision.md | `svmlab.gold_compare` |
| 7 Present | 10′ + 45′ | Khuôn 5 slide; suất 4′ + 1′ hỏi đáp, xung phong | present.pdf | — |

Triage (Task 5): (A) một người sai · (B) quy tắc mơ hồ · (C) khung hình quá khó nên "không gán" cũng đúng. Chỉ B và C dẫn đến đổi guideline.

Khuôn quy tắc: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

Khuôn 5 slide: (1) clip và pre-label, tỉ lệ accept/edit/delete; (2) quy trình và phân vai; (3) đồng thuận v0 → v1; (4) 2 edge case + form và kết quả duyệt; (5) quyết định + 1 bài học.

Stretch (không tính điểm): IDF1 và HOTA bằng TrackEval trên traffic_light và traffic_sign (A làm GT, B làm tracker, đổi vai rồi lấy trung bình). Không áp dụng cho polyline.
