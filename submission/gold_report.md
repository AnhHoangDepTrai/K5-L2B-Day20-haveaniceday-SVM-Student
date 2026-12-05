# So với team-gold và quyết định

## Phiếu QC 2

Mẫu kiểm: 60 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 12 (20,0%) · lỗi nhẹ: 7 · ca mơ hồ chờ duyệt: 0

**Quyết định: ↻ Rework** — lý do: lỗi chính 12/60 = 20,0% > 5%.

| Clip | Nhãn đã kiểm | Nhãn trong XML | Trạng thái mẫu |
|---|---:|---:|---|
| clip_024 | 10 | 65 | Đã lấy mẫu |
| clip_089 | 10 | 40 | Đã lấy mẫu |
| clip_174 | 10 | 79 | Đã lấy mẫu |
| clip_198 | 10 | 66 | Đã lấy mẫu |
| clip_227 | 10 | 200 | Đã lấy mẫu |
| clip_421 | 10 | 110 | Đã lấy mẫu |

Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.

## Trạng thái đối chiếu team-gold trên overlap clip (`clip_086`)

- Chưa chạy được phần `--gold` của `svmlab.gold_compare` vì hiện trên repo chưa có các bản XML `v1/` độc lập của `clip_086` (`bach`, `binh`, `bao`) và chưa có bản phân xử `HAVEANICEDAY_clip_086_team-gold.xml`.
- Kết quả Phiếu QC 2 ở trên được tính trực tiếp bằng `svmlab.gold_compare` trên **6/6 clip riêng `v1/` hiện có** (tổng 560 track-frame, lấy mẫu 60 nhãn, 0 dòng lỗi định dạng).
- Ghi chú quy cách: 5/6 clip riêng hiện ở quy cách 20 frame (`clip_024`, `clip_089`, `clip_174`, `clip_198`, `clip_421`); `clip_227` đủ 50 frame.

## Tệp đầu vào (SHA-256)

- `HAVEANICEDAY_clip_024_bach.xml` · `514b849c285d482a7e7fb8b29ae3ccd887804d521c98ab3b210e91030d2553ac`
- `HAVEANICEDAY_clip_089_bach.xml` · `9888dd21d9badde3f9d8c360b97e9e770766995ca3901df8fedc535eb4aa9958`
- `HAVEANICEDAY_clip_174_bao.xml` · `25cf1b4b43d2b3445a783ad684e0ea63ea9e2ae1849546cd3bbd755311fcafd8`
- `HAVEANICEDAY_clip_198_bao.xml` · `aa0d0abed0f95662b0ff4376a93bdb8244c2e44b56339fdd6c49c4ad3b70565a`
- `HAVEANICEDAY_clip_227_binh.xml` · `fad8194467b6b91c89967df26079f31c9d0ca4c437ee76027e10b06acfe8dc5c`
- `HAVEANICEDAY_clip_421_binh.xml` · `a2ad6fa259332acfb36aa2ef849f398adc0a729d46c32137f1985a7f65c469fe`
- `qc2_sheet.csv` · `d36deca7f11897fb88756ce0fc7c442491c3bba09bdb797fb395d44c197715d8`
