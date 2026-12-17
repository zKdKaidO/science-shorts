# Mẫu triển khai · Hệ sao đôi

Lời gợi ý cho kiểm thử nội bộ, không thu âm. Cơ sở khoa học xem [NASA, Gravity & Mechanics](https://science.nasa.gov/learn/basics-of-space-flight/chapter3-3/).

## 01 · 0–6 giây · hai sao cùng quay quanh khối tâm

- Lời gợi ý “Hai ngôi sao hút nhau bằng hai lực có độ lớn bằng nhau. Cả hai cùng quay quanh một khối tâm.”
- Mô hình Newton hai vật cô lập, quỹ đạo tròn nhìn thẳng. Tỉ số khối lượng 2:1, bán kính quỹ đạo 1:2. Kích thước và màu sao cách điệu, thời gian quy ước.
- Minh họa vector 2.5D, nền chàm, sao vàng cam và xanh lam. Quỹ đạo mảnh phía sau, lớp sáng và đĩa sao, mũi tên lực đối hướng cùng độ dài. Giữ khối tâm đứng yên. Camera cố định để thấy cả hai đường tròn.
- Một vòng trong 6 giây. Góc chung dẫn động cả hai vật. Dùng core.visual và core.cong_thuc, không cần ảnh. Công thức `F=G\frac{m_1m_2}{r^2}` ở dải dưới, r là khoảng cách hai tâm. Chừa vùng đáy cho phụ đề.
- Kiểm t=0, 1,5, 3, 4,5 và ngay trước 6 giây. Hai lực hướng vào nhau, không che khối tâm. Kiểm thêm công thức trên bảng sáng và tối riêng.

## 02 · ảnh bố cục độc lập

- Lời gợi ý “Đây là thiên hà Tiên Nữ nhìn trong ánh sáng tử ngoại.” Minh họa cách trình bày tư liệu, không coi đây là ảnh cặp sao trên.
- Ảnh [GALEX PIA04921](PIA04921.jpg) lưu cùng [hồ sơ nguồn](CREDIT.txt). Khung vuông trên nền đen xanh, giữ màu ảnh, chữ trắng, nguồn nhỏ ngoài ảnh. Máy và ảnh đứng yên để đọc.
- Không cần công thức. Kiểm toàn bộ ảnh, nguồn, khoảng trống cho nút và phụ đề.

## 03 · Cắt dọc, phát clip và ghép lớp giải thích

Ví dụ kỹ thuật độc lập. Chạy từ gốc repo với một thư mục tạm mới. FFmpeg tạo đoạn kiểm thử, không cần tải phim. Với tư liệu thật, thay nguồn, mốc, nhãn và ghi đủ quyền trong project. Chỉ gọi `chuan_bi_clip` một lần ngoài hàm cảnh, chọn thư mục `build/clip_<tên>` mới để không trộn frame cũ.

~~~python
from pathlib import Path
import subprocess
from core.tu_lieu import anh, clip, chuan_bi_clip
from core.visual import vector_layer

def prepare(tmp):
    src = tmp / "mau.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-n", "-v", "error", "-f", "lavfi",
                    "-i", "testsrc2=size=320x180:rate=10:duration=1", str(src)], check=True)
    chuan_bi_clip(src, tmp / "clip_mau", 0, 1, fps=10)

def show(img, u, tmp):
    anh(img, Path("examples/visual03b/PIA04921.jpg"), u, 0, 2,
        credit="Ảnh minh họa NASA/JPL/Caltech", focus=(.5, .5), zoom=(1.04, 1.12), pan=(30, 0))
    a = clip(img, tmp / "clip_mau", u, 2, 3, fps=10, fade=.1, credit="Mẫu kiểm thử FFmpeg")
    if a:
        with vector_layer(img) as d:
            d.line("ffe688", 5, (460, 960), (620, 960), a=a)
~~~

Kiểm ảnh ở giữa đoạn và hai mép khi lia. Clip mặc định giữ trọn ảnh, có thể thêm `crop=True` khi cắt giữa không mất nội dung. Dùng cùng fps ở hai bước. Kiểm tốc độ theo CUES, nhất là khi đổi `toc` hoặc cần thời gian thực. Nếu kéo quá thời lượng, hình cuối sẽ đứng lại. Chỉ dùng phần hình, không lấy âm thanh gốc. Ảnh ở ví dụ này được cắt dọc và lia, cập nhật ghi công về thay đổi nếu dùng để xuất bản.
