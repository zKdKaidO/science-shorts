"""Bơi và chạy trốn. Mốc tính từ đầu khung theo bản thu."""
from .common import shot

khung4 = shot(4, """0 river .511 .666 1.55 .563 .689 1.68
2.53 swim .634 .635 1.4 .61 .605 1.305
6.15 hills .463 .52 1.21 .55 .50 1.04
9.10 trot .54 .39 1.28 .595 .344 1.46
11.24 hills .69 .5 1.93 .70 .51 2.14
13.24 fly .437 .49 1.09 .435 .50 1.005""",
"""0 tl+ *Bộ móng rộng|hoạt động như|những mái chèo.
2.53 bl *Những khoang khí nhỏ|trong sợi lông
4.48 bl giúp chúng nổi|*trên mặt nước.
6.15 tr Thế mà|một sinh vật|*bé xíu,
8.00 tr lại khiến|*cả đàn
9.10 tl- phải bỏ bãi cỏ xanh|*để chạy trốn.
11.24 tc Đó chính là…
13.24 tc+ *Muỗi!""")
