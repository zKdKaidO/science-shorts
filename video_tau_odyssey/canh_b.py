"""Khung 4–6: cần ba, còn hai · bình nhiên liệu không có kim · im lặng trên quỹ đạo."""

import math

import numpy as np

from core.engine import W, line
from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import phu_de, phu_de_in
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from the_gioi import lathe
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth
from canh_a import V_NASA, A_MINH_HOA, lk, wheel_state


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


def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((2.6, 2.0, 10.0), (-0.2, -0.2, 0.0), 38)),
                       (7.0, lk((2.2, 1.8, 8.4), (-0.2, -0.1, 0.0), 38)),
                       (8.0, lk((1.2, 1.0, 2.9), (0.0, 0.0, 0.0), 38)),
                       (D, lk((0.9, 1.2, 2.6), (0.0, 0.0, 0.0), 38))])
    m, s3 = G.scene(cam)
    G.space(m)
    # lắc thử quanh từng trục (1.0–6.5), cuối khung chao đảo vì thiếu bánh
    rot = np.eye(4, dtype=np.float32)
    for k, (ax, _) in enumerate(AXES):
        t0 = 1.2 + 1.8 * k
        w = math.sin(math.pi * seg(u, t0, t0 + 1.6)) * 0.35
        rot = rot @ G.R_axis(ax, w)
    wob = smooth(seg(u, 14.8, 15.6))
    rot = rot @ Rx(0.10 * wob * math.sin(u * 2.3)) @ Rz(0.08 * wob * math.sin(u * 1.7 + 1))
    X = rot @ Ry(0.5) @ Rx(0.1) @ G.BASE
    cols, angs, gl = wheel_state(u, spin_speed=(6, 6, 6, 3), dead=[(3, 11.0), (2, 13.3)])
    xr = smooth(seg(u, 7.0, 8.0))
    G.ve_tau(m, X, a=1.0, xray=xr, wheels=cols, spin=angs, glow_wheel=gl)
    # ba trục
    for k, (ax, col) in enumerate(AXES):
        t0 = 0.8 + 1.8 * k
        a = smooth(seg(u, t0, t0 + 0.4)) * (1 - smooth(seg(u, 7.0, 7.6)))
        if a > 0.01:
            M = G.align_y(ax) @ S(out_back(seg(u, t0, t0 + 0.6)) + 1e-3)
            m.draw(G.axis_arrow(1.9), xform=M, color=col, glow=0.5, alpha=a)
    G.flush(img, m, s3)
    for i in (3, 2):
        td = 11.0 if i == 3 else 13.3
        if u > td:
            s3.glow(add, G.apply(X, G.WHEELS[i][0]), 0.5 * (0.6 + 0.4 * math.sin(u * 9)), (0.5, 0.06, 0.05))
    if u > 8.0:
        for i in range(4):
            G.nhan(img, cam, G.apply(X, G.WHEELS[i][0]), str(i + 1), u, 8.2 + 0.3 * i, None, dy=-70, size=46)
    # đếm bánh còn tốt
    if u > 8.0:
        n = 4 - (u > 11.0) - (u > 13.3)
        tt = {4: 8.2, 3: 11.0, 2: 13.3}[n]
        phu_de_in(img, phu_de("còn [%d] bánh" % n, 96), 540, 430, u, tt)
    elif u > 0.8:
        phu_de_in(img, phu_de("[3] chiều cần [3] bánh", 88), 540, 430, u, 0.8, 7.2)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, 13.3, 5.0)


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


