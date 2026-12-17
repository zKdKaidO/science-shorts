---
name: visual-animation
description: Tạo và kiểm tra animation Science Shorts có neo, biến dạng mềm, pha cơ học, chuyển động phân cấp hoặc tuần hoàn.
---

# Dẫn động theo trạng thái

1. Viết state(u) thuần theo giây animation đã được renderer chuyển đổi. Không tăng biến theo số lần gọi vì GPU có motion samples và có thể truy vấn ngược thời gian. Dùng cycle cho pha, ease cho chuyển tiếp có chủ ý. Không áp easing độc lập vào các phần cùng cơ cấu.
2. Chọn neo, đơn vị, biên độ, trễ và bất biến. Ví dụ sợi mềm có gốc cố định, xoay cả nhóm bằng group

~~~python
import numpy as np
from math import tau
from core.visual import cycle, deform, ease, vector_layer

def filament(img, u):
    points = np.column_stack((np.linspace(0., 420., 65), np.zeros(65)))
    def wave(p, t):
        q = p[:, 0]/420.
        p[:, 1] += 72*q*np.sin(tau*(cycle(t, 3.)-q))
        return p
    curve = deform(points, u, wave)
    assert np.allclose(curve[0], (0., 0.))
    with vector_layer(img) as d:
        with d.group(295, 860, r=-.2*ease(u, 0., 1.), anchor=(0., 0.)):
            d.line("8adfff", 8, *curve)
    return curve
~~~

3. Khớp cứng phải giữ chiều dài, bánh không trượt cần quãng đường chia bán kính, chi tiết con kế thừa transform cha. Hiệu ứng phụ cần nguyên nhân và không được che tín hiệu chính.
4. So state tại t−1/60, t và t+1/60 quanh cực trị, tiếp xúc, đổi pha hoặc cut. Gọi lại t sau khi tua ngược. Với chu kỳ so hai đầu về vị trí và hướng, không đòi MP4 chứa frame cuối ngoài thời lượng. Ví dụ [hai quỹ đạo](../../../examples/visual03b/binary.py) dùng cùng góc và kiểm khối tâm.
5. Ghi vào shot plan biến dẫn động, phép thử, khung cần xem. Xem chuyển động trong clip ngắn ở tốc độ thật khi có, phân biệt điều quan sát được từ ảnh tĩnh.
