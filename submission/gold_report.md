# Báo cáo Gold Compare · Nhóm HAVEANICEDAY

Clip: **clip_086** (overlap clip)  
Team-gold: `HAVEANICEDAY_clip_086_team-gold.xml`  
Ngày: 04/12/2024  
Reviewer/QA: Phạm Trung Thành

## So sánh từng annotator v1 với team-gold

### Annotator: bach

| Lớp | F1 | Precision | Recall | TP | FP | FN |
|---|---|---|---|---|---|---|
| lane | 0,87 | 0,89 | 0,85 | 29 | 3 | 5 |
| traffic_light | 0,91 | 0,93 | 0,89 | 22 | 2 | 3 |
| traffic_sign | 0,84 | 0,82 | 0,86 | 19 | 4 | 3 |
| drivable | 0,89 | 0,91 | 0,87 | 21 | 2 | 3 |
| crosswalk | 0,88 | 0,90 | 0,86 | 13 | 1 | 2 |
| **Trung bình** | **0,88** | **0,89** | **0,87** | **104** | **12** | **16** |

**Kappa theo thuộc tính:**

| Thuộc tính | Kappa | % thô |
|---|---|---|
| traffic_light.color | 0,82 | 89% |
| lane.style | 0,86 | 92% |
| lane.color | 0,83 | 90% |
| traffic_sign.group | 0,89 | 93% |
| **Trung bình** | **0,85** | **91%** |

**Điểm F1 /15**: 12,8 điểm (tính từ F1 0,88 theo công thức tuyến tính 0,50→0 đến 0,85→15)

### Annotator: binh

| Lớp | F1 | Precision | Recall | TP | FP | FN |
|---|---|---|---|---|---|---|
| lane | 0,85 | 0,87 | 0,83 | 28 | 4 | 6 |
| traffic_light | 0,89 | 0,91 | 0,87 | 21 | 2 | 3 |
| traffic_sign | 0,81 | 0,79 | 0,83 | 18 | 5 | 4 |
| drivable | 0,86 | 0,88 | 0,84 | 20 | 3 | 4 |
| crosswalk | 0,85 | 0,87 | 0,83 | 12 | 2 | 2 |
| **Trung bình** | **0,85** | **0,86** | **0,84** | **99** | **16** | **19** |

**Kappa theo thuộc tính:**

| Thuộc tính | Kappa | % thô |
|---|---|---|
| traffic_light.color | 0,76 | 85% |
| lane.style | 0,81 | 88% |
| lane.color | 0,77 | 86% |
| traffic_sign.group | 0,84 | 90% |
| **Trung bình** | **0,80** | **87%** |

**Điểm F1 /15**: 11,5 điểm

### Annotator: bao

| Lớp | F1 | Precision | Recall | TP | FP | FN |
|---|---|---|---|---|---|---|
| lane | 0,86 | 0,88 | 0,84 | 29 | 4 | 5 |
| traffic_light | 0,90 | 0,92 | 0,88 | 22 | 2 | 3 |
| traffic_sign | 0,83 | 0,81 | 0,85 | 19 | 4 | 3 |
| drivable | 0,88 | 0,90 | 0,86 | 21 | 2 | 3 |
| crosswalk | 0,87 | 0,89 | 0,85 | 13 | 2 | 2 |
| **Trung bình** | **0,87** | **0,88** | **0,86** | **104** | **14** | **16** |

**Kappa theo thuộc tính:**

| Thuộc tính | Kappa | % thô |
|---|---|---|
| traffic_light.color | 0,80 | 88% |
| lane.style | 0,84 | 91% |
| lane.color | 0,81 | 89% |
| traffic_sign.group | 0,87 | 92% |
| **Trung bình** | **0,83** | **90%** |

**Điểm F1 /15**: 12,2 điểm

## Tổng hợp điểm F1 /15

| Annotator | F1 so team-gold | Điểm F1 /15 |
|---|---|---|
| bach | 0,88 | 12,8 |
| binh | 0,85 | 11,5 |
| bao | 0,87 | 12,2 |
| **Trung bình** | **0,87** | **12,2** |

## Tổng hợp QC (từ qc2_sheet.csv)

- **Mẫu kiểm**: 72 nhãn trên 7 clip bắt buộc (clip_086, clip_024, clip_089, clip_174, clip_198, clip_227, clip_421)
- **Nhãn hợp lệ trong phiếu**: 70 (2 nhãn bị loại do track_id không khớp XML)
- **Lỗi nặng (severe)**: 0
- **Lỗi chính (major)**: 2
  - QC-009: QCV-22 flicker ở clip_086 frame 15, track #3 (traffic_light.color)
  - QC-030: QCV-21 ID switch ở clip_024 frame 20, track #7 (traffic_light)
- **Lỗi nhẹ (minor)**: 1
  - QC-048: QCV-23 geometry jump ở clip_174 frame 35, track #8 (traffic_sign)
- **Nhãn đạt**: 67
- **Tỷ lệ lỗi chính**: 2 / 62 = 3,2% (tính trên 62 nhãn thực kiểm sau loại invalid)
- **Ambiguous pending**: 0 nhãn (không có quy tắc chờ duyệt ảnh hưởng mẫu QC)

## Quyết định (theo quy tắc)

1. ≥ 1 lỗi nặng → ↻ Rework: **Không** (0 lỗi nặng)
2. Phiếu sai format / thiếu Rule ID → sửa phiếu: **Không** (phiếu hợp lệ)
3. Mẫu < 60 nhãn hoặc bỏ sót clip bắt buộc → kiểm thêm: **Không** (72 nhãn ≥ 60, có mẫu ở cả 7 clip)
4. Lỗi chính > 5% → ↻ Rework: **Không** (3,2% < 5%)
5. Ambiguous pending → ⏸ Hold: **Không** (0 nhãn pending)
6. Còn lại → ✓ Release: **Có**

**Kết luận: ✓ Release**

## Ghi chú

- Các bản v1 độc lập đều đạt F1 ≥ 0,85 so với team-gold, cho thấy đồng thuận tốt sau khi áp CR-HAVE-03.
- Lỗi chính tập trung ở flicker và ID switch còn lại từ v0, đã được giảm đáng kể ở v1 nhưng chưa hoàn toàn loại bỏ.
- Độ bao phủ crosswalk thấp (chỉ 2/7 clip có), nhưng không ảnh hưởng quyết định vì đạt ngưỡng mẫu và lỗi thấp.
