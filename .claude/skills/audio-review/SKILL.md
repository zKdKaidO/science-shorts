---
name: audio-review
description: Kiểm tra bản phối, phát âm song ngữ, cue phụ đề, giấy phép, ducking, loudness và true peak sau AAC trước khi duyệt âm thanh video khoa học.
---

# Soát từ WAV đến MP4

1. Xác định project dùng âm cũ hay v2. So cùng đoạn, cùng FPS, cùng mức phát. Lưu bản tham chiếu. Với v2 mở `am_thanh_v2.json`, nếu cần dựng riêng với `xuat_stem=True`. Nghe giọng trần, thêm từng lớp rồi nghe mix. Nếu không có công cụ nghe, nói rõ AI chỉ kiểm số liệu. Ghi rõ nếu chưa thể kiểm độ tự nhiên, không thêm cổng duyệt.
2. So chữ hiển thị với kịch bản, `loi_doc.json` và video. Tên trên hình phải giữ nguyên, không có phiên âm, ngoặc hay thuộc tính. Kiểm `moc_loi.json` trùng SHA-256 WAV, không dùng hàng `thap`. So miệng câu, tên, số, âm cuối và chữ đầu câu sau. Thay audio thì căn lại hoặc dùng ánh xạ của nhip_doc. Không sửa hash để ép nhận. Ưu tiên tên gốc C. Khi phải thử cách đọc khác, so ở cùng âm lượng, chú ý độ cao, màu giọng, phụ âm cuối, ngắt hơi và tiếng nối hai biên.
3. Với từng cảnh báo tìm cue, đỉnh và từ kề bên. Xem `giong_dbfs`, `sfx_dbfs`, `loi_ms`, `chenh_khi_noi_db`. Mức giọng dưới −60 dBFS gợi ý khoảng lặng, −60 đến −40 có thể là lời nhỏ hoặc hơi thở. Trong đoạn có lời từ −40 trở lên, SFX cách giọng dưới 3 dB cần ưu tiên nghe lại. Cửa sổ đỉnh đo tổng bus nên hai cue gần nhau có thể cùng đỉnh. Đừng tắt cảnh báo để đạt kiểm thử. Thử hạ SFX 2–3 dB hoặc dời khỏi phụ âm, nghe lại cả đoạn trước và sau.
4. Kiểm nhạc tự tạo hoặc bài có nguồn, ambience, 165 SFX trong danh mục gốc và âm tổng hợp theo lựa chọn thực tế. Xem `DA_DUNG`, `giay_phep.csv`, credit trong `title.txt` và giới hạn nền tảng. Đánh dấu bài thiếu, lặp gắt, duck bơm nhịp, nhạc lấn giọng nhỏ hoặc đoạn giải thích cần yên. Không áp một mood hay số lượng âm cho mọi video.
5. So mục tiêu riêng của dự án với LUFS-I và true peak. V2 mặc định nhắm −14 LUFS, trần PCM −2 dBTP. Giải mã thành phẩm, kiểm lại vì AAC có thể nâng đỉnh. Nếu có clipping hoặc dư địa quá nhỏ, giảm trần master rồi encode lại. So thời lượng hai stream và ranh giới khung.

~~~powershell
ffprobe -v error -show_streams -of json test.mp4
ffmpeg -hide_banner -i test.mp4 -map 0:a:0 -af ebur128=peak=true -f null -
~~~

Báo cáo thời điểm, câu, mức đo, nguyên nhân có thể, thay đổi đã thử và điểm còn phải nghe trên tai nghe lẫn loa điện thoại. Phân biệt cảnh báo cần nghe với lỗi chặn như sai WAV, thiếu tài nguyên bắt buộc, mất âm, sai tên hoặc vượt trần. Xem [API](../../../docs/api/API_REFERENCE.md).

