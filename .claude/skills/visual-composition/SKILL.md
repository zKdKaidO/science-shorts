---
name: visual-composition
description: Chọn bố cục dọc, camera, ánh sáng và vật liệu, ghép ảnh hoặc clip thật với diễn họa và ghi nguồn cho Science Shorts.
---

# Bố cục, chiều sâu và tư liệu

1. Đặt vùng chủ thể, đường đi và khoảng trống cho phụ đề. Chữ chính trong x=84..996, y=230..1490. Chừa thêm cột phải và đáy theo giao diện thực tế. Kiểm tra đầu, cuối và toàn quỹ đạo ở cỡ điện thoại. Không coi khung hình học là đảm bảo YouTube luôn hiển thị như nhau.
2. Chọn vai trò màu nền, vật, điểm nhấn và hướng sáng theo cảnh. Dùng thêm hình hoặc hướng cho thông tin mã hóa bằng màu. Khi cần depth, đặt camera và đèn như sau

~~~python
from core.visual import Mesh3D, lighting, look_at
from geometry.hinh_hoc import sphere_mesh

def solid(img):
    mesh = Mesh3D(look_at((0, 1, 7), (0, 0, 0), fov=42))
    with lighting(mesh, "studio"):
        mesh.draw(sphere_mesh(.9, 48), vat_lieu="thep_toi")
    mesh.flush(img)
~~~

3. Mesh xuất trước lớp 2D. So cùng góc và thời điểm khi đổi vật liệu. Không dùng display_space cho cảnh ghép ảnh, chữ, mesh. Kiểm ánh sáng, bóng tiếp xúc, đường viền, vùng cháy và khả năng tách nền.
4. Dùng [helper tư liệu](../../../core/tu_lieu.py) và [ví dụ độc lập](../../../examples/visual03b/shot_plan.md). Chuẩn bị clip cục bộ trước khi render. Giữ tỷ lệ và các chi tiết quan trọng khi cắt dọc. Nếu mất ngữ cảnh, giữ trọn hình trong khung. Đặt ảnh hoặc clip trước lớp vector, sơ đồ, nhãn hoặc công thức. Bám đúng vật khi máy di chuyển. Không để lớp phủ, tua chậm hoặc đổi màu làm sai ý nghĩa.
   - Chỉ dùng như tư liệu sự kiện nếu xác minh đúng đối tượng, thời gian, địa điểm và sự kiện. Với tư liệu khác, ghi rõ “Ảnh minh họa” hoặc “Video minh họa”. Không gán cảnh minh họa cho cá nhân, cơ sở hay sự cố cụ thể.
   - Hiện nguồn gọn, dễ đọc suốt lúc có tư liệu, kể cả khi chuyển cảnh. Dùng `core.the_chu.ghi_nguon` và `core.engine.blit` nếu tự bố trí như [photo](../../../examples/visual03b/binary.py). Lưu tác giả, URL gốc, ngày, giấy phép, bằng chứng, thay đổi, vị trí và thời gian hiện trong `assets/CREDIT.txt`. Ghi công đầy đủ trong `title.txt`. Nếu điều khoản đòi thêm nội dung, đáp ứng đủ hoặc đổi nguồn.
5. Không đặt nhãn che đối tượng, không dùng tiêu đề lớn nhắc lại phụ đề. Chỉ thêm thông số, tỷ lệ hoặc chú giải trực tiếp giúp giải thích. Đặt nhãn ngoài vật, dùng đường dẫn ngắn khi cần. Kiểm lại khi thu nhỏ và khi bật phụ đề.