def khung5(img, add, u, D):
    if u < 9.6:                                         # tàu + động cơ đẩy, rồi lộ bình
        cam = cam_path(u, [(0.0, lk((-1.4, -0.4, 4.2), (0.2, -0.3, 0.0), 40)),
                           (5.8, lk((2.4, 1.4, 9.0), (-0.2, -0.2, 0.0), 40)),
                           (9.6, lk((1.0, 0.7, 2.4), (0.0, 0.0, 0.0), 40))])
        m, s3 = G.scene(cam)
        G.space(m, mars_pos=(16.0, -22.0, -55.0))
        turn = 0.25 * smooth(seg(u, 1.0, 6.0))
        X = Ry(0.4 + turn) @ Rx(0.1) @ G.BASE
        cols, angs, gl = wheel_state(u, spin_speed=(6, 6, 0, 0), dead=[(3, -9), (2, -9)])
        fuel = 0.55 - 0.45 * smooth(seg(u, 6.6, 9.4))
        G.ve_tau(m, X, xray=smooth(seg(u, 6.4, 7.4)), wheels=cols, spin=angs, glow_wheel=gl,
                 tank=smooth(seg(u, 6.6, 7.4)), fuel=fuel)
        G.flush(img, m, s3)
        for k, (i, t0) in enumerate([(0, 1.2), (2, 2.4), (0, 3.6), (1, 4.8)]):
            pf = seg(u, t0, t0 + 0.7)
            if 0 < pf < 1:
                a = math.sin(math.pi * pf)
                p0 = G.nozzle_world(X, i, 0.0)
                p1 = G.nozzle_world(X, i, 0.9)
                s3.beam(add, p0, p1, 0.12, (0.9 * a, 0.7 * a, 0.45 * a))
                s3.glow(add, p0, 0.35, (1.0 * a, 0.8 * a, 0.5 * a))
        G.nhan(img, cam, G.nozzle_world(X, 0, 0.0), "động cơ đẩy", u, 1.2, 6.2, dy=80)
        if u > 7.0:
            G.nhan(img, cam, G.apply(X, (0, -0.02, 0)), "hydrazine", u, 7.2, None, dy=-120, size=40)
    elif u < 18.8:                                      # so sánh: bình xăng xe máy | bình trong không trọng lượng
        cam = cam_path(u, [(9.6, lk((0.0, 1.2, 7.2), (0.0, 0.0, 0.0), 38)),
                           (18.8, lk((0.4, 1.0, 6.6), (0.0, 0.0, 0.0), 38))])
        m, s3 = G.scene(cam)
        G.space(m, mars=False)
        shell, liquid, flt, rod = jerry_parts()
        XL = T((-1.1, -0.3, 0)) @ Ry(0.35)
        m.draw(liquid, xform=XL @ T((0, -0.2, 0)), color=(1.1, 0.75, 0.25), glow=0.25, alpha=0.9)
        bob = 0.02 * math.sin(u * 2.0)
        m.draw(flt, xform=XL @ T((0.2, 0.05 + bob, 0)), color=(0.9, 0.2, 0.2), metal=0.3)
        m.draw(rod, xform=XL @ T((0.2, 0.4 + bob, 0)), color=(0.8, 0.8, 0.85), metal=0.8)
        m.draw(shell, xform=XL, color=(0.75, 0.15, 0.12), metal=0.4, alpha=0.3)
        XR = T((1.2, 0.75, 0))
        for i in range(26):                                 # giọt lơ lửng, trôi chậm
            ph = 2 * math.pi * G.hsh(i, 1)
            r = 0.75 * G.hsh(i, 2) ** 0.5
            th = math.acos(2 * G.hsh(i, 3) - 1)
            base = np.array([math.sin(th) * math.cos(ph), math.cos(th), math.sin(th) * math.sin(ph)]) * r
            drift = 0.08 * np.array([math.sin(u * 0.7 + i), math.sin(u * 0.5 + 2 * i), math.cos(u * 0.6 + i)])
            rr = 0.05 + 0.09 * G.hsh(i, 4)
            m.draw(sphere_mesh(1.0, 16), xform=XR @ T(base + drift) @ S(rr), color=G.C_FUEL, glow=0.35)
        m.draw(big_tank(), xform=XR @ S(0.98), color=(0.85, 0.9, 1.0), metal=0.6, alpha=0.22)
        G.flush(img, m, s3)
        G.nhan(img, cam, (-1.1, 0.5, 0), "trên mặt đất", u, 10.0, None, dy=-120, size=40)
        G.nhan(img, cam, (1.25, 1.9, 0), "không trọng lượng", u, 12.0, None, dy=-80, size=40)
        if u > 15.4:
            phu_de_in(img, phu_de("[không có] đồng hồ nhiên liệu", 80), 540, 430, u, 15.4)
    else:                                               # đồng hồ áp suất tụt
        cam = cam_path(u, [(18.8, lk((0.0, 0.0, 6.4), (0.0, 0.0, 0.0), 38)),
                           (D, lk((0.3, 0.2, 5.2), (0.0, -0.1, 0.0), 38))])
        m, s3 = G.scene(cam)
        G.space(m, mars=False)
        face, rim, needle, hub, red = gauge_parts()
        F = Rx(math.pi / 2)
        m.draw(face, xform=F, color=(0.92, 0.92, 0.95), metal=0.1)
        m.draw(rim, xform=F, color=(0.6, 0.62, 0.68), metal=0.9)
        for k in range(11):                                 # vạch chia, 3 vạch cuối đỏ
            ang = math.radians(225 - 27 * k)
            c = (1.2, 0.2, 0.2) if k < 3 else (0.15, 0.15, 0.18)
            m.draw(box_mesh((0.04, 0.16, 0.02), 0.0),
                   xform=Rz(ang - math.pi / 2) @ T((0, 0.72, 0.06)), color=c)
        p = smooth(seg(u, 19.6, 21.6))
        ang = math.radians(150 - 120 * p + 3 * math.sin(u * 13) * p)   # từ vùng giữa xuống vùng đỏ
        m.draw(needle, xform=Rz(ang - math.pi / 2) @ T((0, 0.3, 0.08)), color=(1.2, 0.25, 0.2), glow=0.3)
        m.draw(hub, xform=Rx(math.pi / 2) @ T((0, 0.08, 0)), color=(0.2, 0.2, 0.22), metal=0.8)
        G.flush(img, m, s3)
        if u > 21.0:
            s3.glow(add, (-0.55, -0.45, 0.1), 0.5 * (0.6 + 0.4 * math.sin(u * 8)), (0.6, 0.08, 0.05))
        phu_de_in(img, phu_de("ngày 6/12: [áp suất tụt]", 84), 540, 430, u, 19.0)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, 21.2, 5.0)


