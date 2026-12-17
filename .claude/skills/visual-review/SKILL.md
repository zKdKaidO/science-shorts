---
name: visual-review
description: Kiểm chứng preview và video Science Shorts, phát hiện lỗi hình, chữ, công thức, chuyển động và ghi nguồn trước bàn giao.
---

# Kiểm tra bằng hình ảnh

1. Đọc điều kiện đạt trong shot_plan.md. Dựng preview từng khung bằng CLI từ gốc repo, thay tên và chỉ số theo project. Chọn output-root mới từng lượt để contact sheet không lẫn ảnh cũ. Lệnh mẫu

~~~powershell
python -B render.py template 1 --preview --preflight --output-root "$env:TEMP/shorts-review-r1"
~~~

2. **Máy kiểm**. Kiểm exit code, tài nguyên, mốc, số file và kích thước. PNG ở build/xem_truoc tại 15/45/75/97%. Nếu đã có clip, dùng `ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate,duration,nb_frames -of json <clip>` với đường dẫn thật. So số frame và thời lượng với pipeline.plan(). Không dùng PASS của preflight làm kết luận thẩm mỹ.
3. **Claude quan sát**. Mở contact.jpg để phát hiện lỗi nhịp và bố cục, rồi từng PNG ở cỡ điện thoại và 100%. So với ý khoa học, hình dạng, chiều lực, neo, thứ tự lớp, màu, viền và cháy sáng. Đọc chữ, dấu tiếng Việt, công thức, chỉ số và nguồn. Kiểm khoảng cách với cột nút phải, đáy và phụ đề. Ghi mốc và bằng chứng cụ thể, không chấm điểm cảm tính.
4. Nếu các mốc bỏ qua tiếp xúc hoặc đổi pha, dựng riêng cảnh có đủ voice bằng `python -B render.py video_<ten> 1 --only --preflight --output-root <thu_muc_moi>` sau khi thay tham số. Xem MP4 ở tốc độ thật và các khung sát biên. Nếu chỉ có ảnh hoặc chưa xem phát lại, ghi rõ. Không tự tạo voice để kiểm hình.
5. Với từng ảnh hoặc clip, đối chiếu file, trang gốc, quyền dùng và chỉnh sửa, `assets/CREDIT.txt` và `title.txt`. Xác minh sự kiện, thời gian, địa điểm hoặc nhãn minh họa. Kiểm đầu, giữa và cuối đoạn, cả khi chuyển cảnh. Nguồn phải rõ suốt thời gian hiện. Kiểm crop, tốc độ, đoạn đứng hình và độ khớp lớp giải thích. Preflight không xác minh nội dung giấy phép.
   - Nếu hình thật không giúp hiểu rõ hơn, làm sai ngữ cảnh hoặc thiếu quyền, thay hoặc bỏ và tiếp tục bằng code. Sai khoa học, chữ bị che, mất nét, trượt khớp và mất chi tiết chính phải sửa. Lưu ảnh trước, chỉnh đúng biến, dựng lại khung lỗi và kiểm khung lân cận. Khi sửa helper, kiểm thêm một cảnh khác. Không cần dựng toàn video sau từng thay đổi.
6. Cập nhật checklist, ghi mốc còn nghi ngờ. Khi xuất thành phẩm dùng `python render.py video_<ten> --preflight` theo quy trình repo. Kiểm tệp cuối, chữ và ghi công trước khi giao. Không báo đã xem nếu không truy cập được hình.
