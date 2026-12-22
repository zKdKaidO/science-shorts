"""Mũi thu hồi nhiệt. Mốc tính từ đầu khung theo bản thu."""
from .common import shot

khung8 = shot(8, """0 coat .176 .572 1.37 .163 .579 1.51
2.26 nose .5 .5 1 .5 .5 1.04
4.59 look .473 .42 1.32 .50 .425 1.49
7.21 coat .213 .409 1.37 .226 .415 1.28
10.58 snow .24 .5 1.21 .331 .49 1.115
12.57 run .28 .49 1.12 .374 .52 1.24
14.88 young .541 .585 1.28 .534 .622 1.475""",
"""0 br Ngay cả|*một hơi thở|cũng được tận dụng.
2.26 tc Những cấu trúc|*cuộn xoắn|trong mũi
4.59 tl làm ấm|*không khí lạnh|khi hít vào.
7.21 tr Khi thở ra,|*mũi thu hồi
9.09 tr một phần nhiệt|và hơi nước.
10.58 tc Còn khi cả đàn|*đi trên tuyết,
12.57 tc bạn sẽ nghe thấy|*âm thanh này.
14.88 tc ~Âm thanh tái tạo""")
