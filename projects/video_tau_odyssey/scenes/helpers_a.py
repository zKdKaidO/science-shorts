"""Khung 1–3: lệnh cuối cùng · 25 năm làm gì · xoay mình giữa hư không.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp 3,5 tiếng/giây, xem script.txt)."""

import math

import numpy as np

from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import formula_card, phu_de, phu_de_in, pop_in
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import box_mesh, sphere_mesh
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth

V_NASA = "Video: NASA/JPL-Caltech"
A_MINH_HOA = "Ảnh minh hoạ: NASA/JPL"


def lk(eye, tgt, fov=36):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


def wheel_state(u, spin_speed=(6.0, 6.0, 6.0, 0.0), dead=()):
    """Màu, góc, độ sáng 4 bánh; dead = [(chỉ số, t chết)] → chuyển đỏ và dừng dần."""
    cols, angs, gl = [], [], []
    for i in range(4):
        col, sp, g = G.C_OK, spin_speed[i], 0.25
        ang = sp * u
        for j, td in dead:
            if j == i and u > td:
                k = smooth(seg(u, td, td + 0.6))
                col = G.mix(G.C_OK, G.C_BAD, k)
                ang = sp * td + sp * 0.5 * (1 - math.exp(-2 * (u - td)))   # quay chậm dần rồi dừng
                g = 0.25 + 0.5 * k * (0.5 + 0.5 * math.sin(u * 9))
        cols.append(col)
        angs.append(ang)
        gl.append(g)
    return cols, angs, gl


# =====================================================================  KHUNG 1 — lệnh cuối cùng
PD1 = G.cum(0.2, [
    "Ngày [7 tháng 12], NASA gửi chuỗi lệnh [cuối cùng]",
    "tới tàu [Odyssey].",
    "Sau [25 năm] và hơn [100.000 vòng] quanh Sao Hỏa,",
    "con tàu [bay lâu nhất] ở đó",
    "đã [ngừng làm việc].",
    "Thủ phạm là một [chiếc bánh xe nhỏ] bên trong.",
    "Vì sao lại [như vậy]?",
])


# =====================================================================  KHUNG 2 — 25 năm làm gì
PD2 = G.cum(0.2, [
    "Suốt một [phần tư thế kỷ], Odyssey",
    "đo các tia và hạt phát ra từ mặt đất Sao Hỏa,",
    "và phát hiện rất nhiều [băng nước]",
    "nằm ngay [dưới lớp đất mặt],",
    "nhất là ở vùng [gần hai cực].",
    "Nó còn làm [trạm chuyển tiếp],",
    "nhận dữ liệu từ các [xe tự hành] dưới mặt đất",
    "rồi gửi về [Trái Đất].",
])


@G.lru_cache(maxsize=None)
def soil_parts():
    top = box_mesh((3.2, 0.5, 2.0), 0.03)
    ice = box_mesh((3.2, 0.7, 2.0), 0.03)
    deep = box_mesh((3.2, 0.6, 2.0), 0.03)
    return top, ice, deep


# =====================================================================  KHUNG 3 — xoay mình giữa hư không
PD3 = G.cum(0.2, [
    "Nhưng giữa vũ trụ không có gì để bám hay đẩy vào,",
    "vậy tàu [xoay mình] bằng cách nào?",
    "Bên trong có những [bánh đà] quay rất nhanh.",
    "Khi động cơ làm bánh đà [quay nhanh hơn] theo một chiều,",
    "thân tàu sẽ từ từ xoay theo [chiều ngược lại].",
    "Đó là định luật [bảo toàn mômen động lượng].",
])
