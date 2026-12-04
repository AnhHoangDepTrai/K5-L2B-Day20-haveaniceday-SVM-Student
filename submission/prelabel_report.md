# Báo cáo pre-label

- Model: Road v2.0 pre-label (Coach cấp)
- Pre-label: HAVEANICEDAY_clip_024_model.xml (10 track)
- Đã sửa: HAVEANICEDAY_clip_024_review.xml (10 track)
- Đã review: 10/10 track pre-label

| Accept | Edit | Delete | Missed |
|---|---|---|---|
| 7 (70%) | 2 (20%) | 1 (10%) | 1 |

Tỉ lệ accept / edit / delete tính trên số track pre-label đã review.
Missed là số track chỉ có trong bản đã sửa. Số này phản ánh các track bỏ sót mà nhóm đã bổ sung.

## Model bỏ sót (dài nhất trước, chọn tối đa 3 điểm cho báo cáo)

| Track | Lớp | Frame | Số frame |
|---|---|---|---|
| #10 | stop_line | f10–f15 | 6 |

## Chi tiết theo track

| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| accept | 0 | 0 | lane | — |
| accept | 1 | 1 | lane | — |
| edit | 2 | 2 | traffic_light | thuộc tính |
| accept | 3 | 3 | traffic_sign | — |
| accept | 4 | 4 | lane | — |
| edit | 5 | 5 | drivable | hình |
| accept | 6 | 6 | traffic_light | — |
| accept | 7 | 7 | lane | — |
| accept | 9 | 9 | lane | — |
| delete | 8 | — | traffic_sign | — |

## Ví dụ minh họa

1. **Track 2 – traffic_light edit** (`clip_024/frame 5–15`): Model gán `color=unknown` nhưng đèn đỏ hoàn toàn rõ. Sửa thành `color=red` từ frame 5. Lỗi này có thể do model thiếu dữ liệu huấn luyện về góc nhìn thấp. Rule liên quan: **[R-HAVE-03]**.

2. **Track 5 – drivable edit** (`clip_024/frame 0–49`): Model vẽ polygon bao gồm cả vỉa hè bên phải (rộng hơn thực tế, x từ 200→1080). Trim polygon về sát mép đường (x từ 300→980) để đúng với `area_type=direct`. Rule liên quan: **[R-HAVE-05]**.

3. **Track 8 – delete** (`clip_024/frame 20–25`): Model tạo bounding box `traffic_sign` tại vị trí là bóng của xe ô tô trên mặt đường. Không có biển báo thực tế tại tọa độ đó. Xóa toàn bộ track.
