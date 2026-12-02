# data/

Thư mục này **không chứa clip**. `.gitignore` chặn mọi file trong `data/` (trừ file này) và mọi file video.

## Clip của buổi lab

- Coach phát clip đã làm mờ và đã cắt (10 s, 5 fps, 1280 px ngang, không âm thanh) bằng USB / ổ chung, đồng thời tải lên CVAT. Học viên **không tự tải** bộ dữ liệu gốc.
- Mỗi nhóm: 1 overlap clip (50 frame, mọi annotator gán độc lập) + 6 clip riêng; 2 clip stretch tùy chọn, không tính điểm.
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
