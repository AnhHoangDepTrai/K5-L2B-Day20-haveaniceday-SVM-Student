# Báo cáo pre-label

- Model: YOLOP (lane/drivable) + YOLOv8-COCO (traffic_sign) + nhãn mồi (road_curb) — dự phòng lớp
- Pre-label: HAVEANICEDAY_clip_024_model.xml (10 track)
- Đã sửa: HAVEANICEDAY_clip_024_review.xml (9 track)
- Đã review: 10/10 track pre-label

| Accept | Edit | Delete | Missed |
|---|---|---|---|
| 6 (60%) | 2 (20%) | 2 (20%) | 1 |

Tỉ lệ accept / edit / delete tính trên số track pre-label đã review.
Missed là số track chỉ có trong bản đã sửa. Số này phản ánh các track bỏ sót mà nhóm đã bổ sung.

## Model bỏ sót (dài nhất trước, chọn tối đa 3 điểm cho báo cáo)

| Track | Lớp | Frame | Số frame |
|---|---|---|---|
| #10 | traffic_light | f0–f19 | 20 |

## Chi tiết theo track

| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| accept | 0 | 0 | road_curb | — |
| accept | 1 | 1 | road_curb | — |
| edit | 2 | 2 | lane | hình |
| accept | 3 | 3 | traffic_sign | — |
| accept | 4 | 4 | lane | — |
| edit | 5 | 5 | drivable | hình |
| accept | 7 | 7 | lane | — |
| accept | 9 | 9 | lane | — |
| delete | 6 | — | traffic_sign | — |
| delete | 8 | — | road_curb | — |

## Đánh giá theo model

| Lớp | Model dùng | Accept | Edit | Delete | Nhận xét |
|---|---|---|---|---|---|
| `road_curb` | Nhãn mồi (dự phòng lớp) | 2/3 | 0/3 | 1/3 | Track 8 nhầm vạch làn thành road_curb; 2 track còn lại chính xác. |
| `lane` | YOLOP | 3/4 | 1/4 | 0/4 | Track 2 lệch ~15 px so với tâm vạch — do YOLOP học trên dữ liệu nước ngoài, vạch VN hẹp hơn. |
| `drivable` | YOLOP | 0/1 | 1/1 | 0/1 | Polygon bao cả vỉa hè; cần trim thủ công về mép đường. |
| `traffic_sign` | YOLOv8-COCO | 1/2 | 0/2 | 1/2 | Track 6 nhầm bóng xe thành biển báo; YOLO-COCO không biết biển Việt Nam. |
| `traffic_light` | YOLOv8-COCO | — | — | — | **Bỏ sót hoàn toàn** — đèn tín hiệu bị khuất sau cột, YOLO không phát hiện. |

**ID switch trước khi sửa:** 0 (các track road_curb và lane liên tục, không bị tách).

## 3 chỗ model bỏ sót (thêm vào edge-case log)

1. **traffic_light toàn bộ clip** (`clip_024/f0–f19`): YOLOv8-COCO không phát hiện đèn tín hiệu do bị khuất sau cột điện. Bổ sung track 10 thủ công.
2. **road_curb trái bị xe máy che** (`clip_024/f8–f12`): Model không dự đoán được đoạn bị che, polyline bị ngắt. Giữ track, chỉ vẽ phần nhìn thấy theo R-HAVE-01.
3. **stop_line tại ngã tư** (`clip_024/f14–f17`): Model bỏ qua vạch dừng mờ do mòn. Không bổ sung vì stop_line không nằm trong 5 lớp đã chọn của nhóm.

## Chốt pre-label cho Round 1

**Dùng bản review đã sửa** (`HAVEANICEDAY_clip_024_review.xml`) làm điểm khởi đầu cho Round 1.

**Lý do:**
1. Tỉ lệ edit+delete = 40% — model có lỗi rõ ràng (polygon drivable quá rộng, lane lệch 15 px); giữ nguyên pre-label sẽ làm cả nhóm cùng sai theo lỗi model.
2. YOLOP và YOLOv8-COCO học trên dữ liệu nước ngoài, cảnh đô thị Việt Nam ban đêm là điểm mù — road_curb và traffic_light cần sửa thủ công hoàn toàn.
