# Báo cáo đồng thuận (IAA) · v0 và v1 · Nhóm HAVEANICEDAY

- Overlap clip theo `submission/session.md`: `clip_086`
- Trạng thái đầu vào thực tế tại thời điểm tổng hợp (`2026-12-05`):
  - `submission/cvat_export/v0/`: mới có **1/3** bản xuất độc lập (`HAVEANICEDAY_clip_086_bach.xml`, 20 frame, 3 track, 47 track-frame, 2 lớp `lane` và `road_curb`); **chưa có** bản của `binh` và `bao`.
  - `submission/cvat_export/v1/`: **0/3** bản xuất độc lập của `clip_086` (`bach`, `binh`, `bao`) và **0/1** bản `team-gold`.

## IAA v0

Chưa thể tính F1 theo cặp, độ lệch polyline, Cohen's kappa, Krippendorff α (CI 95%, seed 20) và ID switch cho `v0` vì `svmlab.iaa_video` yêu cầu tối thiểu **2 bản xuất độc lập** trên cùng `clip_086` (hiện chỉ có **1 bản** của `bach`).

| Chỉ số | Giá trị đo được (v0) | Lý do chưa đo được / Ghi chú |
|---|---|---|
| F1 theo lớp & micro F1 | — | Mới có 1/3 bản độc lập (`bach`), cần ≥ 2 annotator để ghép cặp. |
| Độ lệch polyline (px) | — | Mới có 1/3 bản độc lập (`bach`). |
| Cohen's kappa (`traffic_light.color`, `lane.style`, `lane.color`, `traffic_sign.group`) | — | Mới có 1/3 bản độc lập (`bach`); ngoài ra `clip_086_bach.xml` không có `traffic_light` hay `traffic_sign`. |
| Krippendorff α (CI 95%, seed 20) | — | Cần ≥ 2 annotator có đơn vị khớp nhau trên cùng `(phần tử, frame)`. |
| ID switch & IDsw/100 track-frame | — | Cần ≥ 2 annotator để so khớp track qua thời gian. |
| Flicker (`bach`) | **0** trên 47 track-frame | Bản `bach` chỉ có `lane` và `road_curb` (không có thuộc tính mutable `traffic_light.color`). |

Kiểm tra tự động `svmlab.check_tracks` trên bản `v0/HAVEANICEDAY_clip_086_bach.xml`:
- `0` ứng viên `QCV-21` (ID), `0` ứng viên `QCV-22` (flicker), `0` ứng viên `QCV-24` (vòng đời), **`24` ứng viên `QCV-23`** (polyline nhảy > 10 px giữa frame liền kề, gồm `#0 road_curb` f1–f10 lệch 11,3–20,3 px và không chồng nhau ở f8→f9).

### Tệp đầu vào (SHA-256)

- `HAVEANICEDAY_clip_086_bach.xml` · `4a9b3d40ff08760012158fc3edc9d4e0296171e79cd2ee850026749149d38d6f`

## IAA v1

Chưa thể chạy `svmlab.iaa_video ... --v1 ...` vì chưa có bản xuất `v1/` độc lập nào của `clip_086` (`bach`, `binh`, `bao`) trên repo. Ngay khi nhóm bổ sung ≥ 2 bản độc lập `v0/` và đúng cùng tập bí danh ở `v1/`, sẽ chạy lại lệnh hai vòng để sinh bảng số liệu đầy đủ và SHA-256 tự động.

## Phân tích bất đồng

Hiện ghi nhận **0 ca bất đồng liên-annotator** đo trực tiếp được trên `clip_086` do mới có 1 bản `v0` (`bach`). Thay vào đó, rà soát chất lượng trực tiếp trên 7 XML hiện có bằng `svmlab.check_tracks` cho thấy **3 vấn đề kỹ thuật nổi bật** cần xử lý trước khi chốt v1:

1. **`clip_086` (`v0/HAVEANICEDAY_clip_086_bach.xml`, f8–f10):** Track `#0 road_curb` xuất hiện 24 ứng viên `QCV-23` (lệch 11,3–20,3 px, đặc biệt f8→f9 hai polyline gần như không chồng nhau), cần đối chiếu cùng `R-HAVE-04` khi có thêm bản của `binh`/`bao`.
2. **`clip_421` (`v1/HAVEANICEDAY_clip_421_binh.xml`, f0–f19):** Gán theo từng frame rời (Shape mode) tạo 110 track × 1 frame (284 ứng viên `QCV-21` + 110 ứng viên `QCV-24`), vi phạm `R-HAVE-01` và `R-HAVE-02`.
3. **`clip_174` (`v1/HAVEANICEDAY_clip_174_bao.xml`, f14–f19):** Track `#1 road_curb` vắng f14–f16 và f18 rồi quay lại mà không bật `occluded` (2 ứng viên `QCV-24` mức `chính`), vi phạm `R-HAVE-02`.
