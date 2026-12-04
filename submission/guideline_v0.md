# Guideline v0 · Nhóm HAVEANICEDAY · Road v2.0 · Day 20

> Tối đa một trang. Chỉ gán phần tử đường; không gán xe, người, xe đạp hoặc lớp ngoài Road v2.0.

## 1. Lý do chọn lớp

Xem qua 9 clip (180 frame): 7/9 clip đô thị ban đêm hoặc chạng vạng → lane mờ, ánh đèn phản quang. Tất cả clip đều có **road_curb** rõ hơn lane. 5/9 clip có đèn tín hiệu. 4/9 clip có biển báo. Không clip nào có vạch dừng rõ, crosswalk chỉ xuất hiện mờ ở 1 clip.

## 2. Năm lớp cốt lõi

Dùng cùng bộ lớp cho round 1 và round 2 trên mọi clip bắt buộc.

| Lớp | Kiểu CVAT | Thuộc tính bắt buộc | Lý do chọn |
|---|---|---|---|
| `road_curb` | Polyline | _(không có)_ | Xuất hiện trong 9/9 clip; là ranh giới đường rõ nhất khi ban đêm hoặc thiếu sáng. |
| `lane` | Polyline | `position`, `style`, `color`, `kind` | Xuất hiện khi có ánh sáng đủ; nằm trong thang đo IAA (kappa cho style/color). |
| `traffic_light` | Rectangle | `color`, `type` | Có ở 5/9 clip; `color` là thuộc tính mutable đổi theo frame, bắt buộc đo flicker. |
| `traffic_sign` | Rectangle | `group` | Có ở 4/9 clip; biển báo VN hay bị che cành cây → cần quy tắc xử lý che. |
| `drivable` | Polygon | `area_type` | Phân vùng đường khi lane không rõ (đêm, hẻm); đo IoU giữa annotator. |

## 3. Năm quy tắc video

Khuôn: `[R-HAVE-NN] Khi <kịch bản>, thì <lớp/thuộc tính> phải <hành vi>, đạt <tiêu chí đo được>.`

**[R-HAVE-01] Giữ ID track qua vật che:**
Khi xe máy hoặc xe khác che một phần road_curb hay lane nhưng phần tử vẫn còn thấy trước và sau vật che liên tục, thì giữ nguyên track ID và chỉ vẽ polyline trên phần nhìn thấy; chỉ mở track mới khi không chắc là cùng phần tử (ghi vào edge-case log). Độ lệch polyline ≤ 20 px để ghép track, ≤ 5 px là đồng nhất tốt.

**[R-HAVE-02] Kết thúc và mở track:**
Khi phần tử ra khỏi khung hình hoàn toàn hoặc không nhìn thấy ≥ 2 frame liên tiếp, thì kết thúc track ở frame nhìn thấy cuối; mở track mới chỉ khi phần tử vào lại khung hoặc khi không thể ghép với track cũ. Không dùng một track cho hai đoạn gián đoạn.

**[R-HAVE-03] Đổi thuộc tính đèn đúng frame:**
Khi đèn tín hiệu chuyển màu thật (không phải do chói, rung hoặc phản quang), thì đổi `traffic_light.color` đúng tại frame thay đổi đầu tiên nhìn thấy được; không để màu nhảy qua lại giữa hai frame liền nhau (flicker). Flicker ≤ 2 lần đổi không thật trên mỗi track.

**[R-HAVE-04] Hình học polyline road_curb và lane:**
Khi vẽ road_curb hoặc lane, thì đặt polyline dọc tâm vạch hoặc mép đường nhìn thấy; không theo bóng, vết nước, mép lát gạch hoặc ánh đèn phản quang. Chỉ thêm điểm node khi hướng thực sự thay đổi. Độ lệch trung bình ≤ 5 px trên phần nhìn thấy.

**[R-HAVE-05] Vẽ drivable khi lane không rõ:**
Khi clip ban đêm hoặc hẻm không có vạch và lane không xác định được, thì vẽ polygon `drivable` bao toàn bộ vùng đường xe có thể đi; đặt `area_type=direct` cho đường chính, `area_type=alternative` cho nhánh rẽ hoặc lề. IoU ≥ 0,5 với annotator khác để ghép.

## 4. Vùng không gán

Bỏ qua hoàn toàn: chữ giờ/tốc độ/GPS in trên hình (HUD); nắp capo phía dưới; vết bẩn hoặc giọt nước trên kính; đèn chiếu sáng của chính xe quay; xe, người, xe đạp.

## 5. Ca chưa rõ (edge-case log ban đầu)

| # | Clip/Frame | Mô tả | Loại | Rule liên quan |
|---|---|---|---|---|
| 1 | clip_086/f8-14 | Xe máy che gần hết road_curb bên phải — không chắc có phải cùng mép đường không | B | R-HAVE-01 |
| 2 | clip_227/f1-20 | Đêm: ánh đèn xe làm road_curb trái trông như 2 đường — chỉ vẽ 1 hay 2 polyline? | B | R-HAVE-04 |
| 3 | clip_198/f10-18 | Chạng vạng: đèn tín hiệu mờ, không phân biệt rõ màu đỏ hay vàng ở frame 12-14 | C | R-HAVE-03 |
| 4 | clip_421/f5-10 | Lan can cầu có trông như road_curb không? Có nên gán không? | B | R-HAVE-04 |
| 5 | clip_174/f10-14 | Biển báo bị cành cây che 60% — có đủ điều kiện gán không? | B | R-HAVE-02 |
