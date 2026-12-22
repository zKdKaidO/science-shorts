"""Lớp phản chiếu và tử ngoại. Mốc tính từ đầu khung theo bản thu."""
from .common import shot

khung11 = shot(11, """0 summer .5 .5 1 .5 .5 1.06
3.45 winter .5 .5 1.06 .5 .5 1
7.34 coat .24 .48 1.57 .245 .486 1.84
11.62 uv .5 .5 1 .5 .5 1""",
"""0 tc Lớp phản chiếu|phía sau võng mạc
1.78 tc chuyển từ|*màu vàng|vào mùa hè
3.45 tc sang|*xanh lam|vào mùa đông,
5.09 tc giúp tận dụng|*ánh sáng yếu.
7.34 bl Mắt tuần lộc còn|thu nhận được
9.16 bl một phần|*tia tử ngoại.
11.62 tc Trong dải sáng này,|một số loài địa y
13.75 tc *hiện lên thành mảng tối|trên nền tuyết sáng.""")
