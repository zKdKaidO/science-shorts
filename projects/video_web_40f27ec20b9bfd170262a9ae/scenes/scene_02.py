"""Theo kịp mẹ. Mốc tính từ đầu khung theo bản thu."""
from .common import shot

khung2 = shot(2, """0 calves .226 .555 1.13 .29 .585 1.20
2.93 calves .405 .663 2.07 .431 .681 1.91
4.98 wolf .57 .49 1 .58 .54 1.27
7.15 calves .692 .731 1.97 .682 .756 2.242
10.28 calves .548 .658 1.48 .55 .68 1.78""",
"""0 tl Ở Alaska,|nhiều tuần lộc mẹ
1.94 tl sinh con|*cùng đợt.
2.93 tr Khi quá nhiều|*con non|cùng xuất hiện,
4.98 tl+ *sói và gấu|chẳng thể săn kịp.
7.15 bl Nhờ vậy,|mỗi con non
8.65 bl lại có thêm|*cơ hội sống sót.
10.28 tr+ Và bây giờ, nó phải|*theo kịp mẹ.""")