# =====================================================================  KHUNG 6 — im lặng trên quỹ đạo
PD6 = G.cum(0.2, [
    "Vậy là ngày 7 tháng 12, NASA gửi [lệnh kết thúc].",
    "Odyssey vẫn [lặng lẽ] bay quanh Sao Hỏa.",
    "Nhiệm vụ chính của nó chỉ khoảng [hai năm rưỡi],",
    "nhưng nó đã làm việc suốt [25 năm],",
    "nhờ một [định luật vật lí] đơn giản",
    "giữ hướng cho nó.",
])


def khung6(img, add, u, D):
    a1 = G.clip(img, "nhin_xuong", u, -0.5, 3.9, toc=0.6, zoom=(1.0, 1.05))
    a2 = G.anh(img, "odyssey_ham_khi_quyen.jpg", u, 3.6, 6.9, cx=0.5, cy=0.5, crop=0.62, z=(0.93, 1.03))
    a3 = G.anh(img, "phong_tau_2001.jpg", u, 6.6, 12.8, cx=0.5, cy=0.45, crop=1.0, z=(0.92, 1.0), pan=(0, -60))
    a4 = G.chan_troi(img, u, 12.5, D + 0.6)
    G.toi_duoi(img, max(a1, a2, a3, 0.7 * a4))
    G.nguon(img, V_NASA, a1)
    G.nguon(img, A_MINH_HOA, a2)
    G.nguon(img, "Ảnh: NASA", a3)
    G.nguon(img, V_NASA, a4)
    # trục thời gian 2001 → 2004 → 2026 (khi nói về nhiệm vụ chính)
    if 6.8 < u < 12.6:
        a = smooth(seg(u, 6.8, 7.3)) * (1 - smooth(seg(u, 12.2, 12.6)))
        x0, x1, y = 130, 950, 560
        def X(yr):
            return x0 + (x1 - x0) * (yr - 2001) / 25.0
        line(img, (x0, y), (x1, y), (0.9, 0.9, 0.95), 6, 0.5 * a)
        p1 = out_cubic(seg(u, 7.4, 8.4))
        line(img, (x0, y), (x0 + (X(2004) - x0) * p1, y), (1.0, 0.84, 0.05), 16, a)
        p2 = out_cubic(seg(u, 9.6, 11.4))
        if p2 > 0:
            line(img, (X(2004), y), (X(2004) + (x1 - X(2004)) * p2, y), (0.35, 0.95, 0.85), 16, a)
        for yr, t0, dy in ((2001, 7.2, 60), (2004, 8.2, -60), (2026, 11.2, 60)):
            phu_de_in(img, phu_de(str(yr), 44), X(yr), y + dy, u, t0, None, a=a)
        phu_de_in(img, phu_de("dự kiến [2,5 năm]", 64), 540, 420, u, 8.0, 9.6, a=a)
        phu_de_in(img, phu_de("đã làm [25 năm]", 80), 540, 420, u, 9.6, None, a=a)
    if u > 13.2:
        phu_de_in(img, phu_de("cảm ơn, [Odyssey]", 96), 540, 470, u, 13.4)
    G.phu_de_khung(img, u, PD6)
