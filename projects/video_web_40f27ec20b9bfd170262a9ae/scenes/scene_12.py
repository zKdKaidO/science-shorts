"""Giữ chỗ ăn. Mốc tính từ đầu khung theo bản thu."""
from .common import shot

khung12 = shot(12, """0 herd .234 .51 1.49 .19 .515 1.65
1.70 craters .528 .52 1.04 .563 .55 1.15
4.09 fight .549 .495 1.045 .517 .49 1.11
7.27 antler .464 .5 1 .568 .507 1.02
10.45 wintering .528 .58 1.24 .547 .61 1.32
13.60 herd .707 .442 1.49 .633 .451 1.37""",
"""0 tl Nhưng nếu thức ăn|*bị vùi kín,
1.70 tl chúng vẫn phải|dùng móng|*đào tuyết.
4.09 tr *Mà đào được rồi,
5.28 tr chưa chắc đã|*giữ được.
7.27 tl Nhiều con đực lớn|*đã rụng gạc
9.06 tl sau mùa giao phối.
10.45 tr Còn con cái|*mang thai
11.91 tr thường giữ gạc|*suốt mùa đông,
13.60 tc giúp chúng bảo vệ|*chỗ kiếm ăn|của mình.""")
