# Guideline v0 · Nhóm … · Road v2.0 · Ngày …

> Tối đa một trang. Xuất PDF khi nộp (`guideline_v0.pdf`). Chỉ gán phần tử đường; không gán xe, người, người đi xe đạp hoặc lớp ngoài Road v2.0.

## 1. Bốn lớp cốt lõi

Dùng cùng bộ lớp cho round 1 và round 2 trên mọi clip bắt buộc. Nếu một lớp không xuất hiện trong một clip, không bắt buộc tạo nhãn rỗng.

| Lớp | Kiểu | Thuộc tính bắt buộc | Vì sao chọn (theo clip của nhóm) |
| Lớp | Kiểu CVAT | Thuộc tính bắt buộc | Lý do |
|---|---|---|---|
| lane | Polyline | `position`, `style`, `color`, `kind` | Là ranh giới luồng xe có thể quan sát ở nhiều frame; thuộc tính lane nằm trong thang đo IAA. |
| road_curb | Polyline | Không có thuộc tính | Giữ mép đường ổn định để phân biệt phần nền đường với vùng ngoài đường. |
| stop_line | Polyline | Không có thuộc tính | Đánh dấu vạch dừng có hình học mỏng, cần quy tắc che và kết thúc track nhất quán. |
| traffic_light | Rectangle | `color`, `type` | Đèn giao thông là lớp dễ đổi trạng thái theo frame; `color` là thuộc tính mutable bắt buộc. |

Bổ sung một trong ba lớp sau chỉ khi nó xuất hiện đủ rõ trong clip của nhóm: `crosswalk` (polygon), `road_arrow` (polygon, thuộc tính `direction`) hoặc `traffic_sign` (rectangle, thuộc tính `group`). Không dùng lớp xe/người.

## 2. Năm quy tắc video

Khuôn bắt buộc: `[R-<NHÓM>-<số>] Khi <kịch cảnh>, thì <lớp hoặc thuộc tính> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **[R-LANE-01] ID lane qua che:** Khi cùng một lane còn nhìn thấy trước và sau vật che, thì giữ nguyên track ID, ghi phần nhìn thấy bằng polyline và tiếp tục đến cuối frame clip; tạo track mới chỉ khi lane xuất hiện rời rạc ở đoạn không liên tiếp.  
   Ví dụ dương: `clip/frame __`. Ví dụ âm: `clip/frame __`. Nguồn: Road v2.0, `lane`.

2. **[R-CURB-02] Mép curbs và stop line:** Khi mép đường hoặc vạch dừng bị che, thì duy trì cùng hình dạng trên phần còn thấy và không tự kéo polyline qua vật che; lộ lại đoạn bị che khi vật che đi qua. Độ sai giữa polyline của hai annotator trên phần nhìn thấy phải ≤ 20 px để ghép, đạt ≤ 5 px là đồng nhất tốt.  
   Ví dụ dương: `clip/frame __`. Ví dụ âm: `clip/frame __`. Nguồn: Road v2.0, `road_curb` và `stop_line`.

3. **[R-TRK-03] Kết thúc và bắt đầu track:** Khi phần tử mất khỏi khung hình hoặc không còn thấy hai frame liên tiếp trở lên, thì kết thúc track ở frame nhìn thấy cuối; chỉ bắt đầu track mới khi phần tử xuất hiện lại sau khi đi khỏi khung hoặc khi không thể ghép với track cũ. Track split là hai track và không dùng một track ở những đoạn gián đoạn giả.  
   Ví dụ dương: `clip/frame __`. Ví dụ âm: `clip/frame __`. Nguồn: quy tắc video track.

4. **[R-LIGHT-01] Đổi màu đèn đúng frame:** Khi đèn chuyển trạng thái thật, thì đổi thuộc tính `traffic_light.color` tại frame thay đổi đầu tiên nhìn thấy được và giữ đúng trạng thái trên các frame liên tiếp; chỉ dùng `yellow` hoặc `off` theo trạng thái quan sát, không dùng `unknown` nếu trạng thái vẫn đọc được. Không đổi màu khi chỉ do sáng, chói hoặc rung video.  
   Ví dụ dương: `clip/frame __`. Ví dụ âm: `clip/frame __`. Nguồn: Road v2.0, thuộc tính mutable `traffic_light.color`.

5. **[R-MARK-01] Hình học lane và vạch:** Khi đường lane hoặc stop line nằm trong khung, thì vẽ polyline chạy dọc trung tâm lane hoặc giữa mép vạch nhìn thấy; không theo bản thảm, bóng, mép lát hoặc xe. Không thêm node ở những điểm cong không thay đổi hướng; sai độ lệch trung bình trên phần nhìn thấy ≤ 5 px để xem là hình học tốt.  
   Ví dụ dương: `clip/frame __`. Ví dụ âm: `clip/frame __`. Nguồn: quy tắc geometry của Road v2.0.

## 3. Ca chưa rõ

Ghi ít nhất 5 ca (ít nhất 3 ca nếu làm cá nhân) vào `edge_cases.csv`, mỗi ca có clip, frame và Rule ID. Phạm vi triage:

- **A - một người sai:** mỗi annotator xét lại bản export và Rule ID áp dụng.
- **B - quy tắc mơ hồ:** thêm một đề xuất CR; chỉ thay guideline v1 sau khi được duyệt.
- **C - khung hình quá khó:** ghi rõ frame khó đọc và không đoán; đề xuất CR chỉ khi B hoặc C có thể làm rõ quy tắc.
