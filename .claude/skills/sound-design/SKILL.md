---
name: sound-design
description: Thiết kế âm thanh cho video khoa học dùng AM_THANH v2, chọn nhạc và SFX theo nội dung, đặt cue, xử lý cách đọc tên và đồng bộ phụ đề. Dùng khi viết hoặc chỉnh bản phối.
---

# Dựng từ lời và hình

Đọc `video.py`, kịch bản đã duyệt, shot plan và [hợp đồng](../../../docs/api/AUDIO_CONTRACT.md). Giữ đường cũ khi project chưa chọn v2. Trước khi thêm âm, ghi lại câu hoặc chuyển động cần làm rõ, mốc và khoảng cần yên. Đừng lấp mọi khoảng nghỉ.

## Chọn chất liệu

- Mở câu hỏi có thể dùng `bi_an` với pad thưa. Khi giải thích chuyển sang `kham_pha`. Dùng `hao_hung` khi tiết lộ kết quả, `cang_thang` khi có nguy cơ, `nhe_nhang` cho đời thường, `lich_su` cho tư liệu hoặc `khong_gian` cho thiên văn. Có thể tắt hẳn nhạc. Chọn theo nhịp câu và cảm xúc thực tế.
- Nhạc tạo bằng code cho phép đổi tiến trình hợp âm và mật độ. Nếu cần thu âm thật, chọn bài từ danh mục bằng `nguon="thu_vien"` và `file` hoặc `tam_trang`. Đối chiếu ID, file, giấy phép, nền tảng và ghi công. Không có bài hợp lệ thì dừng hoặc dùng phương án đã chọn rõ qua `neu_thieu`. Danh mục lúc chuyển giao chưa có bài nhạc.
- Tra `audio/library/muc_luc.json` theo `nhom`, `ten` và `do_dai` trong 165 SFX. Đối chiếu `giay_phep.csv`. Dùng `lib:nhom/ten` để khóa âm, `lib?:nhom` khi chấp nhận biến thể. Âm tổng hợp dùng tên trong `am_thanh.am_thanh.GEN`. Kiểm đuôi qua điểm cắt. Không đặt chỉ tiêu số cue.

~~~python
AM_THANH = dict(
    phien_ban=2, giong="ban_B", nhac=dict(mood="kham_pha", duck_db=-12),
    ambience=None, xuat_stem=True,
    sfx=dict(cue=[
        dict(khung=1, t_hh=1.0, am="glass_ping", muc=-29, ly_do="vạch đo hiện lên")
    ]))
~~~

`t_hh` qua CUES theo hình. Với từ đã căn chắc, thay `t_hh=1.0` bằng `tu="James Webb"`. Có thể đặt `lan=2`, `cuoi=True`, `lech=-0.05`. Dùng `can="dau"` cho va chạm. Với `can="dinh"` đỉnh mặc định đi trước 120 ms, đặt `lech_dinh=0` nếu cần khớp tuyệt đối. Xem lại khi vượt cảnh báo mật độ. Giảm `muc` hoặc dời cue trước khi tăng nén giọng.

## Tên riêng

Phương pháp C đã được chọn cho mọi tên và thuật ngữ tiếng Anh phù hợp. Giữ `@nguyen_ban` ở từ điển project mới. Viết nguyên tên ở tốc độ 1, có thể nhóm bằng `{James Webb|James Webb|ngon_ngu=en}`. Chỉ thêm ngoại lệ đọc sau khi kiểm thấy tên bị đọc sai. Phụ đề, thẻ chữ và cue dùng chính tả gốc. Kiểm `loi_doc.json` trước khi căn. `toc=1.06` chỉ là yêu cầu, cần mốc chắc, biên mẫu đã duyệt, backup và tool riêng. Giữ nguyên giọng thu và giọng đã duyệt. Không tự tạo lại voice cũ.

Dựng thử ra nơi riêng, kiểm báo cáo `am_thanh_v2.json`, dùng audio-review để so trước và sau AAC. Phân biệt kết quả máy đo với phần người dùng cần nghe duyệt.

