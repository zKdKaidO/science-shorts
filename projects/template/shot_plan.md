# Shot plan · điền sau duyệt kịch bản, trước code

Sao khối sau cho mỗi cảnh. Nếu có chuyển góc, ghi mốc u theo giây animation và đối chiếu mốc giọng khi đã có. Dùng dấu — cho mục không cần. Claude tự lập và cập nhật, không cần lượt duyệt riêng.

## Khung NN · thời gian · kết luận khi tắt tiếng

| Mục | Quyết định |
|---|---|
| Lời thoại đã duyệt | Trích đúng câu hoặc đoạn |
| Ý khoa học | Đại lượng, đơn vị, bất biến, nguồn, giản lược |
| Chủ thể và phong cách | Chi tiết cần nhận ra |
| Tư liệu thực tế | Giúp hiểu gì, cần tìm gì, nguồn hoặc kết quả tìm kiếm. Ghi — nếu không cần |
| Quyết định sử dụng | Ảnh / footage / 2D / 2.5D / 3D / hybrid, lý do chọn, tư liệu đúng sự kiện hay minh họa |
| Bảng màu | Nền, chủ thể, điểm nhấn, ý nghĩa |
| Bố cục | Lớp xa → gần, khoảng trống phụ đề và giao diện |
| Chuyển động | Biến dẫn động, neo, cực trị, điểm đổi pha |
| Camera | Cỡ cảnh, hướng, đứng yên hoặc chuyển |
| Tài nguyên | File, thời gian hiện, quyền dùng, bằng chứng và dòng ghi công theo [CREDIT.txt](assets/CREDIT.txt) |
| Công thức hoặc sơ đồ | Chuỗi MathText, hộp, ký hiệu, thời gian đọc |
| Sau render | Mốc cần xem, lỗi phải loại trừ, đường dẫn ảnh |

### Âm thanh và đồng bộ

| Mục | Quyết định theo từng khung |
|---|---|
| Lời và chữ | Tên gốc, cụm phụ đề, cách đọc cần nghe lại. C là mặc định |
| Nền | Mood, bài có quyền hoặc nhạc tự tạo, khoảng nghỉ, ambience hoặc tắt |
| Cue | Từ hoặc sự kiện hình, lý do, âm, mức, đỉnh, đuôi và duck |
| Sau khi căn | SHA WAV, độ tin cậy, giây lời, giây hoạt hình, CUES, mốc cuối |
| Nghe thử | Điểm che lời, tên riêng, nhịp cắt, LUFS và đỉnh sau AAC |

Chọn CHU_DE và lớp âm ở video.py theo kế hoạch. Đặt MOOD cho nhạc tự tạo hoặc cấu hình NHAC cho thư viện. Điền AMBIENCE, CUE_AM và CHUYEN_KHUNG nếu có ích. Mẫu khởi đầu với giọng ban_B và nền tắt. Tùy cảnh dùng vector_layer, Mesh3D, tu_lieu hoặc draw_formula. Bỏ các ví dụ khi thay cảnh.

### Checklist trước giao

- [ ] So hiển thị với lời đã duyệt, không đọc metadata. Sửa mọi cụm quá dài trong CHIA_CUM. Kiểm CUES bằng timeline.scene_time trên row thật. So với WAV ở chỗ ngắt câu dài, xem moc_sua.json trong hợp đồng âm thanh nếu có sai lệch.
- [ ] Nghe đoạn ghép, đuôi hiệu ứng và chuyển cảnh. Xem am_thanh_v2.json, kiểm AAC sau encode. Không đặt số cue cố định.

- [ ] Đúng nội dung, chiều, đơn vị và thứ tự pha cả khi tua ngược.
- [ ] Đã xem 15/45/75/97%, cực trị và khung sát chuyển cảnh. Ghi mốc, lỗi, cách sửa và ảnh kiểm lại.
- [ ] Xem ngang 100% và thu nhỏ như điện thoại. Chữ chính trong (84,230)–(996,1490), chừa cột nút phải, đáy và phụ đề. Không đè nhãn lên chủ thể.
- [ ] Mỗi khung tối đa một công thức. Đủ tương phản, đủ thời gian đọc và không bị cắt.
- [ ] Nếu có ảnh hoặc clip thật, đã đối chiếu đúng sự kiện hoặc ghi rõ minh họa. Crop, tốc độ và lớp phủ giữ đúng nội dung. Nguồn rõ suốt lúc hiện, ghi công đủ theo giấy phép trong `assets/CREDIT.txt` và `title.txt`.
- [ ] Chạy preflight đúng phạm vi và xem lại MP4 cuối trước khi giao. Ghi rõ phần chưa kiểm.
