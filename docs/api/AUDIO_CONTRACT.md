# Hợp đồng âm thanh v2

## Bật riêng cho project

Chỉ `AM_THANH` dạng dict với `phien_ban=2` trong `video.py` chọn đường mới. Bỏ cấu hình để dùng lại đường cũ. `examples/audio_v2/am_thanh_v2.py` là ví dụ độc lập, không tự import. Với v2, `SFX` cũ và hiệu ứng tự động mặc định tắt. `sfx.giu_sfx_cu` cho phép trộn thêm cue cũ. `sfx.tu_dong` còn phụ thuộc `TU_DONG_AM`. `NHAC` cũ không điều khiển v2. `--no-sfx` tắt cả ba lớp nền, giữ xử lý giọng và master.

~~~python
AM_THANH = {
    "phien_ban": 2, "giong": "ban_B", "nhac": {"mood": "khong_gian"},
    "ambience": "khong_gian",
    "sfx": {"cue": [{"khung": 1, "t_hh": 1.0, "am": "glass_ping",
                     "muc": -29, "ly_do": "thẻ chữ"}]},
}
~~~

Âm thanh nội bộ stereo float32 ở 48 kHz. Dựng cả timeline, duck từng lớp theo voice, fade cuối rồi master trước khi chia WAV. Mỗi khung nhận `frames * 48000 // FPS` mẫu mỗi kênh. `join` tạo AAC liên tục. Báo cáo `build/am_thanh_v2.json` gồm ranh giới mẫu, mức tổng, mức tương đối, thông tin limiter và cảnh báo. `xuat_stem=True` ghi thêm các WAV sau duck, trước fade cuối và master. Stem WAV bị giới hạn biên độ khi ghi.

Giọng mặc định `ban_B`. `tu_nhien` lọc nhẹ, `None` chỉ đặt mức. Đích giọng −16 LUFS. Master mặc định nhắm −14 LUFS và trần −2 dBTP, có dự phòng limiter 0,2 dB. Kiểm lại sau mã hóa. `master=None` vẫn có bảo vệ đỉnh mẫu. LUFS, dBTP và RMS dBFS là các phép đo khác nhau. Chênh lớp trong báo cáo tính theo LU so với giọng, không diễn giải giá trị này khi thiếu lời.

## Lời đọc

Khuôn mới dùng phương pháp C, tên tiếng Anh và tốc độ gốc trước. Dòng `@nguyen_ban` trong từ điển project bỏ các phiên âm kế thừa có khóa chữ Latin ASCII, gồm cả từ viết tắt và tên có khoảng trắng, dấu chấm, nháy đơn hay gạch nối. Các dòng project vẫn có ưu tiên cao hơn. Giữ ngoại lệ cần thiết cho ký hiệu và tiếng Việt. Tên có dấu hoặc ký tự đặc biệt trùng từ điển cũ có thể được nhóm rõ bằng `{Tên gốc|Tên gốc|ngon_ngu=en}`. Chỉ phiên âm khi đọc sai. Project cũ không có chỉ thị giữ cách chuẩn hóa trước đây.


