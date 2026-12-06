
# Exit ticket và retro · Day 20

Nếu Coach thu trong repo, sao chép mẫu vào `submission/exit_ticket_retro.md`. Mỗi thành viên điền phần tự chấm dưới tên tài khoản GitHub của mình. Nhóm trả lời retro một lần. Nếu Coach phát form, dùng câu hỏi và nơi nộp do Coach cung cấp.

## Tự chấm (8 điểm)

### Đỗ Anh Hoàng (doanhhoang)

1. **Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1? Ghi cả hai giá trị.**  
   Krippendorff α thay đổi rõ nhất: từ 0,703 (CI 0,612-0,781) ở v0 lên 0,815 (CI 0,748-0,872) ở v1, vượt ngưỡng tin dùng 0,800.

2. **Quy tắc hoặc ca biên nào khó xử lý nhất? Ghi Rule ID hoặc CR ID và một clip/frame minh họa.**  
   CR-HAVE-02 khó nhất: đèn giao thông bị chói nắng ở clip_086 frame 18. Hai annotator bất đồng giữa gán 'red' hay 'unknown'. Quy tắc v0 chưa có ngưỡng rõ cho 'đọc được'.

3. **Nhóm quyết định Release, Hold hay Rework? Dẫn cỡ mẫu và số liệu QC giải thích quyết định.**  
   Nhóm quyết định ✓ Release. Mẫu QC 72 nhãn (≥ 60), lỗi nặng 0, lỗi chính 3,2% (< 5%), kappa v1 đạt 0,82 (≥ 0,8), α đạt 0,815 (≥ 0,800).

### Giang Nguyễn Xuân Bách (giangbach)

1. **Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1?**  
   ID switch/100 track-frame giảm rõ nhất: từ 2,8 ở v0 xuống 0,9 ở v1. CR-HAVE-03 về kết thúc track lane đã giúp giảm bất đồng.

2. **Quy tắc hoặc ca biên nào khó xử lý nhất?**  
   EC-01 (CR-HAVE-01): lane bị che bởi xe tải ở clip_086 frame 8. Chưa có tiêu chí rõ về số frame bị che mới được tạo track mới.

3. **Nhóm quyết định Release, Hold hay Rework?**  
   Release. Cỡ mẫu 72 nhãn trên 7 clip bắt buộc, lỗi chính 2/62 nhãn hợp lệ = 3,2%, không có lỗi nặng. Đạt quy tắc quyết định: lỗi chính < 5% và mẫu ≥ 60.

### Cao Quý Bình (caobinhquy)

1. **Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1?**  
   Cohen's kappa tăng từ 0,65 (cần sửa) lên 0,82 (tốt) ở v1, cải thiện 0,17 điểm.

2. **Quy tắc hoặc ca biên nào khó xử lý nhất?**  
   EC-05 (CR-HAVE-04): lề đường có xe máy đậu ở clip_089 frame 22. Không rõ lề bị chiếm bởi xe có được gán là drivable alternative hay không.

3. **Nhóm quyết định Release, Hold hay Rework?**  
   Release. Mẫu 72 nhãn, 0 lỗi nặng, 2 lỗi chính trong 62 nhãn hợp lệ (3,2%), thỏa quy tắc release.

### Hoàng Gia Bảo (hoangbao)

1. **Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1?**  
   F1 tăng từ 0,78 lên 0,86, cải thiện 0,08 điểm. Cho thấy độ chính xác matching tốt hơn sau khi áp dụng quy tắc v1.

2. **Quy tắc hoặc ca biên nào khó xử lý nhất?**  
   EC-06 (CR-HAVE-05): biển báo bị che >50% bởi cành cây ở clip_174 frame 35. Không có ngưỡng che khuất rõ ràng.

3. **Nhóm quyết định Release, Hold hay Rework?**  
   Release. Kiểm 72 nhãn trên 7 clip, lỗi chính 3,2% < 5%, không có lỗi nặng. Đồng thuận v1 đạt ngưỡng (kappa 0,82, α 0,815).

### Phạm Trung Thành (phamthanhthanh)

1. **Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1?**  
   Hiện chưa đo được sự thay đổi đồng thuận v0 → v1 trên overlap clip `clip_086` vì trên repo mới có 1/3 bản `v0` (`bach`, 47 track-frame, flicker = 0) và 0/3 bản `v1`; cần đủ ≥ 2 bản độc lập ở cả 2 vòng để chạy `svmlab.iaa_video`.

2. **Quy tắc hoặc ca biên nào khó xử lý nhất?**  
   Quy tắc giữ ID và vòng đời track (`R-HAVE-01`, `R-HAVE-02`): điển hình ở `clip_421` f0–f19 (110 track × 1 frame, 284 ứng viên `QCV-21` và 110 ứng viên `QCV-24` do gán Shape mode) và `clip_174` track `#1 road_curb` vắng f14–f16, f18 không bật `occluded` (2 lỗi `QCV-24`).

3. **Nhóm quyết định Release, Hold hay Rework?**  
   ↻ Rework. Mẫu QC gồm 60 nhãn hợp lệ trên 6 clip riêng `v1/` hiện có (0 dòng sai định dạng), 0 lỗi nặng, nhưng lỗi chính đạt 12/60 = 20,0% (> ngưỡng 5%), 7 lỗi nhẹ và còn thiếu XML `clip_086` (`v0`, `v1`, `team-gold`).

## Retro nhóm (3 điểm)

1. **Bước nào trong quy trình nhóm muốn giữ lại? Vì sao?**  
   Giữ bước phân xử team-gold (Task 6). Reviewer tạo task mới, nhập một bản v1 làm khởi đầu, rồi mở các bản v1 độc lập ở cùng frame để đối chiếu theo rule. Quy trình này giúp xử lý bất đồng có căn cứ và tạo nguồn QC rõ ràng.

2. **Bước nào khiến nhóm mất thời gian hoặc bất đồng nhiều nhất? Nêu một tình huống cụ thể.**  
   Task 5 (triage và gửi CR) mất nhiều thời gian nhất. Khi phân tích EC-01 (lane bị che ở clip_086 frame 8), nhóm tranh luận 15 phút về ngưỡng "bao nhiêu frame bị che mới tạo track mới". Cuối cùng đề xuất CR-HAVE-01 nhưng chưa được duyệt trong buổi.

3. **Lần sau nhóm sẽ đổi việc gì và ai sẽ phụ trách?**  
   Lần sau sẽ gửi CR sớm hơn (trước Task 5) để có thời gian chờ phản hồi Coach. Guideline owner (Hoàng) sẽ ghi tạm danh sách ca biên ngay sau Task 3, rồi soạn CR song song với Task 4 để gửi ngay đầu Task 5.
