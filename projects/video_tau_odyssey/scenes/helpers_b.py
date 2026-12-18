"""Khung 4–6: cần ba, còn hai · bình nhiên liệu không có kim · im lặng trên quỹ đạo."""

import math

import numpy as np

from core.engine import W, line
from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import phu_de, phu_de_in
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from ..visuals import lathe
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth
from .helpers_a import V_NASA, A_MINH_HOA, lk, wheel_state


# =====================================================================  KHUNG 4 — cần ba, còn hai
PD4 = G.cum(0.2, [
    "Không gian có [ba chiều],",
    "nên tàu cần [ít nhất ba bánh đà]",
    "đặt theo các hướng khác nhau mới xoay được theo mọi phía.",
    "Odyssey mang theo [bốn bánh],",
    "một bánh để [dự phòng].",
    "Một bánh đã hỏng từ [nhiều năm trước].",
    "Đầu tháng 11 vừa rồi, thêm một bánh [trục trặc],",
    "chỉ còn lại [hai].",
])
AXES = [((1, 0, 0), (1.25, 0.35, 0.30)), ((0, 1, 0), (0.40, 1.15, 0.45)), ((0, 0, 1), (0.40, 0.65, 1.30))]


# =====================================================================  KHUNG 5 — bình nhiên liệu không có kim
PD5 = G.cum(0.2, [
    "Phương án còn lại là các [động cơ đẩy] nhỏ,",
    "phun khí nóng tạo ra khi phân hủy",
    "nhiên liệu [hydrazine].",
    "Nhưng sau 25 năm, bình đã [gần cạn].",
    "Trong trạng thái [không trọng lượng],",
    "chất lỏng [lơ lửng] khắp bình,",
    "không đo mức được như [bình xăng xe máy],",
    "nên kỹ sư chỉ có thể [ước tính].",
    "Ngày 6 tháng 12, [áp suất] trong bình [tụt xuống],",
    "dấu hiệu nhiên liệu [sắp hết].",
])


@G.lru_cache(maxsize=None)
def jerry_parts():
    shell = box_mesh((1.3, 0.9, 0.7), 0.12)
    liquid = box_mesh((1.18, 0.45, 0.6), 0.05)
    flt = cylinder_mesh(0.08, 0.05, 20)
    rod = cylinder_mesh(0.015, 0.7, 8)
    return shell, liquid, flt, rod


@G.lru_cache(maxsize=None)
def big_tank():
    return sphere_mesh(1.0, 48)


@G.lru_cache(maxsize=None)
def gauge_parts():
    face = cylinder_mesh(0.9, 0.08, 64)
    rim = lathe([(0.9, -0.05), (0.98, -0.05), (0.98, 0.06), (0.9, 0.06)], 64)
    needle = box_mesh((0.05, 0.75, 0.03), 0.0)
    hub = cylinder_mesh(0.07, 0.12, 20)
    red = box_mesh((0.5, 0.02, 0.12), 0.0)
    return face, rim, needle, hub, red


# =====================================================================  KHUNG 6 — im lặng trên quỹ đạo
PD6 = G.cum(0.2, [
    "Vậy là ngày 7 tháng 12, NASA gửi [lệnh kết thúc].",
    "Odyssey vẫn [lặng lẽ] bay quanh Sao Hỏa.",
    "Nhiệm vụ chính của nó chỉ khoảng [hai năm rưỡi],",
    "nhưng nó đã làm việc suốt [25 năm],",
    "nhờ một [định luật vật lí] đơn giản",
    "giữ hướng cho nó.",
])
