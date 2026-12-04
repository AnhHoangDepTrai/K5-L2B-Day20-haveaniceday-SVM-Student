# Guideline v1 · Nhóm HAVEANICEDAY · Road v2.0 · Ngày 04/12/2024

> Áp dụng CR-HAVE-03 đã được duyệt. Xuất PDF khi nộp (`guideline_v1.pdf`). Chỉ gán phần tử đường; không gán xe, người, người đi xe đạp hoặc lớp ngoài Road v2.0.

## 1. Bốn lớp cốt lõi

Dùng cùng bộ lớp cho round 1 và round 2 trên mọi clip bắt buộc. Nếu một lớp không xuất hiện trong một clip, không bắt buộc tạo nhãn rỗng.

| Lớp | Kiểu CVAT | Thuộc tính bắt buộc | Lý do |
|---|---|---|---|
| lane | Polyline | `position`, `style`, `color`, `kind` | Là ranh giới luồng xe có thể quan sát ở nhiều frame; thuộc tính lane nằm trong thang đo IAA (kappa cho style và color). |
| traffic_light | Rectangle | `color`, `type` | Đèn giao thông là lớp dễ đổi trạng thái theo frame; `color` là thuộc tính mutable bắt buộc và nằm trong thang đo kappa/α. |
| traffic_sign | Rectangle | `group` | Biển báo xuất hiện nhiều trong clip thành phố; thuộc tính `group` nằm trong thang đo kappa/α để kiểm đồng thuận phân loại. |
| drivable | Polygon | `area_type` | Phân vùng đường có thể đi để xác định phạm vi lái xe; thuộc tính `area_type` phân biệt khu vực chính (direct) và phụ (alternative). |
| crosswalk | Polygon | Không có thuộc tính | Vạch sang đường là phần tử quan trọng để xác định vị trí người đi bộ; hình học polygon giúp đo IoU. |

## 2. Năm quy tắc video

Khuôn bắt buộc: `[R-<NHÓM>-<số>] Khi <kịch cảnh>, thì <lớp hoặc thuộc tính> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **[R-HAVE-01] ID lane qua che:** Khi cùng một lane còn nhìn thấy trước và sau vật che, thì giữ nguyên track ID, ghi phần nhìn thấy bằng polyline và tiếp tục đến cuối frame clip; tạo track mới chỉ khi lane xuất hiện rời rạc ở đoạn không liên tiếp. Độ lệch trung bình ≤ 20 px để ghép track, đạt ≤ 5 px là đồng nhất tốt.  
   Ví dụ dương: `clip_086/frame 10-15`. Ví dụ âm: `clip_086/frame 20`. Nguồn: Road v2.0, `lane`.

2. **[R-HAVE-02] Kết thúc và bắt đầu track (v1):** Khi phần tử mất khỏi khung hình hoặc không còn thấy hai frame liên tiếp trở lên, thì kết thúc track ở frame nhìn thấy cuối; chỉ bắt đầu track mới khi phần tử xuất hiện lại sau khi đi khỏi khung hoặc khi không thể ghép với track cũ. **Khi lane mờ dần tới mức không phân biệt được trong 2 frame liên tiếp, kết thúc track ở frame rõ cuối cùng và ghi note.** Track split là hai track và không dùng một track ở những đoạn gián đoạn giả.  
   Ví dụ dương: `clip_086/frame 25,30-32`. Ví dụ âm: `clip_086/frame 30`. Nguồn: quy tắc video track + CR-HAVE-03.

3. **[R-HAVE-03] Đổi màu đèn đúng frame:** Khi đèn chuyển trạng thái thật, thì đổi thuộc tính `traffic_light.color` tại frame thay đổi đầu tiên nhìn thấy được và giữ đúng trạng thái trên các frame liên tiếp; chỉ dùng `yellow` hoặc `off` theo trạng thái quan sát, không dùng `unknown` nếu trạng thái vẫn đọc được. Không đổi màu khi chỉ do sáng, chói hoặc rung video. Flicker ≤ 2 lần đổi không thật trên mỗi track.  
   Ví dụ dương: `clip_086/frame 8-12`. Ví dụ âm: `clip_086/frame 18`. Nguồn: Road v2.0, thuộc tính mutable `traffic_light.color`.

4. **[R-HAVE-04] Hình học lane:** Khi đường lane nằm trong khung, thì vẽ polyline chạy dọc trung tâm lane nhìn thấy; không theo bản thảm, bóng, mép lát hoặc xe. Không thêm node ở những điểm cong không thay đổi hướng; sai độ lệch trung bình trên phần nhìn thấy ≤ 5 px để xem là hình học tốt, và ≤ 20 px để ghép track giữa các annotator.  
   Ví dụ dương: `clip_086/frame 5`. Ví dụ âm: `clip_086/frame 22`. Nguồn: quy tắc geometry của Road v2.0.

5. **[R-HAVE-05] Phân vùng drivable area:** Khi vẽ polygon `drivable`, thì bao phủ toàn bộ vùng đường xe có thể đi được nhìn thấy trong frame, đặt `area_type=direct` cho phần đường chính và `area_type=alternative` cho các nhánh rẽ, lề hoặc khu vực phụ. Polygon phải đóng kín, không chồng lấn không hợp lý và IoU ≥ 0.5 với annotator khác để ghép.  
   Ví dụ dương: `clip_086/frame 7`. Ví dụ âm: `clip_086/frame 28`. Nguồn: Road v2.0, `drivable`.

## 3. Ca chưa rõ

Ghi ít nhất 5 ca vào `edge_cases.csv`, mỗi ca có clip, frame và Rule ID. Phạm vi triage:

- **A - một người sai:** mỗi annotator xét lại bản export và Rule ID áp dụng.
- **B - quy tắc mơ hồ:** thêm một đề xuất CR; chỉ thay guideline v1 sau khi được duyệt.
- **C - khung hình quá khó:** ghi rõ frame khó đọc và không đoán; đề xuất CR chỉ khi B hoặc C có thể làm rõ quy tắc.
