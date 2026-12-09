"""Khung 6–10: tia lửa nhỏ · vì sao sập nhà · nước xà phòng · khi ngửi thấy gas · đầu báo đặt thấp + câu hỏi.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.engine import RECT, W, H, add_glow, circle, line as draw_line
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import badge, chip, extrude, formula_card, pop_in, ribbon, slam, step, wipe, zigzag
from core.typography import line as tline
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import arrow3d, box_mesh, cylinder_mesh, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def kitchen_cam(u, keys, f=1.45):
    """Máy quay trong bếp; f > 1 lùi máy ra xa theo hướng nhìn (giữ góc nhìn)."""
    return cam_path(u, [(t, look_at(np.asarray(c) + (np.asarray(e) - np.asarray(c)) * f, c, 38)) for t, e, c in keys])


def _spark(s3, add, p, u, a=1.0, size=1.0, seed=0):
    """Tia lửa điện: vài nhánh gấp khúc + quầng sáng."""
    p = np.asarray(p, float)
    for b in range(4):
        pts = [p]
        q = p.copy()
        for j in range(5):
            q = q + size * np.array([0.05 * (G.hsh(b * 7 + j, seed + int(u * 30)) - 0.5) * 2,
                                     0.05 * (G.hsh(b * 7 + j, seed + 3 + int(u * 30)) - 0.5) * 2, 0.02])
            pts.append(q.copy())
        for q0, q1 in zip(pts, pts[1:]):
            s3.line(q0, q1, (0.85, 0.92, 1.0), a=a, px=3)
    s3.glow(add, p, 0.6 * size, np.array([0.7, 0.85, 1.3]) * a)


# =====================================================================  KHUNG 6 — tia lửa rất nhỏ
def khung6(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.6, 0.5, 4.6), (0, 0.1, 0), 38)),
                       (D, look_at((-0.6, 0.4, 4.2), (0, 0.2, 0), 38))])
    m, s3 = G.scene(cam, 3, 30)
    P = G.switch_parts()
    m.draw(P["plate"], xform=T((0, 0.2, -0.3)), color=(0.92, 0.92, 0.9), metal=0.1, alpha=0.10)
    m.draw(P["contact"], xform=T((-0.32, 0.0, 0)), color=(0.95, 0.65, 0.35), metal=0.9)
    # tiếp điểm động tách ra ở 1.0 và 3.0
    gap = 0.02 + 0.28 * (out_cubic(seg(u, 1.0, 1.4)) * (1 - seg(u, 2.4, 2.7)) + out_cubic(seg(u, 3.0, 3.4)))
    m.draw(P["arm"], xform=T((0.55 + gap, 0.0, 0)), color=(0.78, 0.8, 0.85), metal=0.85)
    m.draw(P["contact"], xform=T((-0.13 + gap, 0.0, 0)), color=(0.95, 0.65, 0.35), metal=0.9)
    for t0 in (1.0, 3.0):
        k = seg(u, t0, t0 + 0.6)
        if 0 < k < 1:
            _spark(s3, add, (-0.14 + gap / 2, 0.0, 0.1), u, a=1 - k, size=1.2, seed=int(t0))
    G.flush(img, m, s3)
    # thang năng lượng (tượng trưng, không chia độ)
    bars = [("MIE < 1 mJ", 0.03, (255, 120, 110), 2.2), ("switch spark", 0.62, (235, 238, 245), 5.0),
            ("fridge relay", 0.70, (235, 238, 245), 6.0), ("lighter", 0.95, (235, 238, 245), 7.2)]
    x0, x1 = 140, 960
    for i, (lab, frac, col, t0) in enumerate(bars):
        y = 1080 + 105 * i
        k = out_cubic(seg(u, t0, t0 + 0.7))
        if k <= 0:
            continue
        xe = x0 + (x1 - x0) * frac * k
        c3 = (1.0, 0.35, 0.25) if i == 0 else (0.55, 0.75, 1.1)
        img.put(RECT, (x0 + max(xe, x0 + 8)) / 2, y + 28, max(4, (xe - x0) / 2), 10, c3, 0.95)
        tline(img, lab, x0, y - 6, u, t0, None, style="label", align="left", color=col)
    pop_in(img, chip("minimum ignition energy < 1 mJ", 40, fg=(200, 40, 40)), CX, TOP, u, 1.9)
    return impact_shake(u, 1.05, 3.0)


# =====================================================================  KHUNG 7 — vì sao sập nhà
SPARK_P = np.array([0.4, 0.08, -0.6])
T_BLAST = 6.6
T_WIN = 6.0


def _brick_state(i, p0, u):
    """Vị trí + góc xoay viên gạch thứ i sau vụ nổ (rơi tự do, dừng khi chạm đất)."""
    dt = u - T_BLAST - 0.02 * (p0[1] * 3)
    if dt <= 0:
        return p0, 0.0
    vx = 2.6 + 2.2 * G.hsh(i, 1) + 1.0 * p0[1]
    vy = 0.6 + 1.6 * G.hsh(i, 2)
    vz = (G.hsh(i, 3) - 0.5) * 2.4
    tl = (vy + math.sqrt(vy * vy + 19.6 * max(0.0, p0[1] - 0.08))) / 9.8
    t = min(dt, tl)
    p = p0 + np.array([vx * t, vy * t - 4.9 * t * t, vz * t])
    return p, (2 + 6 * G.hsh(i, 4)) * t


def khung7(img, add, u, D):
    cam = kitchen_cam(u, [(0.0, (0.6, 2.2, 4.8), (0.3, 0.8, -0.4)),
                          (6.4, (-0.4, 2.4, 5.4), (0.6, 0.9, -0.3)),
                          (9.4, (-1.6, 3.4, 7.6), (1.2, 0.8, -0.2)),
                          (D, (-2.0, 3.8, 8.4), (1.4, 0.8, -0.2))])
    m, s3 = G.scene(cam, 5, 40)
    G.draw_kitchen(m, s3, add, left_wall=False)
    # tường gạch phải
    if u < T_BLAST:
        m.draw(G.wall_static(), color=(0.70, 0.36, 0.25), metal=0.05)
    else:
        bm = G.brick_mesh()
        for i, p0 in enumerate(G.bricks()):
            p, rot = _brick_state(i, p0, u)
            m.draw(bm, xform=T(p) @ Rz(-rot) @ Ry(rot * 0.6), color=(0.70, 0.36, 0.25), metal=0.05)
    # kính cửa sổ bị thổi bay
    K = G.kitchen_static()
    if u > T_WIN:
        dt = u - T_WIN
        pw = np.array([G.WIN_X, 1.55 - 2.0 * dt * dt, -G.ROOM_Z - 1.6 * dt])
        m.draw(K["window"], xform=T(pw) @ Rx(2.5 * dt), color=(0.35, 0.55, 0.85), metal=0.6, alpha=max(0, 1 - dt))
    # lớp khí → mặt lửa lan khắp phòng
    burn = G.smooth(seg(u, 0.3, 2.4))
    if burn < 1:
        G.draw_gas_layer(m, s3, add, 0.16, col=(1.3, 0.4, 0.2), u=u, a=1 - burn)
    if u > 0.3:
        r = 0.2 + 3.0 * out_cubic(seg(u, 0.3, 2.4))
        fade = 1 - seg(u, 7.0, 9.0)
        m.draw(sphere_mesh(1.0, 32), xform=T(SPARK_P) @ S((r, min(r, 0.2 + 2.2 * seg(u, 0.5, 2.6)), r * 0.7)),
               color=tuple(G.C_FIRE), glow=0.7, alpha=0.12 * fade)
        s3.glow(add, SPARK_P + (0, 0.6, 0), 2.0 + 1.5 * burn, G.C_FIRE * 0.22 * fade)
    if u < 0.5:
        _spark(s3, add, SPARK_P, u, a=1.0)
    # phân tử khí nóng chạy nhanh + mũi tên áp suất
    ka = seg(u, 2.6, 3.2) * (1 - seg(u, T_BLAST, T_BLAST + 0.6))
    if ka > 0:
        for i in range(24):
            ph = (u * (2.5 + G.hsh(i, 1)) + G.hsh(i, 2)) % 1
            d = np.array([math.cos(6.283 * G.hsh(i, 3)), 0.6 * G.hsh(i, 4), math.sin(6.283 * G.hsh(i, 3))])
            p = np.array([0.4, 1.0, -0.3]) + d * 1.6 * ph
            s3.sphere(p, 0.05, (1.0, 0.75, 0.4), a=ka)
        L = 0.4 + 0.8 * out_cubic(seg(u, 3.4, 5.8))
        c = np.array([0.6, 1.1, -0.3])
        for d in ((1, 0, 0), (0, 0, -1), (0, 1, 0), (0.7, 0.4, -0.6)):
            d = np.array(d, float) / np.linalg.norm(d)
            m.draw(arrow3d(c + d * 0.5, c + d * (0.5 + L), 0.05, 0.2, 0.13), color=(1.4, 0.9, 0.35), glow=0.6,
                   alpha=ka)
    G.flush(img, m, s3)
    if u < 9.3:
        pop_in(img, chip("hot gas expands", 42, fg=G.T_FIRE), CX, TOP, u, 2.8, 9.2)
        pop_in(img, chip("nowhere to go → pressure ↑", 42, fg=(200, 40, 40)), CX, TOP + 95, u, 4.4, 9.2)
    # đồng hồ áp suất 2D
    gk = seg(u, 3.4, 3.8)
    if gk > 0 and u < 9.4:
        gx, gy, R = 880, 1100, 90
        circle(img, (gx, gy), R, (0.12, 0.13, 0.18), a=gk)
        circle(img, (gx, gy), R, (0.8, 0.82, 0.9), width=5, a=gk)
        ang = math.radians(220 - 260 * min(1.0, out_cubic(seg(u, 3.6, 6.4))))
        draw_line(img, (gx, gy), (gx + 0.8 * R * math.cos(ang), gy - 0.8 * R * math.sin(ang)), (1.0, 0.35, 0.25), 6,
                  gk)
        circle(img, (gx, gy), 10, (0.9, 0.9, 0.95), a=gk)
    pop_in(img, formula_card("pV = nRT", 60), CX, LOW + 10, u, 3.0, 9.2)
    if u > 9.4:
        wipe(img, ribbon("CONFINED = DANGEROUS", 56), CX, TOP, u, 9.6)
    return impact_shake(u, T_BLAST, 16.0)


# =====================================================================  KHUNG 8 — nước xà phòng
JOINT = np.array([-0.82, 0.55, -1.03])


def khung8(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((-0.55, 0.95, 0.15), (-1.0, 0.62, -0.95), 38)),
                       (6.3, look_at((-0.45, 0.85, 0.0), (-0.95, 0.6, -1.0), 38)),
                       (7.2, look_at((-0.62, 0.68, -0.5), (-0.82, 0.56, -1.03), 38)),
                       (D, look_at((-0.58, 0.72, -0.48), (-0.82, 0.56, -1.03), 38))])
    m, s3 = G.scene(cam, 1, 12)
    G.draw_kitchen(m, s3, add)
    m.draw(cylinder_mesh(0.035, 0.07, 16), xform=T(JOINT) @ Rz(1.0), color=(0.9, 0.72, 0.3), metal=0.9)
    # bật lửa bị cấm
    if u < 2.7:
        a = seg(u, 0.2, 0.5) * (1 - seg(u, 2.3, 2.7))
        LP = np.array([-0.9, 0.62, -0.6])
        m.draw(G.lighter_mesh(), xform=T(LP) @ S(0.35), color=(0.2, 0.5, 0.9), metal=0.4, alpha=a)
        s3.glow(add, LP + (0, 0.17, 0), 0.25 + 0.03 * math.sin(u * 30), G.C_FIRE * 0.9 * a)
    # cọ quét: van → dây → khớp nối
    path = [G.VALVE_P + (0.05, 0.0, 0.06), G.VALVE_P + (0.2, 0.0, 0.06), JOINT + (0, 0.04, 0.05)]
    k = seg(u, 2.8, 6.2)
    if 2.6 < u < 6.6:
        f = k * 2
        i = min(1, int(f))
        q = path[i] + (path[i + 1] - path[i]) * (f - i)
        q = q + np.array([0, 0.015 * math.sin(u * 18), 0])
        m.draw(G.brush_mesh(), xform=T(q) @ Rz(0.5) @ S(0.3), color=(0.85, 0.65, 0.35), metal=0.2,
               alpha=seg(u, 2.6, 2.9) * (1 - seg(u, 6.2, 6.6)))
    # bọt xà phòng đọng lại dọc đường quét
    for j in range(16):
        fj = j / 15 * 2
        if fj > k * 2:
            break
        i = min(1, int(fj))
        q = path[i] + (path[i + 1] - path[i]) * (fj - i)
        s3.sphere(q + 0.01 * np.array([G.hsh(j, 1), G.hsh(j, 2), 0]), 0.012, (0.95, 0.97, 1.0), a=0.7, glassy=True)
    # bong bóng ở chỗ hở: phồng – vỡ – phồng lại
    if u > 6.4:
        for b in range(3):
            ph = ((u - 6.4) * 0.7 + b / 3) % 1
            r = 0.006 + 0.05 * ph ** 0.8
            p = JOINT + np.array([0.0, 0.035 + r * 0.9, 0.03]) + np.array([0.02 * (b - 1), 0, 0])
            a = 0.55 * (1 - seg(ph, 0.92, 1.0))
            s3.sphere(p, r, (0.85, 0.9, 1.0), a=a, glassy=True)
            s3.glow(add, p, r * 3, np.array([0.5, 0.4, 0.8]) * 0.2 * a)
    G.flush(img, m, s3)
    if u < 2.7:
        a = seg(u, 0.5, 0.8) * (1 - seg(u, 2.3, 2.7))
        draw_line(img, (CX - 170, 760), (CX + 170, 1100), (1.0, 0.2, 0.2), 22, a)
        draw_line(img, (CX + 170, 760), (CX - 170, 1100), (1.0, 0.2, 0.2), 22, a)
        pop_in(img, chip("NO flame!", 56, fg=(200, 40, 40)), CX, TOP + 60, u, 0.6, 2.5)
    pop_in(img, chip("soapy water: valve · hose · joints", 38, fg=G.T_INK), CX, TOP, u, 3.0, 6.4)
    if u > 6.5:
        pop_in(img, chip("leak here", 46, fg=(200, 40, 40)), CX, 640, u, 6.9)
        pop_in(img, chip("soap film traps gas → bubbles", 40, fg=G.T_GAS), CX, 1440, u, 7.8)
    return None


# =====================================================================  KHUNG 9 — khi ngửi thấy mùi gas
SW_P = np.array([-0.9, 1.25, -G.ROOM_Z + 0.03])


def khung9(img, add, u, D):
    cam = kitchen_cam(u, [(0.0, (1.2, 2.2, 3.0), (-0.6, 0.8, -0.9)),
                          (1.2, (-0.5, 1.25, 0.2), (-1.25, 0.7, -0.95)),
                          (2.6, (-0.4, 1.25, 0.25), (-1.25, 0.7, -0.95)),
                          (3.0, (1.0, 1.5, 1.0), (1.72, 1.5, -1.6)),
                          (4.0, (1.05, 1.5, 0.9), (1.72, 1.5, -1.6)),
                          (4.4, (-0.6, 1.35, 0.2), (-0.9, 1.25, -1.55)),
                          (6.8, (-0.55, 1.35, 0.15), (-0.9, 1.25, -1.55)),
                          (7.4, (2.2, 2.4, 4.2), (0.0, 0.9, -0.6)),
                          (D, (2.6, 2.6, 4.8), (0.0, 0.9, -0.5))], f=1.0)
    m, s3 = G.scene(cam, 2, 30)
    K = G.kitchen_static()
    G.draw_kitchen(m, s3, add)
    # (1) vặn van theo chiều kim đồng hồ
    wr = -5.0 * in_out_cubic(seg(u, 1.4, 2.6))
    m.draw(G.cylinder_parts()["wheel"], xform=T(G.CYL_P) @ T((0, 0.72, 0)) @ Ry(wr), color=(0.9, 0.3, 0.25),
           metal=0.4, glow=0.3 * seg(u, 1.3, 1.5) * (1 - seg(u, 2.8, 3.0)))
    # (2) cửa sổ mở, khí trôi ra
    op = in_out_cubic(seg(u, 3.0, 3.8))
    hinge = np.array([G.WIN_X - 0.45, 1.55, -G.ROOM_Z + 0.02])
    m.draw(K["window"], xform=T(hinge) @ Ry(1.2 * op) @ T((0.45, 0, 0)), color=(0.35, 0.55, 0.85), metal=0.6,
           alpha=0.9)
    gas_a = 1 - G.smooth(seg(u, 3.4, 7.0))
    G.draw_gas_layer(m, s3, add, 0.08, u=u, a=gas_a)
    # (3) công tắc trên tường
    P = G.switch_parts()
    m.draw(P["plate"], xform=T(SW_P) @ S(0.09), color=(0.95, 0.95, 0.93), metal=0.1)
    m.draw(P["rocker"], xform=T(SW_P + (0, 0, 0.012)) @ S(0.09), color=(0.85, 0.85, 0.83), metal=0.1)
    # (4) điện thoại khi đã ra ngoài
    if u > 8.4:
        k = out_back(seg(u, 8.4, 9.1))
        PP = np.array([1.6, 1.4, 1.0])
        m.draw(G.phone_mesh(), xform=T(PP) @ Ry(-0.5) @ S(0.9 * k), color=(0.12, 0.12, 0.15), metal=0.6)
        m.draw(box_mesh((0.30, 0.6, 0.01), 0.04), xform=T(PP) @ Ry(-0.5) @ T((0, 0, 0.03)) @ S(0.9 * k),
               color=(0.4, 0.8, 1.2), glow=1.0)
    G.flush(img, m, s3)
    if 4.2 < u < 7.0:                                   # gạch chéo công tắc
        x, y, z = cam.p(SW_P)
        if z > 0:
            a = seg(u, 4.4, 4.7)
            draw_line(img, (x - 110, y - 110), (x + 110, y + 110), (1.0, 0.2, 0.2), 16, a)
            draw_line(img, (x + 110, y - 110), (x - 110, y + 110), (1.0, 0.2, 0.2), 16, a)
    steps = [("close the valve", 1.4), ("open doors & windows", 2.9), ("no switches, no flames", 4.2),
             ("go outside, then call", 7.2)]
    for i, (txt, t0) in enumerate(steps):
        active = u >= t0
        im = step(i + 1, txt, 36, active=active)
        pop_in(img, im, CX, 400 + 92 * i, u, t0)
    if u > 9.2:
        slam(img, badge("114", 84), CX, 1380, u, 9.4)
    return None


# =====================================================================  KHUNG 10 — đầu báo đặt thấp + câu hỏi
DET_P = np.array([-G.ROOM_X + 0.05, 0.30, 0.3])


def khung10(img, add, u, D):
    cam = kitchen_cam(u, [(0.0, (0.9, 0.9, 2.8), (-1.6, 0.35, 0.1)),
                          (4.4, (0.6, 0.8, 2.4), (-1.7, 0.35, 0.2)),
                          (5.4, (0.4, 1.4, 1.8), (-0.9, 1.15, -1.4)),
                          (D, (0.2, 1.3, 1.3), (-0.9, 1.2, -1.5))])
    m, s3 = G.scene(cam, 2, 30)
    dark = seg(u, 4.6, 5.6)
    G.draw_kitchen(m, s3, add, light=1 - dark)
    h = 0.05 + 0.33 * G.smooth(seg(u, 0.3, 2.8))
    G.draw_gas_layer(m, s3, add, h, u=u, a=1 - 0.5 * dark)
    m.draw(G.detector_mesh(), xform=T(DET_P) @ Ry(math.pi / 2), color=(0.92, 0.92, 0.9), metal=0.2)
    alarm = h > 0.30
    if alarm:
        bl = 1.0 if int(u * 4) % 2 == 0 else 0.2
        s3.glow(add, DET_P + (0.06, 0.03, 0), 0.35, np.array([1.3, 0.15, 0.1]) * bl)
    P = G.switch_parts()
    m.draw(P["plate"], xform=T(SW_P) @ S(0.09), color=(0.95, 0.95, 0.93), metal=0.1)
    m.draw(P["rocker"], xform=T(SW_P + (0, 0, 0.012)) @ S(0.09), color=(0.85, 0.85, 0.83), metal=0.1)
    G.flush(img, m, s3)
    if dark > 0:
        img.put(RECT, W / 2, H / 2, W / 2, H / 2, (0.0, 0.0, 0.02), 0.55 * dark)
        x, y, z = cam.p(SW_P)
        if z > 0:
            add_glow(add, x, y, 200, (0.25 * dark, 0.22 * dark, 0.12 * dark))
    G.chip_at(img, cam, DET_P, "LPG detector: mount LOW", u, 1.4, 4.5, dx=120, dy=-150, fg=(200, 40, 40), size=40)
    if u > 5.4:
        pop_in(img, zigzag("SWITCH ON THE LIGHT?", "", 58, 50, width=880), CX, 520, u, 5.8)
        slam(img, extrude("?", 220), CX, 1300, u, 7.6)
    return impact_shake(u, 7.65, 5.0)
