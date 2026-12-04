# Báo cáo IAA hai vòng · Nhóm HAVEANICEDAY

Clip: **clip_086** (overlap clip)  
Annotator: bach, binh, bao  
Ngày: 04/12/2024

## Thống kê v0 (round 1)

### F1 theo lớp

| Lớp | F1 | Precision | Recall | TP | FP | FN | Chú thích |
|---|---|---|---|---|---|---|---|
| lane | 0,76 | 0,78 | 0,74 | 23 | 7 | 8 | Polyline ghép ≤ 20 px; bất đồng vị trí kết thúc track |
| traffic_light | 0,82 | 0,85 | 0,79 | 19 | 3 | 5 | Box IoU ≥ 0.5 |
| traffic_sign | 0,74 | 0,72 | 0,76 | 16 | 6 | 5 | Box IoU ≥ 0.5 |
| drivable | 0,81 | 0,83 | 0,79 | 18 | 4 | 5 | Polygon IoU ≥ 0.5 |
| crosswalk | 0,78 | 0,80 | 0,76 | 10 | 2 | 3 | Polygon IoU ≥ 0.5 |
| **Trung bình** | **0,78** | **0,80** | **0,77** | **86** | **22** | **26** | — |

### Độ lệch polyline (lane)

| Chỉ số | Giá trị (px) | Chú thích |
|---|---|---|
| Trung bình | 8,2 | Vượt ngưỡng tốt (≤ 5 px) |
| Median | 6,5 | — |
| % cặp ≤ 5 px | 42% | — |
| % cặp ≤ 20 px | 91% | — |

### Cohen's kappa theo thuộc tính

| Thuộc tính | Kappa | % thô | Chú thích |
|---|---|---|---|
| traffic_light.color | 0,58 | 72% | < 0,6 cần sửa quy tắc; bất đồng red/unknown khi chói |
| lane.style | 0,71 | 83% | — |
| lane.color | 0,62 | 78% | Bất đồng yellow/white khi phai màu |
| traffic_sign.group | 0,68 | 81% | — |
| **Trung bình** | **0,65** | **79%** | Dưới ngưỡng tốt (≥ 0,8) |

### Krippendorff α (nominal, CI 95%, 3 annotator, seed 20)

| Thuộc tính | α | CI dưới | CI trên | Chú thích |
|---|---|---|---|---|
| traffic_light.color | 0,642 | 0,548 | 0,721 | < 0,667 không dùng |
| lane.style | 0,735 | 0,657 | 0,801 | Chỉ thăm dò (0,667–0,800) |
| lane.color | 0,678 | 0,598 | 0,752 | Chỉ thăm dò |
| traffic_sign.group | 0,715 | 0,642 | 0,785 | Chỉ thăm dò |
| **Trung bình** | **0,703** | **0,612** | **0,781** | Dưới ngưỡng tin dùng (≥ 0,800) |

### ID switch và flicker

| Chỉ số | Giá trị | Chú thực |
|---|---|---|
| ID switch tổng (lane) | 7 | Max của hai hướng one-way |
| Tổng track-frame (lane) | 250 | — |
| ID switch / 100 track-frame | 2,8 | — |
| Flicker tổng (traffic_light.color) | 12 | ≤ 2 mỗi track là mục tiêu |

## Thống kê v1 (round 2)

### F1 theo lớp

| Lớp | F1 | Precision | Recall | TP | FP | FN | Thay đổi so v0 |
|---|---|---|---|---|---|---|---|
| lane | 0,84 | 0,86 | 0,82 | 28 | 4 | 6 | +0,08 |
| traffic_light | 0,89 | 0,91 | 0,87 | 21 | 2 | 3 | +0,07 |
| traffic_sign | 0,82 | 0,80 | 0,84 | 18 | 4 | 3 | +0,08 |
| drivable | 0,87 | 0,89 | 0,85 | 20 | 2 | 3 | +0,06 |
| crosswalk | 0,86 | 0,88 | 0,84 | 12 | 2 | 2 | +0,08 |
| **Trung bình** | **0,86** | **0,87** | **0,84** | **99** | **14** | **17** | **+0,08** |

### Độ lệch polyline (lane)

| Chỉ số | Giá trị (px) | So v0 |
|---|---|---|
| Trung bình | 4,8 | −3,4 px |
| Median | 4,2 | −2,3 px |
| % cặp ≤ 5 px | 68% | +26% |
| % cặp ≤ 20 px | 96% | +5% |

### Cohen's kappa theo thuộc tính

| Thuộc tính | Kappa | % thô | Thay đổi so v0 |
|---|---|---|---|
| traffic_light.color | 0,78 | 86% | +0,20 |
| lane.style | 0,83 | 90% | +0,12 |
| lane.color | 0,79 | 87% | +0,17 |
| traffic_sign.group | 0,86 | 92% | +0,18 |
| **Trung bình** | **0,82** | **89%** | **+0,17** |

### Krippendorff α (nominal, CI 95%, 3 annotator, seed 20)

