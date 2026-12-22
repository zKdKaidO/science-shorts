"""Bộ lông mùa đông. Mốc tính từ đầu khung theo bản thu."""
from .common import shot

khung7 = shot(7, """0 range .71 .574 1.2 .66 .555 1.15
1.60 coat .433 .55 1.32 .384 .536 1.21
4.11 swim .618 .631 1.385 .685 .661 1.51
6.92 run .738 .51 1.05 .71 .5 1""",
"""0 tc Rồi mùa đông|*Bắc Cực|bắt đầu.
1.60 tl Bạn còn nhớ|những khoang khí|trong bộ lông
4.11 bl từng giúp tuần lộc|*nổi|trên mặt nước không?
6.92 tr Giờ đây,|chúng lại trở thành
8.45 tr+ *lớp cách nhiệt,|giúp cơ thể giữ ấm.""")
