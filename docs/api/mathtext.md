# Công thức toán trong Science Shorts

Dùng `core.cong_thuc` trên lớp img thông thường. Không ghép với display_space vì chế độ đó chỉ nhận batch toolkit. [MathText](https://matplotlib.org/stable/users/explain/text/mathtext.html) chạy tại máy bằng Matplotlib 3.9.4 đã có. MiKTeX và dvisvgm có trên PATH nhưng module không gọi trình biên dịch, shell, mạng, pyplot hoặc usetex. Không cần cài thêm trên máy đã thử. Matplotlib chưa được liệt kê trong requirements.txt của dự án. Trên máy thiếu thư viện, báo lỗi khi dùng API và xin duyệt dependency, không tự cài hoặc hiển thị mã thô. Các scene cũ không dùng công thức không cần import Matplotlib.

~~~python
from core.cong_thuc import draw_formula, formula

def equation(img):
    return draw_formula(img, r"F=G\,\frac{m_1m_2}{r^2}", 540, 1210,
                        size=78, color="#ffebbb", font="stix",
                        box=(115, 1040, 935, 1380))
~~~

- `formula(src, size=64, color="#ffffff", font="stix", scale=2, padding=6)` trả PIL RGBA thẳng, nền trong suốt. Size là cỡ chữ thiết kế nguyên 8–180, scale nguyên 1–4 (mặc định RS), lề trong suốt 1–32 pixel thiết kế. Font thuộc stix, cm, dejavusans hoặc dejavuserif. Màu #RRGGBB. Dùng core.engine.size_of để đo kích thước thiết kế và core.engine.blit để ghép thủ công.
- `draw_formula(img, src, x=540, y=860, *, box=(84,230,996,1490), alpha=1., **style)` nhận cùng tùy chọn, tâm theo px từ góc trên trái, alpha 0–1. Trả (trái, trên, phải, dưới) sau khi thu đồng tỷ lệ và dịch vào hộp. Không tự phát hiện va chạm. Chọn hộp còn trống, tránh giao diện phải, đáy và phụ đề. Nếu chữ bị thu quá nhỏ, giản lược công thức hoặc đổi bố cục.
- LRU trong tiến trình giữ 32 ảnh theo chuỗi đã bỏ khoảng trắng biên, size, màu, font, scale và padding. Tâm, hộp, alpha chỉ tác động lúc ghép. Không sửa trực tiếp ảnh cache. Dùng copy nếu thật sự cần. Không đổi size theo từng frame khi có thể scale cùng ảnh.
- Chuỗi raw ASCII một dòng, tối đa 256 ký tự, không kèm dollar, tối đa 12 cấp ngoặc nhọn. Danh sách lệnh giới hạn trong _COMMANDS. Có ^, _, nhóm, \frac, \sqrt, \vec, \int, \sum, ký tự Hy Lạp qua lệnh, toán tử và một số kiểu chữ toán. Cú pháp cụ thể còn phụ thuộc parser. Không nhận macro tự định nghĩa, tài liệu TeX, ma trận nhiều dòng, đường dẫn, đọc file hay lệnh hệ thống. Không dùng text tiếng Việt trong biểu thức, đặt nhãn riêng bằng API chữ.
- Đo bố cục trước khi raster hóa, chặn kích thước vượt 8192×4096. Lỗi cú pháp hoặc tùy chọn phát sinh ValueError. Không kiểm tra phương trình có đúng khoa học. Sau khi render cần quan sát ký hiệu, dấu, độ tương phản và thời gian đọc.

## Bảy mẫu đã thử trên nền sáng và tối

~~~text
F=G\,\frac{m_1m_2}{r^2}
E_k=\frac{1}{2}mv^2
\vec{F}=q(\vec{E}+\vec{v}\times\vec{B})
\mathcal{E}=-N\frac{d\Phi_B}{dt}
\int_0^\pi \sin x\,dx=2
\frac{1}{1+\frac{1}{x}}
\sqrt{\sum_{i=1}^{n} x_i^2}
~~~

Hai bảng là mẫu kiểm kỹ thuật. Video dùng tối đa một thẻ công thức mỗi khung. Ký hiệu Φ trong ví dụ Faraday là từ thông qua một vòng, N vòng có cùng từ thông.
