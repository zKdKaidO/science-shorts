---
name: visual-illustration
description: Vẽ minh họa khoa học, hình học vector, nét và gradient 2D/2.5D, thêm công thức LaTeX offline vào cảnh production.
---

# Dựng hình và công thức

1. Theo phương án trong shot plan. Nếu ảnh hoặc footage mô tả đối tượng tốt hơn, dùng tư liệu đã kiểm và chỉ vẽ thêm phần cần giải thích. Khi thiếu nguồn phù hợp, dùng [visual-planning](../visual-planning/SKILL.md) để chọn phương án thay thế. Với hình tự dựng, tách đường bao, neo và chi tiết. Hệ mặc định 1080×1920 gốc trên trái, y xuống. Chọn viewbox cùng tỷ lệ. Vẽ từ xa đến gần. Tạo hình tại gốc cục bộ, đặt bằng group, xoay radian thuận kim đồng hồ.
2. Dùng shape cho đa giác đơn kể cả lõm, line cho nét. Sau xy đầu, truyền xy, bốn số cho Bézier bậc hai hoặc sáu số cho bậc ba. Nếu w biến thiên, truyền một giá trị mỗi điểm đã lấy mẫu bằng path. Ví dụ có thể gọi trực tiếp từ khung

~~~python
from core.visual import vector_layer, path
from core.cong_thuc import draw_formula

def illustrate(img):
    outline = ((0,0), (12,-65,115,-90,163,-60), (130,-5,45,12,0,0))
    vein = ((0,0), (54,-14,97,-37,153,-56))
    with vector_layer(img) as d:
        with d.group(315, 800, r=-.12, s=2.8):
            d.oval("071a1b", 85, -13, 110, 40, a=.5, k=3)
            d.shape("caeb80/4ca46b/1c543d", *outline)
            widths = [3.-2.*i/(len(path(vein))-1) for i in range(len(path(vein)))]
            d.line("e7f59d", widths, *vein)
    draw_formula(img, r"A=\int_a^b f(x)\,dx", 540, 1210,
                 size=72, font="stix", color="#fff4da", box=(110,1060,940,1360))
~~~

3. Tắt vân khi kiểm silhouette. Với màu `RRGGBB` phân tách bởi /, k=0 dọc, 1 ngang, 2 xuyên tâm, 3 bóng mềm, 4 hạt theo màn hình. Chồng nhóm xa/gần để tạo 2.5D. Mesh3D dùng depth riêng. `Surface` và `surface` là experimental. Không dựa vào chúng cho tác vụ thường.
4. Chỉ đặt công thức liên quan đến lời giải thích, tối đa một thẻ mỗi khung. Dùng chuỗi raw không dấu dollar. `formula(src, size=64, color="#ffffff", font="stix", scale=2, padding=6)` trả ảnh RGBA dùng chung. `draw_formula` tự thu nhỏ và kẹp tâm, trả khung thực. Dùng img thường thay vì display_space khi có ảnh hoặc chữ. Gặp lỗi thì sửa cú pháp và render lại, không in chuỗi LaTeX thô.
5. Xem ở 100% và cỡ điện thoại, kiểm dấu âm, chỉ số, mũi tên, độ tương phản và cạnh. Đổi nền hoặc cỡ chữ trước khi thêm hiệu ứng. Xem [cú pháp](../../../docs/api/mathtext.md) và [API](../../../docs/api/visual.md).
