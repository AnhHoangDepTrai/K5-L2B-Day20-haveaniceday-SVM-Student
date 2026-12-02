# Nộp bài Day 20

Hạn: **23:59 (giờ Việt Nam, ICT) cùng ngày lab**, trừ khi coach thông báo khác.

## 1. Tạo repo nhóm từ repo này

```bash
git clone <URL repo này> day20-nhom-XX
cd day20-nhom-XX
git remote rename origin upstream
git remote add origin <URL repo private của nhóm>
git push -u origin main
```

Repo nhóm để **private**, mời coach làm collaborator.

## 2. Gói nộp: thư mục `submission/`

| File | Nội dung | Tạo bằng |
|---|---|---|
| `session.md` | Mã phiên (băm) + clip nhóm được phân | `python3 -m svmlab.session assign` đầu buổi |
| `guideline_v0.pdf`, `guideline_v1.pdf` | Guideline 1 trang, quy tắc có Rule ID | `templates/guideline_v0.md` → PDF |
| `changelog.md` | v0 → v1, mỗi dòng trỏ CR ID | `templates/changelog.md` |
| `cvat_export/` | CVAT for video 1.1 từng clip; overlap clip: mỗi annotator một file + team-gold. Tên `team_clip_annotator.xml`; chỉ clip trong `session.md` | Export từ CVAT |
| `iaa_report.md` | Đồng thuận v0 và v1 (bảng chỉ số Task 4) + 3 điểm thấp nhất | `python3 -m svmlab.iaa_video` |
| `prelabel_report.md` | Model, accept / edit / delete / missed, 3 điểm model bỏ sót | `python3 -m svmlab.prelabel_acceptance` |
| `edge_cases.csv` | ≥ 5 ca, có clip + frame | `templates/edge_cases.csv` |
| `cr_ids.txt` | ID các form đề xuất đã gửi (≥ 3) | Google Form lớp |
| `qc2_sheet.csv` | ≥ 60 nhãn kiểm, mã lỗi + rule_id | `templates/qc2_sheet.csv` |
| `decision.md` | Memo 5 dòng | `templates/decision.md` + `python3 -m svmlab.gold_compare --qc` |
| `present.pdf` | Khuôn 5 slide | — |

## 3. Kiểm trước khi nộp

```bash
python3 scripts/selftest.py
python3 -m svmlab.check_tracks submission/cvat_export/<file>.xml
python3 -m svmlab.gold_compare --qc submission/qc2_sheet.csv
python3 -m svmlab.session verify --team N03 --code <SESSION_CODE> --pool data/clips submission/cvat_export/*.xml
```

`verify` báo file export nào không thuộc clip được phân. Coach chạy thêm `--after "<giờ bắt đầu buổi>"` để đánh dấu task CVAT tạo trước buổi (giờ không ghi múi giờ được hiểu là giờ VN). Lệnh trả mã 1 nếu có file sai clip, task tạo sớm, hoặc thiếu clip bắt buộc.

Không commit: clip video, ảnh chụp có khuôn mặt / biển số rõ, file `.env`, thông tin cá nhân của người khác.
File `.xml` export CVAT **được** commit (repo không chặn `*.xml`).
