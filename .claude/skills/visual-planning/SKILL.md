---
name: visual-planning
description: Lập shot plan sau duyệt kịch bản, tìm và chọn ảnh, footage, diễn họa hoặc kết hợp trước khi viết cảnh.
---

# Lập kế hoạch hình

1. Đọc kịch bản đã duyệt, `video.py` và tài nguyên của project. Tạo hoặc điền `projects/video_<ten>/shot_plan.md` theo [mẫu](../../../projects/template/shot_plan.md). Tự chuyển sang triển khai sau khi lập xong, không yêu cầu thêm một lượt duyệt.
2. Mỗi khung ghi lời thoại nguyên văn, điều người xem phải hiểu dù tắt tiếng, chủ thể, phong cách, phương pháp, màu, bố cục và thứ tự lớp, chuyển động, camera, tài nguyên và quyền dùng, công thức hoặc sơ đồ, mốc QA. Với số liệu và cơ chế, ghi nguồn và bất biến cần kiểm. Đánh dấu mục không cần bằng —.
3. Chọn ảnh cho nhận diện và bằng chứng tĩnh, clip thật khi chuyển động hoặc diễn biến là điều cần thấy, 2D cho quan hệ trên mặt phẳng, 2.5D cho chuyển động giữa các lớp, Mesh3D cho góc nhìn và che khuất, hybrid khi cần giải thích trực tiếp trên tư liệu. Không mặc định 3D, không có chỉ tiêu cảnh thật. Khi so hai phương án, dùng cùng mốc thời gian.

   - Với cảnh được lợi từ hình thật, kiểm `assets/` và `assets/` cùng hồ sơ quyền. Nếu chưa có bản phù hợp, chủ động tìm ở nguồn chính thức, tổ chức khoa học và kho mở. Tra trang gốc từng file, đối chiếu tác giả, nội dung, ngày, địa điểm, quyền chỉnh sửa và phát hành trên các nền tảng dự kiến. Một bài báo dùng kiểm chứng sự kiện không tự cấp quyền dùng hình.
   - Theo [chính sách tài nguyên](../../../CLAUDE.md), tự tải file công khai phù hợp vào `assets/` của project đang làm (bản gốc nặng ở `assets/goc/`), không cần hỏi từng file. Loại nguồn trả phí, cần tài khoản riêng, phải vượt hạn chế truy cập hoặc không rõ quyền. Lưu bằng chứng và điều kiện ghi công theo [mẫu CREDIT](../../../projects/template/assets/CREDIT.txt). Kiểm lại chất lượng, khả năng cắt dọc, tính nhất quán và độ chính xác khoa học trước khi dùng.
   - Ghi trong shot plan nguồn đã chọn và vai trò (đúng sự kiện hay minh họa). Nếu tìm không đạt, ghi ngắn lý do và tiếp tục bằng code. Nếu hình tự dựng đã rõ nhất, có thể chọn ngay mà không cần tìm. Không báo đã tìm khi chưa tìm.

4. Dự trù thời gian đọc công thức và khoảng trống cho phụ đề. Dùng u của scene cho chuyển động. Khi có CUES, xác minh mốc bằng `scene_time` trên row thực, không ánh xạ hai lần. Ví dụ kiểm ánh xạ tuyến tính khi chưa có cue

~~~python
from core.visual import scene_time
row = dict(k="planning-example", D=6., reference=8.)
assert scene_time(row, 3.) == (4., 8.)
~~~

5. Tham khảo [ví dụ sao đôi](../../../examples/visual03b/shot_plan.md). Dùng visual-illustration để dựng, visual-animation cho phần chuyển động và visual-composition để bố trí. Đánh dấu mốc phải xem trong visual-review. Khi kịch bản đổi, cập nhật các hàng liên quan trước khi sửa scene.
