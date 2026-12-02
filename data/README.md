# data/

Thư mục này **không chứa clip**. `.gitignore` chặn mọi file trong `data/` (trừ file này) và mọi file video.

## Clip của buổi lab

- Coach upload **pool clip** đã làm mờ và đã cắt (10 s, 5 fps, 1280 px ngang, không âm thanh) lên thư mục chung của lớp **trước buổi**. Học viên tải cả pool về `data/clips/` để buổi lab không phụ thuộc mạng. Học viên **không tự tải** bộ dữ liệu gốc.
- Pool có nhiều clip hơn số mỗi nhóm cần. Clip nào được chấm chỉ biết **khi coach công bố session code đầu buổi**:

  ```bash
  python3 -m svmlab.session assign --team N03 --code <SESSION_CODE> --pool data/clips --out submission/session.md
  ```

  Lệnh in 1 overlap clip (cả lớp chung một clip) + 6 clip riêng + 2 clip stretch (tùy chọn, không tính điểm) cho nhóm. Gán trước ở nhà không có lợi vì chưa biết clip nào được chấm: muốn gán trước thì phải gán cả pool. Coach nên upload pool **ít nhất gấp 3 lần** số clip mỗi nhóm cần (≥ 27 clip), vì pool càng nhỏ thì việc gán trước càng dễ. Coach còn kiểm giờ tạo task CVAT trong file export (`verify --after`). Giờ này nằm trong file XML nên sửa được, vì vậy chỉ bắt được lỗi vô ý, không phải bằng chứng chắc chắn. Rào chính vẫn là kích thước pool và IAA trên overlap clip.
- Tải clip được phân lên CVAT, đặt tên task chứa đúng tên clip (vd. `clip_07`), để coach đối chiếu file export với bảng phân clip.
- Ghi nguồn và giấy phép từng clip vào `templates/clip_metadata.csv` và slide.

| Nguồn | Giấy phép / điều khoản | Ghi chú |
|---|---|---|
| aap9002/UK-Road-DashCam (Hugging Face) | MIT | Dashcam 1080p, mỗi file ≈ 3 phút |
| qutegocentric/Australian_Roads_Dashcam_Driving (Hugging Face) | CC BY-NC 4.0 (phi thương mại, ghi nguồn) | Chỉ thư mục Normal |
| BDD100K video | Điều khoản của Berkeley DeepDrive, cần đăng ký | Tùy chọn, coach tải |
| Dashcam Việt Nam | Ghi giấy phép cụ thể từng clip | Ưu tiên nếu có |

## Dữ liệu cá nhân

Clip dashcam có thể chứa khuôn mặt, biển số, giọng nói. Hình ảnh cá nhân và biển số xe là dữ liệu cá nhân theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (cùng hiệu lực từ 01/01/2026). Lab áp dụng tối thiểu hóa dữ liệu: coach làm mờ khuôn mặt, biển số và bỏ âm thanh **trước khi** phát clip. Nếu bạn thấy frame còn sót khuôn mặt hoặc biển số rõ, báo coach, không chụp màn hình, không chia sẻ ra ngoài lớp.

> Căn cứ pháp lý ở trên do người thiết kế lab xác nhận trong tài liệu coach; repo này chỉ tóm tắt, không phải tư vấn pháp lý.

## Dữ liệu tổng hợp

`make synthetic` (hoặc `python3 -m svmlab.synthetic --out data/synthetic`) sinh một clip giả 50 frame có đáp án biết trước để thử script. Đây không phải kết quả đo trên người thật.