1. Thứ tự ưu tiên từ thấp tới cao là `pronunciation.txt` gốc, `projects/video_<ten>/pronunciation.txt` rồi lệnh trong dòng `**Voice:**` dưới `### Khung NN`. Khớp nguyên từ, phân biệt hoa thường. Từ điển chọn cụm dài trước. Mỗi override thay toàn bộ mục. Ví dụ `James Webb = Giêm Uép | toc=1.06 | loai=ten_rieng | ngon_ngu=en` và `{James Webb|James Webb|ngon_ngu=en}`. `loai`, `ngon_ngu` là mô tả. `toc` mặc định 1, tối đa 1,10. Không chuyển metadata sang TTS. Lệnh hỏng gây lỗi.
2. `sinh_voice.py` ghi `voice/loi_doc.json` và `van_ban_da_doc.txt`. File JSON có `phien_ban=2`, `bat_moc`, `khung["01"]` với `hien_thi`, `tts`, `cum`, `nhom` (chữ hiển thị và token đọc), `tach_ok`, `nguon`. Chỉ gắn `key` và SHA-256 `wav` với bản AI có cache trùng cả chữ, cấu hình engine và bytes. Các bản khác mang `chua_xac_minh`. Giữ nguyên cơ chế chọn giọng thu của công cụ cũ. Đừng dùng `--force` để sửa alignment.
3. `moc_phu_de.py` tiếp tục ghi `moc_chu.json` dạng cũ. Dùng `--loi-v2` khi gọi **sinh_voice** để chọn căn v2 nếu chưa có đánh dấu. Lệnh trong ngoặc, từ điển project, metadata mở rộng đang dùng hoặc `moc_loi.json` có sẵn cũng bật căn v2. Chỉ khung xác minh được WAV có hàng căn trong `moc_loi.json`. Hai tệp metadata phải đi cùng WAV. Thay chữ hoặc thay WAV thì căn lại.
4. So token đã chuẩn hóa với Whisper theo thứ tự. Mỗi nhóm có thể chứa nhiều âm tiết hoặc nhiều chữ hiển thị. Chỉ nhận nhóm khớp liên tục, xác suất từng từ ≥0,75, biên tăng và nằm trong WAV. Ghi một khoảng chung cho cả nhóm. `thap` liệt kê chỉ số thiếu tin cậy, `tin_cay` đánh giá cả khung. Khi thiếu neo hoặc thừa lời, bỏ CUES tự động của khung và dùng thời gian hoạt hình gốc co theo thời lượng. Cue `tu` thiếu neo phải sửa sang mốc hình hoặc xác minh lại. Không nội suy từ không nghe rõ. SHA sai gây lỗi. Không trộn mốc cũ vào các khung chưa xác minh của project v2. Khi chưa bật v2 và không có `moc_loi.json` thì vẫn dùng `moc_chu.json`.
5. Phụ đề và scene dùng `hien_thi`. `cues_tu_moc` kiểm ký hiệu và phiên âm khai báo trên các cụm được truyền vào. Thẻ chữ vẽ thủ công ngoài API vẫn cần xem trực tiếp.

### Khoảng nghỉ giữa câu

Whisper có thể gộp khoảng lặng vào đầu từ ngay cả khi nhận đúng chữ. Nếu đã xác định chính xác điểm vào trên waveform, đặt `voice/moc_sua.json` dạng `{"01":{"wav":"<SHA-256 WAV>","dau":[{"i":4,"tu":"điểm","t":1.2}]}}` rồi chạy lại moc_phu_de. Chỉ số từ ASR đếm từ 0. Chỉ thu ngắn đầu từ trong chính khoảng ASR, không nâng độ tin cậy, không sửa WAV. Cả moc_chu và moc_loi dùng biên đã đo. Không chép con số ví dụ sang file khác. Khi WAV thay đổi, lưu riêng mốc sửa cũ và đo lại trước khi dùng.

## Tăng tốc có kiểm soát

Mặc định không kéo giọng. Chỉ chạy trên bản làm việc sau khi duyệt WAV gốc và từng biên. Dùng Python render có SciPy và FFmpeg có rubberband. WAV AI mono PCM16 48 kHz. Tệp duyệt JSON dạng `{"wav":"<sha256 gốc>","bien":{"0":[297600,331200]}}`. Khóa là chỉ số từ 0 trong `cum`, giá trị là mẫu đầu và mẫu ngay sau đoạn. Phải có đúng các cụm `toc>1`. Các số minh họa thuộc preview A, không dùng cho câu khác.

~~~powershell
python tools/nhip_doc.py projects/video_ten/voice 1 duyet.json
~~~

Cần mốc cao, đoạn ≥250 ms bao trùm nhóm và không chạm từ bên cạnh, hai phía mỗi biên yên trong 60 ms, đỉnh dưới hoặc bằng −40 dBFS. Xử lý cục bộ với `pitch=1:formant=preserved` và nối tuyến tính 15 ms. Giây trong đoạn đổi theo tỷ lệ số mẫu thật, sau đoạn trừ tổng phần đã rút. Cập nhật cả hai bộ mốc, SHA của chữ ASR, WAV và cache. `.cache_voice.json` giữ `key` cũ và thêm `nhip` (hash gốc, biên, tốc độ, phiên bản thuật toán), `wav_sau_nhip`, `ban_goc`. Chạy lại cùng cấu hình là no-op. Thay cấu hình cần phục hồi gốc. Không chạy đồng thời với ghi voice hay căn lời.

Trước khi ghi, lưu WAV và bốn JSON trong `voice/goc_truoc_nhip/<ban_goc>/`. Khi hoàn tác, dừng các tiến trình, kiểm SHA gốc, phục hồi WAV cùng mục tương ứng trong cache (khóa `"1"`), `loi_doc.khung`, `moc_loi.khung`, `moc_chu` (khóa `"01"`). Chỉ phục hồi toàn bộ bốn JSON khi không có khung khác thay đổi từ lúc sao lưu. Nhiều lần xử lý thì hoàn tác theo thứ tự ngược. Kiểm lại hash và CUES trước khi render.