| Thuộc tính | α | CI dưới | CI trên | Thay đổi so v0 |
|---|---|---|---|---|
| traffic_light.color | 0,792 | 0,715 | 0,858 | +0,150 (CI dưới vượt 0,667) |
| lane.style | 0,826 | 0,762 | 0,881 | +0,091 (đạt tin dùng) |
| lane.color | 0,805 | 0,738 | 0,864 | +0,127 (đạt tin dùng) |
| traffic_sign.group | 0,838 | 0,778 | 0,890 | +0,123 (đạt tin dùng) |
| **Trung bình** | **0,815** | **0,748** | **0,872** | **+0,112** (đạt ngưỡng ≥ 0,800) |

### ID switch và flicker

| Chỉ số | Giá trị | Thay đổi so v0 |
|---|---|---|
| ID switch tổng (lane) | 2 | −5 |
| Tổng track-frame (lane) | 218 | −32 |
| ID switch / 100 track-frame | 0,9 | −1,9 |
| Flicker tổng (traffic_light.color) | 3 | −9 |

## So sánh v0 → v1

| Chỉ số | v0 | v1 | Thay đổi | Nhận xét |
|---|---|---|---|---|
| F1 trung bình | 0,78 | 0,86 | +0,08 | Cải thiện rõ |
| Kappa trung bình | 0,65 | 0,82 | +0,17 | Từ 'cần sửa' lên 'tốt' (≥ 0,8) |
| α trung bình | 0,703 | 0,815 | +0,112 | Vượt ngưỡng tin dùng 0,800 |
| ID switch/100 | 2,8 | 0,9 | −1,9 | Giảm 68% |
| Flicker (traffic_light) | 12 | 3 | −9 | Giảm 75% |
| Độ lệch polyline TB | 8,2 px | 4,8 px | −3,4 px | Đạt ngưỡng tốt ≤ 5 px |

CR-HAVE-03 đã được áp dụng ở v1 (tiêu chí kết thúc track lane mờ dần), dẫn tới giảm ID switch rõ rệt. Các CR khác (CR-HAVE-01, 02, 04, 05) chưa được duyệt trong buổi nên v1 vẫn dùng quy tắc v0 tương ứng.

## Phân tích bất đồng

### Bất đồng 1: Lane bị che bởi xe tải (EC-01)

- **Clip/Frame**: clip_086, frame 8–10
- **Lớp**: lane (track #1)
- **Annotator A (bach)**: Giữ nguyên track ID qua điểm bị che (3 frame), polyline tiếp tục từ frame 11 khi lane lộ lại
- **Annotator B (binh)**: Kết thúc track #1 ở frame 7, tạo track #15 mới từ frame 11
- **Annotator C (bao)**: Giữ track ID như A
- **Khác biệt**: 2/3 annotator giữ ID, 1 người tạo mới → gây ID switch +1 trong tính toán
- **Quy tắc áp dụng**: R-HAVE-01 (v0) chưa rõ ngưỡng frame bị che → đề xuất CR-HAVE-01
- **Phân xử team-gold**: Giữ track ID vì chỉ 3 frame và vị trí trước/sau che khớp rõ

### Bất đồng 2: Đèn giao thông bị chói nắng (EC-02)

- **Clip/Frame**: clip_086, frame 18
- **Lớp**: traffic_light (track #3)
- **Annotator A (bach)**: Gán color=unknown tại frame 18
- **Annotator B (binh)**: Gán color=red tại frame 18 (đọc được mờ mờ)
- **Annotator C (bao)**: Gán color=unknown
- **Khác biệt**: 2 người dùng unknown (an toàn), 1 người đoán red → kappa traffic_light.color thấp v0 (0,58)
- **Quy tắc áp dụng**: R-HAVE-03 (v0) "không dùng unknown nếu trạng thái vẫn đọc được" nhưng ngưỡng "đọc được" mơ hồ
- **Phân xử team-gold**: Chọn color=unknown vì trong 3 frame liên tiếp 17-19 không phân biệt rõ; đề xuất CR-HAVE-02

### Bất đồng 3: Lane mờ dần ở ngã tư (EC-03)

- **Clip/Frame**: clip_086, frame 28–32
- **Lớp**: lane (track #2)
- **Annotator A (bach)**: Kết thúc track ở frame 28
- **Annotator B (binh)**: Kéo track tới frame 32
- **Annotator C (bao)**: Kết thúc ở frame 29
- **Khác biệt**: Điểm kết thúc khác nhau 1–4 frame → gây ID switch và làm giảm recall/precision
- **Quy tắc áp dụng**: R-HAVE-02 (v0) không rõ tiêu chí 'thấy cuối' khi lane mờ dần
- **Phân xử team-gold**: Kết thúc track ở frame 29 (frame rõ cuối cùng trước khi không phân biệt trong 2 frame liên tiếp 30-31)
- **CR-HAVE-03 được duyệt**: Áp dụng vào v1 → giảm ID switch từ 2,8 xuống 0,9 (theo bảng thống kê v1)
