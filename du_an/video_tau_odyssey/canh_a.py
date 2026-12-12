"""Khung 1–3: lệnh cuối cùng · 25 năm làm gì · xoay mình giữa hư không.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.hoat_hinh import out_back, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import formula_card, phu_de, phu_de_in, pop_in
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, sphere_mesh
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth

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


def khung1(img, add, u, D):
    # 3D: tàu nhìn xuyên, một bánh đỏ khựng lại (12.0 → D)
    t3 = 12.0
    if u > t3 - 0.4:
        cam = cam_path(u, [(t3 - 0.4, lk((2.6, 1.4, 10.0), (-0.2, -0.3, 0.0), 40)),
                           (D, lk((1.3, 0.7, 2.6), (0.0, 0.0, 0.0), 40))])
        m, s3 = G.scene(cam)
        G.space(m)
        cols, angs, gl = wheel_state(u, dead=[(2, 13.6)])
        X = Ry(0.35 + 0.05 * (u - t3)) @ Rx(0.12) @ G.BASE
        G.ve_tau(m, X, xray=smooth(seg(u, t3 + 0.4, t3 + 1.4)), wheels=cols, spin=angs, glow_wheel=gl)
        G.flush(img, m, s3)
        p = G.apply(X, G.WHEELS[2][0])
        if u > 13.6:
            s3.glow(add, p, 0.6 * (0.6 + 0.4 * math.sin(u * 9)), (0.5, 0.06, 0.05))

    # cảnh thật
    a1 = G.clip(img, "rim", u, -0.5, 4.8, toc=0.85, zoom=(1.0, 1.08))
    a2 = G.anh(img, "odyssey_minh_hoa.jpg", u, 4.5, 8.7, cx=0.62, cy=0.55, crop=0.55, z=(0.93, 1.03),
               pan=(-80, 0))
    a3 = G.clip(img, "mieng_ho", u, 8.4, 12.4, toc=0.5, zoom=(1.0, 1.06))
    G.toi_duoi(img, max(a1, a2, a3))
    G.nguon(img, V_NASA, max(a1, a3))
    G.nguon(img, A_MINH_HOA, a2)

    # số vòng (cùng kiểu phụ đề), phía trên
    if 6.6 < u < 12.2:                                  # số vòng chạy, từng chữ số đứng yên trong ô
        v = round((10000 + 90000 * out_cubic(seg(u, 6.7, 8.4))) / 100.0) * 100
        G.dem_so(img, u, 6.6, v, 7, "hơn", "vòng", 420, size=80, t1=12.2)
    if u > 15.2:
        phu_de_in(img, phu_de("Vì sao là [một chiếc bánh xe]?", 80), 540, 420, u, 15.2)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, 13.6, 4.0)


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


def khung2(img, add, u, D):
    # 3D lát cắt đất: 5.2 → 9.0
    if 4.9 < u < 9.3:
        cam = cam_path(u, [(4.9, lk((3.0, 2.8, 9.0), (0.0, 0.2, 0.0), 38)),
                           (9.3, lk((4.0, 1.8, 7.6), (0.0, 0.1, 0.0), 38))])
        m, s3 = G.scene(cam)
        G.space(m, mars=False)
        top, ice, deep = soil_parts()
        lift = 0.9 * out_back(seg(u, 5.6, 6.4))      # lớp đất mặt nhấc lên → lộ băng
        m.draw(top, xform=T((0, 0.6 + lift, 0)), color=G.C_SOIL, metal=0.05)
        m.draw(ice, xform=T((0, 0.0, 0)), color=G.C_ICE, metal=0.6, glow=0.15 + 0.2 * seg(u, 6.0, 6.8))
        m.draw(deep, xform=T((0, -0.65, 0)), color=(0.45, 0.22, 0.14), metal=0.05)
        # nơtron bật lên về phía tàu
        for i in range(14):
            t0 = 5.3 + 0.22 * i
            k = (u - t0) % 2.0 / 2.0 if u > t0 else -1
            if k < 0:
                continue
            x = -1.4 + 2.8 * G.hsh(i, 4)
            p = (x, 0.9 + lift + 3.5 * k, -0.6 + 1.2 * G.hsh(i, 5))
            m.draw(sphere_mesh(0.045, 10), xform=T(p), color=(0.6, 0.85, 1.3), glow=0.9, alpha=1 - k)
        G.flush(img, m, s3)
        G.nhan(img, cam, (1.0, 0.1, 1.0), "băng", u, 6.4, 9.0, dy=0, dx=120)
        G.nhan(img, cam, (-0.8, 2.3, 0.0), "nơtron", u, 5.8, 9.0)

    a1 = G.clip(img, "quet", u, -0.5, 5.5, toc=0.85)
    a2 = G.anh(img, "ban_do_nuoc_PIA04907.jpg", u, 8.9, 12.0, cx=0.52, cy=0.6, crop=0.42, z=(0.93, 1.05))
    a3 = G.anh(img, "curiosity_tu_chup.jpg", u, 11.7, D + 0.5, cx=0.55, cy=0.55, crop=0.75, z=(0.95, 1.06),
               pan=(0, 40))
    G.toi_duoi(img, max(a1, a2, a3))
    G.nguon(img, V_NASA, a1)
    G.nguon(img, "Ảnh: NASA/JPL/Los Alamos National Laboratory", a2)
    G.nguon(img, "Ảnh: NASA/JPL-Caltech/MSSS", a3)
    # sóng chuyển tiếp: vòng sáng đi lên từ xe tự hành
    if a3 > 0.05:
        for k in range(3):
            ph = (u * 0.8 + k / 3) % 1.0
            r = 60 + 380 * ph
            img.put(1, 560, 760 - 520 * ph, r, r * 0.35, (0.55, 0.85, 1.0), 0.55 * (1 - ph) * a3, z=5)
    G.phu_de_khung(img, u, PD2)


# =====================================================================  KHUNG 3 — xoay mình giữa hư không
PD3 = G.cum(0.2, [
    "Nhưng giữa vũ trụ không có gì để bám hay đẩy vào,",
    "vậy tàu [xoay mình] bằng cách nào?",
    "Bên trong có những [bánh đà] quay rất nhanh.",
    "Khi động cơ làm bánh đà [quay nhanh hơn] theo một chiều,",
    "thân tàu sẽ từ từ xoay theo [chiều ngược lại].",
    "Đó là định luật [bảo toàn mômen động lượng].",
])


def khung3(img, add, u, D):
    t_spin = 8.0                       # bánh tăng tốc
    cam = cam_path(u, [(1.6, lk((2.0, 1.6, 10.0), (-0.3, -0.2, 0.0), 38)),
                       (5.2, lk((1.6, 1.2, 6.4), (-0.2, -0.1, 0.0), 38)),
                       (D, lk((1.4, 1.4, 5.8), (-0.1, -0.1, 0.0), 38))])
    m, s3 = G.scene(cam)
    G.space(m)
    # bánh số 2 (trục y của thân tàu): bánh tăng tốc → thân quay ngược quanh CÙNG trục đó
    w_ang = 4.0 * u + 22.0 * max(0.0, u - t_spin - 1.25) * smooth(seg(u, t_spin, t_spin + 2.5))
    ship = -0.42 * smooth(seg(u, t_spin + 0.4, D - 0.6))          # thân xoay ngược, chậm
    X0 = Ry(0.5) @ Rx(0.1) @ G.BASE
    aw = X0[:3, :3] @ np.array([0.0, 1.0, 0.0])                   # trục bánh trong hệ thế giới
    X = G.R_axis(aw, ship) @ X0
    cols = [G.mix(G.C_OK, (0.3, 0.4, 0.45), 0.6)] * 4
    cols[1] = G.C_OK
    gl = [0.1, 0.35 + 0.4 * seg(u, t_spin, t_spin + 2.5), 0.1, 0.1]
    G.ve_tau(m, X, xray=smooth(seg(u, 5.2, 6.4)), wheels=cols, spin=[2.0 * u, w_ang, 2.0 * u, 0.0], glow_wheel=gl)
    pw = G.apply(X, G.WHEELS[1][0])
    if u > t_spin:
        ve_a = smooth(seg(u, t_spin, t_spin + 0.6))
        G.ve_cung(m, X @ T(G.WHEELS[1][0]), (0, 1, 0), w_ang * 0.15, G.C_SPIN, R=0.32, a=ve_a)
    if u > t_spin + 1.6:
        G.ve_cung(m, np.eye(4, dtype=np.float32), aw, ship * 2.0, G.C_SHIP, R=2.0,
                  a=smooth(seg(u, t_spin + 1.6, t_spin + 2.4)), flip=True)
    G.flush(img, m, s3)
    G.nhan(img, cam, G.apply(X, G.WHEELS[1][0]), "bánh đà", u, 6.2, None, dy=-110, dx=-60)

    a1 = G.clip(img, "mau_den", u, -0.5, 2.6, toc=0.45, zoom=(1.0, 1.03))
    G.toi_duoi(img, 0.6 + 0.4 * a1)
    G.nguon(img, V_NASA, a1)
    if u > 13.9:
        pop_in(img, formula_card("L = Iω", 70, "mômen động lượng không đổi"), 540, 450, u, 14.0)
    G.phu_de_khung(img, u, PD3)
