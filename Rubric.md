# Rubric Day 20 · Xưởng nhãn video Road/SVM (100 điểm)

| # | Tiêu chí | Cách đo | Điểm |
|---|---|---|---|
| 1 | Guideline v0 → v1 | v0 một trang, có lý do chọn lớp; v1 có changelog, mỗi dòng trỏ form ID | 12 |
| 2 | Đo đồng thuận | Đủ chỉ số (F1, kappa, ID switch, flicker), số liệu đúng, đọc được ý nghĩa; có cả v0 và v1 | 13 |
| 3 | Edge case và form | ≥ 5 ca có bằng chứng; ≥ 3 form đúng khuôn, trong đó ≥ 1 được duyệt | 15 |
| 4 | QA và quyết định | Mẫu ≥ 60 nhãn, mã lỗi đúng, quyết định khớp quy tắc và số liệu, memo đủ | 15 |
| 5 | Kết quả nhãn | So với team-gold trên overlap clip (F1, kappa) và tỉ lệ lỗi QA mẫu: F1 0,50 → 0, 0,85 → 15 (tuyến tính); lỗi chính ≤ 5% (10) | 25 |
| 6 | Slide present nộp | Đủ 5 slide, số liệu cụ thể | 10 |
| 7 | Exit ticket + retro | 3 câu tự chấm (7) + 3 câu retro (3); exit câu 4 và retro câu 4 không tính điểm | 10 |
| | **Tổng** (chưa kể điểm cộng) | | **100** |

## Điểm cộng present (tối đa +10)

- Nhóm xung phong +4 (nhóm bốc thăm +1).
- Rubric trình bày +4: số liệu cụ thể, quy trình rõ, bài học đáng nhớ, phân vai.
- Câu hỏi hay hoặc trả lời hay cho nhóm khác +2.

## Trừ điểm

- −5 cho mỗi kết luận không có số liệu đi kèm (tối đa −10).
- −5 nếu nhóm thay đổi quy tắc mà không qua form.

Điểm kết quả nhãn tính theo nhóm; điểm quy trình có thể cộng/trừ cá nhân nếu coach quan sát một người không tham gia (có ghi lý do).

`python3 -m svmlab.gold_compare` in sẵn "Điểm F1 /15" theo đường tuyến tính ở tiêu chí 5 để nhóm tự kiểm; điểm chính thức do coach chấm.
