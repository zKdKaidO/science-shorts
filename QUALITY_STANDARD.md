# Tiêu chuẩn chất lượng video

Rút ra từ lần dựng lại `video_kinh_roman_v2` (17/12/2026), video tham chiếu chất lượng hiện tại.
Đây là tiêu chuẩn về **cách làm và mức đạt**, không phải mẫu bố cục. Video khác không cần chép bố cục, bảng màu, nhịp dựng hay phong cách vũ trụ của Roman V2. Mỗi chủ đề chọn hình thức riêng, miễn đạt các tiêu chí dưới đây.

## 1. Nội dung và lời

- Mỗi số, tên và năm trong lời đều có nguồn ở bảng cuối `script.txt`, ghi rõ trạng thái kiểm.
- Khi làm lại video cũ, chỉ sửa câu sai hoặc quá đà. Thay đổi phải ghi lại kèm lý do. Ví dụ ở Roman V2: "Mỗi đốm nhỏ là một ngôi sao" đổi thành "Gần như mỗi đốm…" vì ảnh có thiên hà nền.
- Dùng từ đúng mức như "khoảng" hay "ít nhất" khi nguồn nói vậy. Không làm tròn theo hướng phóng đại.
- Tên riêng tiếng Anh viết nguyên trên phụ đề (phương án C). Từ nào Whisper nhận sai phải được ghi vào báo cáo để người duyệt nghe lại, không tự kết luận là đúng.

## 2. Tư liệu thật

- Ưu tiên tư liệu thật khi nó giúp nhận ra đối tượng, thấy diễn biến hoặc hiểu bối cảnh. Diễn họa bằng code dành cho cơ chế không quay được.
- Không đặt tỉ lệ cảnh thật cố định. Thước đo là: mỗi tư liệu phải gánh một ý trong lời.
- Phân biệt rõ trên hình bốn loại: ảnh thật, footage thật, đồ họa hoặc mô phỏng chính thức, minh họa của kênh. Dùng chú thích ngắn như "tua nhanh", "màu được gán", "mô phỏng, không đúng tỉ lệ", "khung chụp đúng tỉ lệ".
- Không dùng ảnh của đối tượng khác rồi gọi là đối tượng chính.
- **Kiểm quyền đến từng lớp.** Một đồ họa của tổ chức chính thức vẫn có thể chứa ảnh nền của bên thứ ba. Đọc dòng Credit trên trang gốc, và nếu quyền của lớp nào chưa rõ thì thay tư liệu. Ở Roman V2, đồ họa SVS 15070 bị thay bằng SVS 12308 vì lý do này.
- Chữ tiếng Anh nằm trong tư liệu thì cắt bỏ, hoặc thay bằng nhãn tiếng Việt bám đúng nội dung gốc. Không để chữ tiếng Anh lộ ra khi zoom.
- Biểu đồ dựng từ tư liệu phải trung thực. Ví dụ đường độ sáng đo từ chính frame của clip, và ghi rõ đó là đo từ phim, không phải dữ liệu chính thức.
- Dòng nguồn ngắn hiện suốt lúc tư liệu có trên hình. Ghi công đầy đủ trong `assets/CREDIT.txt` (tác giả, URL, giấy phép, thay đổi, thời điểm hiện) và `title.txt`. Tư liệu đã tải nhưng không dùng thì liệt kê riêng.

## 3. Hình ảnh

- Mỗi khung có `shot_plan.md` trước khi dựng, gồm mục tiêu, tư liệu, phương pháp, chuyển động và cue âm thanh.
- Mỗi khung có ít nhất một chuyển ý hình rõ (tư liệu sang sơ đồ, toàn sang cận). Không có khung chỉ là một bố cục đứng yên suốt 15 giây.
- Không lặp một kiểu bố cục cho nhiều khung liền nhau. Không mặc định 3D hay quay vòng quanh vật thể.
- Diễn họa phải có chất liệu: nét mảnh, phát sáng mềm, gradient. Không dùng khối hình học thô hay người que.
- Nhãn chỉ thêm thông tin mà phụ đề không có. Không lặp lại phụ đề, không đặt tiêu đề trùng lời.
- Nhãn không đè chủ thể, không đè nhau, không đè đường dẫn hay đồ thị. Kiểm cả lúc crossfade và lúc zoom.
- Mép tư liệu (viền đen, khảm răng cưa, letterbox) phải được hòa vào nền bằng viền mềm hoặc đặt thành thẻ có khung. Không để vệt cứng.
- Pill hoặc thẻ bán trong suốt vẽ thành một mảnh, không chồng alpha (đầu pill bị đậm hơn).
- Chữ chính nằm trong x 84–996, y 230–1490. Phụ đề, nguồn và chú thích không chồng nhau.
- Tối đa một công thức mỗi khung, vẽ bằng `core.cong_thuc.draw_formula`, và chỉ khi nó giúp hiểu.

## 4. Âm thanh

- Audio v2, bản phối B. Nhạc theo mood từng khung, duck dưới lời. Ambience không phủ giọng.
- SFX gắn với sự kiện hình (lật ảnh, khóa vòng ngắm, sao che nhau), không gắn với từng câu phụ đề. Mỗi cue có `ly_do`.
- Tối đa khoảng 3 cue trong 10 giây.
- Xử lý mọi cảnh báo "nguy cơ che lời" trong `build/am_thanh_v2.json` bằng cách hạ mức, dời cue hoặc bỏ cue. Ghi lại cảnh báo nào còn và vì sao.
- Mốc master: khoảng −14 LUFS, true peak sau AAC ≤ −1 dBTP, đo trên MP4 cuối bằng `ebur128`.
- Không tuyên bố đã nghe nếu không thực sự nghe. Phần cần tai người (phát âm tên, độ rõ trên loa điện thoại) được liệt kê để người duyệt kiểm.

## 5. Quy trình QA bắt buộc

1. Render preview PNG, rồi xem từng ảnh ở 100%, không chỉ đọc code.
2. Sửa, rồi render lại vào thư mục khác và so lại đúng các điểm đã sửa.
3. Render nháp có tiếng toàn video, xem contact sheet theo nhịp 2 giây và frame ở các mốc nhạy cảm (chuyển cảnh, zoom, bộ đếm).
4. Chạy preflight production: xử lý mọi ERROR, đánh giá từng WARNING bằng lời.
5. Chạy `render.py --preflight`, rồi kiểm MP4 cuối: 1080×1920, 60 fps, thời lượng, LUFS và true peak sau AAC, contact sheet toàn video.
6. Dọn clip tạm của chính lượt dựng. Giữ stem và `am_thanh_v2.json` để duyệt âm.

## 6. Báo cáo bàn giao

Báo cáo ngắn gồm: cải tiến so với bản trước; tư liệu đã dùng và nguồn; năng lực production đã áp dụng; giới hạn còn lại (ghi rõ phần chưa kiểm được và lý do); số đo kiểm tra cuối.
