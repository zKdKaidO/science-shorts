"""Khung 7–13: sóng trung · sóng ngắn · sóng cực ngắn · vi ba · hồng ngoại · tử ngoại · tổng kết.
Mỗi khung 7–12 có thước nhỏ "bạn đang ở đây" ở phía trên (dải đang nói sáng lên)."""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, W, H, add_glow, circle, line as draw_line, size_of
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, MUTED, ZONE_LOW, ZONE_TOP
from core.khong_gian import Cam3, cam_path, look_at
from core.the_chu import (GREEN, chip, extrude, formula_card, frame_box, note, pop_in, ribbon, slam, slide, wipe,
                          zigzag)
from core.typography import count, line
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, lathe, sphere_mesh
from core.engine import seg
import the_gioi as G
from canh_a import FORM_Y, LOW, TOP, T, S, Rz, chip_at, flush, on_screen, scene

BAR_Y = TOP + 120          # thước nhỏ "bạn đang ở đây"


def here(img, add, u, key):
    G.spectrum_bar(img, add, u, 90, 990, BAR_Y, 30, t0=0.0, light=key, labels=False, a=seg(u, 0.0, 0.4))


def ray(s3, add, pts, k, col, u, lam=0.32, amp=0.07, px=4.0, a=1.0):
    """Tia sóng gấp khúc qua các điểm pts; k = 0..1 phần đã đi. Vẽ dạng sợi sóng nhỏ, đầu tia phát sáng."""
    pts = [np.asarray(p, float) for p in pts]
    L = [np.linalg.norm(b - a_) for a_, b in zip(pts, pts[1:])]
    tot, go = sum(L), k * sum(L)
    for (p0, p1), l in zip(zip(pts, pts[1:]), L):
        if go <= 0:
            break
        f = min(1.0, go / l)
        d = p1 - p0
        up = np.cross(d, (0, 0, 1.0))
        up = up / (np.linalg.norm(up) + 1e-9)
        G.wave_strip(s3, add, p0, p0 + d * f, lam, amp, u, col, a=a, px=px, up=up, n=max(30, int(60 * l)),
                     glow=f < 1.0)
        go -= l
    return tot


def stars(add, a, seed=3):
    if a <= 0:
        return
    rng = np.random.default_rng(seed)
    for x, y, s in zip(rng.uniform(0, W, 90), rng.uniform(250, 1250, 90), rng.uniform(4, 12, 90)):
        add_glow(add, x, y, s, np.array([0.8, 0.85, 1.0]) * 0.5 * a)


def receiver(m, s3, add, ang, col=(0.9, 0.55, 0.25), a=1.0, lit=0.0):
    """Ngôi nhà nhỏ có radio (khối hộp + mái) đặt trên mặt đất."""
    p = G.surf(ang, G.EARTH_R + 0.18) + (0, 0, 0.8)
    m.draw(box_mesh((0.42, 0.34, 0.42), 0.03), xform=T(p) @ Rz(-ang), color=col, alpha=a)
    m.draw(box_mesh((0.5, 0.08, 0.5), 0.02), xform=T(p) @ Rz(-ang) @ T((0, 0.21, 0)), color=(0.55, 0.2, 0.18),
           alpha=a)
    if lit > 0:
        s3.glow(add, p, 0.9, np.array([1.3, 1.1, 0.5]) * lit * a)
    return p


# =====================================================================  KHUNG 7 — sóng trung
T7_NIGHT = 8.6


def khung7(img, add, u, D):
    night = in_out_cubic(seg(u, T7_NIGHT - 0.3, T7_NIGHT + 0.4))
    cam = cam_path(u, [(0.0, look_at((-1.0, -0.2, 14.0), (0.0, -0.4, 0), 40, sy=120)),
                       (T7_NIGHT, look_at((0.8, 0.3, 15.5), (0.6, -0.4, 0), 40, sy=120)),
                       (D, look_at((1.6, 0.6, 17.0), (1.0, -0.6, 0), 40, sy=120))])
    img.put(RECT, CX, H / 2, W / 2, H / 2, (0.0, 0.01, 0.04), 0.75 * night, z=0)
    stars(add, night)
    m, s3 = scene(cam, 8, 40)
    G.earth(img, s3, add, cam, spin=0.15 + u * 0.01, a=1.0,
            iono_col=(1.2, 0.55, 0.25) if night < 0.5 else (0.45, 0.65, 1.2), iono_a=0.55)
    top = G.tower(s3, -0.30, h=0.9)
    near = receiver(m, s3, add, -0.08)
    far = receiver(m, s3, add, 0.75, col=(0.4, 0.75, 0.95))
    if u > 0.4:                                           # sóng mặt đất tới nhà gần (bò sát mặt đất)
        th = np.linspace(-0.30, -0.08, 30)
        P = [G.surf(t, G.EARTH_R + 0.25) + (0, 0, 0.8) for t in th]
        ray(s3, add, P, seg(u, 0.6, 2.4), G.C_EM, u, lam=0.25, amp=0.05, a=1 - 0.6 * night)
    if night < 1:                                         # ban ngày: tia lên trời bị hấp thụ
        apex = G.surf(0.05, G.IONO_R) + (0, 0, 0.6)
        for i in range(3):
            t0 = 4.4 + i * 1.2
            k = seg(u, t0, t0 + 1.0)
            if 0 < k:
                ray(s3, add, [top, apex], k, G.C_EM, u, a=(1 - seg(u, t0 + 1.0, t0 + 1.4)) * (1 - night))
                if k >= 1:
                    s3.glow(add, apex, 1.4, np.array([1.3, 0.5, 0.2]) * (1 - seg(u, t0 + 1.0, t0 + 1.6)))
    if night > 0:                                         # ban đêm: phản xạ xuống đài ở xa
        apex = G.surf(0.22, G.IONO_R) + (0, 0, 0.6)
        k = seg(u, T7_NIGHT + 0.6, T7_NIGHT + 3.2)
        ray(s3, add, [top, apex, far], k, G.C_EM, u, a=night)
        if k >= 0.999:
            s3.glow(add, far, 1.2, np.array([1.3, 1.1, 0.5]) * (0.6 + 0.4 * math.sin(u * 10)))
            s3.glow(add, apex, 0.9, np.array([0.5, 0.8, 1.3]) * 0.6)
    flush(img, m, s3)
    here(img, add, u, "mw")
    line(img, "100 m – 1 km", CX, BAR_Y + 60, u, 0.3, None, style="label", color=MUTED)
    wipe(img, ribbon("MEDIUM WAVES", 58), CX, TOP, u, 0.2)
    chip_at(img, cam, top, "AM radio", u, 3.4, dy=-80, size=42)
    if night < 0.5:
        chip_at(img, cam, near, "nearby: OK", u, 7.6, T7_NIGHT - 0.2, dy=-80, size=36, fg=GREEN)
        slide(img, chip("day: absorbed", 46, angle=-2), CX, LOW, u, 5.8, T7_NIGHT - 0.2, frm=-1)
    else:
        chip_at(img, cam, far, "far away!", u, 12.6, dy=-80, size=38, fg=GREEN)
        slide(img, chip("night: reflected", 46, fg=(40, 80, 170), angle=2), CX, LOW, u, 9.8, frm=1)
    return 0.0, 0.0


# =====================================================================  KHUNG 8 — sóng ngắn
def khung8(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.0, -2.5, 19.0), (0.0, -2.0, 0), 40, sy=150)),
                       (D, look_at((-1.0, -3.5, 23.0), (0.0, -3.0, 0), 40, sy=150))])
    m, s3 = scene(cam, 10, 50)
    G.earth(img, s3, add, cam, spin=0.4 + u * 0.015, iono_a=0.6)
    a0 = -1.25
    pts = [G.tower(s3, a0, h=0.7)]
    n_hop = 6
    step = 2.5 / n_hop
    for i in range(n_hop):                                 # trời – đất – trời – đất ...
        pts.append(G.surf(a0 + step * (i + 0.5), G.IONO_R) + (0, 0, 0.6))
        pts.append(G.surf(a0 + step * (i + 1), G.EARTH_R + 0.05) + (0, 0, 0.8))
    k = seg(u, 2.2, 9.0)
    tot = ray(s3, add, pts, k, G.C_EM, u, lam=0.4, amp=0.09, px=4.5)
    # chớp sáng ở từng điểm nảy đã đi qua
    L = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])])] / tot
    hits = 0
    for i, (p, f) in enumerate(zip(pts[1:], L[1:])):
        if k >= f:
            hits += 1
            s3.glow(add, p, 0.8, (np.array([0.5, 0.8, 1.3]) if i % 2 == 0 else np.array([1.2, 1.0, 0.5]))
                    * (0.4 + 0.6 * math.exp(-(u - (2.2 + 6.8 * f)) * 2)))
    ship = pts[-1]
    m.draw(box_mesh((0.7, 0.18, 0.3), 0.04), xform=T(ship + (0, 0.1, 0)) @ Rz(-(a0 + 2.5)), color=(0.9, 0.9, 0.95))
    m.draw(box_mesh((0.25, 0.22, 0.2), 0.03), xform=T(ship) @ Rz(-(a0 + 2.5)) @ T((0, 0.3, 0)),
           color=(0.85, 0.3, 0.25))
    flush(img, m, s3)
    here(img, add, u, "sw")
    line(img, "10 m – 100 m", CX, BAR_Y + 60, u, 0.3, None, style="label", color=MUTED)
    wipe(img, ribbon("SHORT WAVES", 58), CX, TOP, u, 0.2)
    if u > 2.4:
        line(img, f"bounces: {hits}", 830, BAR_Y + 150, u, 2.4, None, style="h2", color=(255, 220, 120))
    pop_in(img, note("sky ↔ ground", 46, w=400, h=130, angle=-3), 300, BAR_Y + 170, u, 2.4, 6.6)
    chip_at(img, cam, ship, "ship", u, 10.9, dy=-70, size=38)
    pop_in(img, chip("international radio", 44), CX, LOW - 260, u, 10.0)
    pop_in(img, chip("ships at sea", 44, angle=-2), CX, LOW - 130, u, 10.9)
    pop_in(img, chip("ham radio", 44, angle=2), CX, LOW, u, 11.7)
    return 0.0, 0.0


# =====================================================================  KHUNG 9 — sóng cực ngắn
@lru_cache(maxsize=1)
def sat_meshes():
    body = box_mesh((0.5, 0.5, 0.5), 0.04)
    panel = box_mesh((1.3, 0.04, 0.5), 0.01)
    dish = lathe(((0.0, 0.0), (0.25, 0.04), (0.45, 0.14), (0.5, 0.2)), 28)
    hill = lathe(((0.0, 1.5), (0.5, 1.2), (1.1, 0.5), (1.7, 0.0)), 36)
    return body, panel, dish, hill


def satellite(m, s3, add, p, u):
    body, panel, dish, _ = sat_meshes()
    R = Rz(0.2 * math.sin(u * 0.6))
    m.draw(body, xform=T(p) @ R, color=(0.9, 0.75, 0.35), metal=0.8)
    for sg in (-1, 1):
        m.draw(panel, xform=T(p) @ R @ T((sg * 1.0, 0, 0)), color=(0.15, 0.25, 0.6), metal=0.6)
    m.draw(dish, xform=T(p) @ R @ T((0, -0.25, 0)) @ np.diag([1, -1, 1, 1]).astype(np.float32),
           color=(0.9, 0.92, 0.95))


def khung9(img, add, u, D):
    if u < 5.0:
        cam = cam_path(u, [(0.0, look_at((0.0, 1.5, 15.0), (0.0, 1.8, 0), 40, sy=100)),
                           (5.0, look_at((1.5, 2.5, 16.5), (0.0, 2.2, 0), 40, sy=100))])
        m, s3 = scene(cam, 10, 50)
        G.earth(img, s3, add, cam, spin=0.8 + u * 0.01, iono_a=0.5)
        top = G.tower(s3, 0.0, h=0.9)
        sat = np.array([0.0, 4.6, 0.8])
        satellite(m, s3, add, sat, u)
        for i in range(2):
            t0 = 1.6 + i * 1.5
            ray(s3, add, [top, sat], seg(u, t0, t0 + 1.2), G.C_EM, u, lam=0.3, amp=0.07,
                a=1 - seg(u, 4.6, 5.0))
        s3.glow(add, G.surf(0.0, G.IONO_R) + (0, 0, 0.6), 0.9, np.array([0.5, 0.8, 1.3]) * seg(u, 2.6, 3.0)
                * (1 - seg(u, 3.4, 4.2)))
        flush(img, m, s3)
        pop_in(img, note("passes straight through", 44, w=520, h=130, angle=-3), CX, LOW - 80, u, 2.6, 4.9)
        chip_at(img, cam, sat, "satellite", u, 2.9, 4.9, dx=0, dy=-110, size=38)
    else:                                                     # thành phố: đi thẳng, bị đồi chắn
        cam = cam_path(u, [(5.0, look_at((-1.0, 3.0, 11.0), (0.0, 0.4, 0), 40, sy=60)),
                           (D, look_at((1.2, 3.6, 12.0), (0.0, 0.6, 0), 40, sy=60))])
        m, s3 = scene(cam, 8, 40)
        _, _, dish, hill = sat_meshes()
        m.draw(box_mesh((14.0, 0.2, 6.0), 0.02), xform=T((0, -0.1, -1.5)), color=(0.18, 0.26, 0.22))
        m.draw(hill, xform=T((1.5, 0.0, -0.3)) @ S((1.1, 1.25, 1.0)), color=(0.25, 0.45, 0.3))
        rng = np.random.default_rng(7)
        for i in range(9):                                    # vài toà nhà
            x = -5.0 + i * 0.75
            h = rng.uniform(0.5, 1.6)
            m.draw(box_mesh((0.55, h, 0.55), 0.03), xform=T((x, h / 2, -1.8 + rng.uniform(-0.4, 0.4))),
                   color=(0.55, 0.6, 0.7), metal=0.3)
        tw = np.array([-3.5, 2.6, 0.0])
        m.draw(cylinder_mesh(0.07, 2.6, 10), xform=T((-3.5, 1.3, 0.0)), color=(0.85, 0.85, 0.9))
        s3.sphere(tw, 0.1, (1.3, 0.3, 0.3))
        targets = [((-1.0, 0.5, 1.0), "FM"), ((-0.2, 0.2, 0.6), "TV"), ((0.6, 0.15, 1.5), "mobile")]
        for i, (p, lab) in enumerate(targets):
            t0 = 6.0 + i * 0.7
            ray(s3, add, [tw, np.array(p)], seg(u, t0, t0 + 0.6), G.C_EM, u, lam=0.25, amp=0.05)
            if u > t0 + 0.6:
                s3.glow(add, np.array(p), 0.5, np.array([1.3, 1.1, 0.5]) * (0.6 + 0.3 * math.sin(u * 8 + i)))
        behind = np.array([4.5, 0.3, -0.3])                   # sau đồi: tia thẳng bị chặn
        k = seg(u, 8.3, 9.3)
        stop = np.array([1.25, 1.5, -0.3])
        ray(s3, add, [tw, stop], k, G.C_EM, u, lam=0.25, amp=0.05)
        if k >= 1:
            s3.glow(add, stop, 0.9, np.array([1.3, 0.4, 0.3]) * (0.5 + 0.5 * math.sin(u * 12)))
        m.draw(box_mesh((0.5, 0.4, 0.5), 0.03), xform=T(behind), color=(0.85, 0.55, 0.3))
        flush(img, m, s3)
        for i, (p, lab) in enumerate(targets):
            chip_at(img, cam, np.array(p), lab, u, 6.6 + 0.6 * i, dy=-70, size=38)
        chip_at(img, cam, behind, "blocked", u, 9.4, dy=-80, size=36, fg=(176, 22, 30))
        pop_in(img, chip("line of sight", 46, fg=GREEN, angle=-2), CX, LOW, u, 5.2)
    here(img, add, u, "vhf")
    line(img, "< 10 m", CX, BAR_Y + 60, u, 0.3, None, style="label", color=MUTED)
    wipe(img, ribbon("ULTRA-SHORT WAVES", 54), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 10 — vi ba
T10_MOL, T10_RADAR = 8.4, 12.2


@lru_cache(maxsize=1)
def oven_meshes():
    shell = box_mesh((4.6, 2.6, 2.6), 0.12)
    plate = cylinder_mesh(1.0, 0.06, 40)
    bowl = lathe(((0.0, 0.0), (0.45, 0.02), (0.75, 0.25), (0.85, 0.6)), 36)
    dish = lathe(((0.0, 0.0), (0.6, 0.08), (1.1, 0.32), (1.45, 0.62)), 40)
    return shell, plate, bowl, dish


def water(m, s3, p, rot, scale=1.0, heat=0.0, a=1.0):
    """Phân tử H2O: O đỏ, 2 H trắng; heat 0..1 làm phát sáng cam."""
    c = math.cos(rot), math.sin(rot)
    m.draw(sphere_mesh(0.42 * scale, 24), xform=T(p), color=(0.9 + 0.4 * heat, 0.2 + 0.4 * heat, 0.2), alpha=a,
           glow=0.5 * heat)
    for sg in (-1, 1):
        ang = rot + sg * 0.91
        q = np.asarray(p) + np.array([math.cos(ang - math.pi / 2), math.sin(ang - math.pi / 2), 0]) * 0.5 * scale
        m.draw(sphere_mesh(0.26 * scale, 20), xform=T(q), color=(0.95, 0.95, 1.0), alpha=a)


def khung10(img, add, u, D):
    shell, plate, bowl, dish = oven_meshes()
    if u < T10_MOL:
        cam = cam_path(u, [(0.0, look_at((1.5, 3.0, 15.0), (0, 0, 0), 38, sy=60)),
                           (T10_MOL, look_at((-1.5, 2.2, 13.0), (0, 0, 0), 38, sy=60))])
        m, s3 = scene(cam, 6, 30)
        m.draw(box_mesh((4.6, 0.12, 2.6), 0.04), xform=T((0, -1.25, 0)), color=(0.7, 0.72, 0.78), metal=0.4)
        m.draw(box_mesh((0.12, 2.6, 2.6), 0.04), xform=T((-2.3, 0, 0)), color=(0.7, 0.72, 0.78), metal=0.4)
        m.draw(box_mesh((0.12, 2.6, 2.6), 0.04), xform=T((2.3, 0, 0)), color=(0.7, 0.72, 0.78), metal=0.4)
        m.draw(box_mesh((4.6, 2.6, 0.12), 0.04), xform=T((0, 0, -1.3)), color=(0.6, 0.62, 0.68), metal=0.4)
        m.draw(plate, xform=T((0, -1.15, 0)), color=(0.8, 0.85, 0.9), alpha=0.6, metal=0.3)
        heat = seg(u, 4.0, 8.0)
        m.draw(bowl, xform=T((0, -1.1, 0)), color=(0.95, 0.95, 0.92))
        m.draw(cylinder_mesh(0.78, 0.1, 36), xform=T((0, -0.55, 0)), color=(0.9, 0.5 + 0.2 * heat, 0.2))
        for i in range(5):                                   # hơi nước bốc lên
            ph = (u * 0.35 + i / 5) % 1.0
            s3.glow(add, (0.3 * math.sin(i * 2.1 + u), -0.4 + 1.6 * ph, 0.2), 0.5,
                    np.array([0.9, 0.9, 1.0]) * 0.35 * heat * (1 - ph))
        # sóng dừng giữa hai thành lò
        ka = seg(u, 3.4, 4.0)
        xs = np.linspace(-2.2, 2.2, 200)
        lam = 2.2                                            # hiển thị: hai thành cách 2λ
        env = np.sin(2 * math.pi * (xs + 2.2) / lam)
        for z in (0.6,):
            P = np.stack([xs, 0.4 + 0.55 * env * math.cos(u * 9), np.full_like(xs, z)], 1)
            s3.strip(P, G.C_EM, px=5, a=ka)
            s3.strip(P * (1, 1, 1) + (0, 0, 0), G.C_EM, px=12, a=0.15 * ka)
        flush(img, m, s3)
        if u > 5.0:                                         # thước 12 cm = một bước sóng
            k = seg(u, 5.0, 5.6)
            p0, p1 = cam.p((-2.2, 1.35, 0.6)), cam.p((-2.2 + lam * k, 1.35, 0.6))
            draw_line(img, p0[:2], p1[:2], (1.3, 1.1, 0.5), 5, k)
            for q in (p0, p1):
                draw_line(img, (q[0], q[1] - 16), (q[0], q[1] + 16), (1.3, 1.1, 0.5), 4, k)
            line(img, "≈ 12 cm", (p0[0] + p1[0]) / 2, p0[1] - 45, u, 5.4, T10_MOL, style="h2", color=(255, 220, 120))
        pop_in(img, formula_card("λ = c / f ≈ 12 cm", 56, label="f = 2.45 GHz"), CX, LOW, u, 6.0, T10_MOL)
    elif u < T10_RADAR:
        cam = cam_path(u, [(T10_MOL, Cam3((0, 0, 0), yaw=0.2, pitch=0.15, dist=12.0, fov=38, sy=120)),
                           (T10_RADAR, Cam3((0, 0, 0), yaw=-0.25, pitch=0.2, dist=12.5, fov=38, sy=120))])
        m, s3 = scene(cam, 6, 30)
        f = 2.0                                              # tần số hiển thị (rất chậm so với 2,45 GHz)
        Esign = math.sin(2 * math.pi * f * (u - T10_MOL) * 0.5)
        heat = seg(u, 9.5, 12.0)
        rot = 0.9 * Esign
        water(m, s3, (0, 0, 0), rot, 1.4, heat * 0.6)
        rng = np.random.default_rng(2)
        for i in range(10):
            p = rng.uniform((-3.5, -3.0, -2.5), (3.5, 1.6, 0.5))
            if np.linalg.norm(p[:2]) < 1.8:
                continue
            water(m, s3, p, rot + rng.uniform(-0.4, 0.4) + 0.3 * math.sin(u * 13 + i), 0.9, heat)
        from thu_vien_3d.hinh_hoc import arrow3d
        m.draw(arrow3d((-3.0, -0.4, 1.2), (-3.0, -0.4 + 2.2 * Esign + 1e-3, 1.2), 0.08, 0.35, 0.2),
               color=G.C_E, glow=0.5)
        s3.glow(add, (0, 0, 0), 2.5, np.array([1.3, 0.6, 0.2]) * 0.35 * heat)
        flush(img, m, s3)
        chip_at(img, cam, (-3.0, 2.4, 1.2), "E flips", u, T10_MOL + 0.3, dy=-20, fg=(200, 40, 40), size=38)
        count(img, 0, 2.45, CX, FORM_Y + 110, u, T10_MOL + 0.2, dur=1.0, decimals=2, unit="billion / s", style="h1")
        line(img, "flips of E", CX, FORM_Y + 185, u, T10_MOL + 0.2, None, style="label", color=MUTED)
        pop_in(img, chip("molecules spin → heat", 46, angle=-2), CX, LOW, u, 9.9)
    else:
        cam = cam_path(u, [(T10_RADAR, look_at((0.0, 2.0, 16.0), (0, 1.2, 0), 38, sy=60)),
                           (D, look_at((1.5, 2.4, 16.5), (0, 1.2, 0), 38, sy=60))])
        m, s3 = scene(cam, 8, 40)
        sp = u * 0.8
        pr = np.array([-2.0, 0.6, 0.0])
        m.draw(cylinder_mesh(0.12, 1.2, 12), xform=T((-2.0, 0.0, 0.0)), color=(0.6, 0.62, 0.7))
        Rdir = Rz(-1.1) @ np.array([[math.cos(sp), 0, math.sin(sp), 0], [0, 1, 0, 0], [-math.sin(sp), 0,
                                    math.cos(sp), 0], [0, 0, 0, 1]], np.float32)
        m.draw(dish, xform=T(pr + (0, 0.7, 0)) @ Rdir, color=(0.92, 0.94, 0.97), metal=0.4)
        # router + vòng Wi-Fi
        rp = np.array([2.4, 0.2, 0.0])
        m.draw(box_mesh((1.3, 0.28, 0.85), 0.06), xform=T(rp), color=(0.92, 0.93, 0.96), metal=0.2)
        for dx in (-0.45, 0.45):
            m.draw(cylinder_mesh(0.05, 0.9, 10), xform=T(rp + (dx, 0.55, -0.3)), color=(0.25, 0.26, 0.3))
        for r in range(4):
            ph = (u * 0.9 + r / 4) % 1.0
            th = np.linspace(0.3, math.pi - 0.3, 40)
            R = 0.6 + 2.0 * ph
            s3.strip(np.stack([rp[0] + R * np.cos(th), rp[1] + 0.4 + R * np.sin(th), np.zeros_like(th)], 1),
                     np.array([0.25, 0.95, 0.85]), px=4, a=(1 - ph) * seg(u, 13.0, 13.4))
        # xung radar
        for i in range(2):
            ph = (u * 0.6 + i / 2) % 1.0
            p0 = pr + (0, 0.9, 0)
            G.wave_strip(s3, add, p0, p0 + (-1.0 - 3.0 * ph, 2.0 + 3.0 * ph, -1.0), 0.3, 0.08, u,
                         np.array([0.25, 0.95, 0.85]), a=(1 - ph) * seg(u, 12.4, 12.8), px=4)
        flush(img, m, s3)
        chip_at(img, cam, pr + (0, -0.6, 0), "radar", u, 12.3, dy=40, size=42)
        chip_at(img, cam, rp + (0, -0.4, 0), "Wi-Fi", u, 12.9, dy=60, size=42)
        pop_in(img, frame_box("MICROWAVES", "cm-long waves", 58, 50), CX, LOW + 20, u, 13.7)
    here(img, add, u, "micro")
    line(img, "≈ 1 mm – 30 cm", CX, BAR_Y + 60, u, 0.3, None, style="label", color=MUTED)
    wipe(img, ribbon("MICROWAVES", 58), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 11 — hồng ngoại
T11_THERM = 7.2


def thermal(c, temp, th):
    """Pha màu bình thường -> bảng màu camera nhiệt (lạnh: tím than, nóng: vàng trắng)."""
    pal = [(0.0, (0.05, 0.02, 0.25)), (0.35, (0.45, 0.05, 0.55)), (0.6, (1.0, 0.3, 0.1)), (0.85, (1.3, 0.9, 0.2)),
           (1.0, (1.5, 1.4, 1.1))]
    for (a, ca), (b, cb) in zip(pal, pal[1:]):
        if temp <= b:
            k = (temp - a) / (b - a)
            tc = np.array(ca) + (np.array(cb) - np.array(ca)) * k
            break
    return np.array(c) * (1 - th) + tc * th


def khung11(img, add, u, D):
    th = seg(u, T11_THERM, T11_THERM + 0.6)
    cam = cam_path(u, [(0.0, look_at((3.0, 3.6, 13.0), (0, 0.8, 0), 40, sy=80)),
                       (T11_THERM, look_at((-1.5, 3.4, 12.5), (0, 0.8, 0), 40, sy=80)),
                       (D, look_at((-2.5, 3.0, 11.5), (0.5, 1.0, 0), 40, sy=80))])
    m, s3 = scene(cam, 8, 40)
    heater_on = seg(u, 8.3, 8.9)
    objs = [  # (mesh, xform, màu thường, nhiệt độ 0..1, tâm phát)
        (box_mesh((9.0, 0.2, 5.0), 0.02), T((0, -0.1, 0)), (0.45, 0.35, 0.28), 0.25, None),
        (box_mesh((9.0, 4.5, 0.2), 0.02), T((0, 2.2, -2.5)), (0.75, 0.75, 0.72), 0.2, None),
        (box_mesh((2.6, 0.9, 1.1), 0.12), T((-2.2, 0.45, -1.4)), (0.3, 0.45, 0.6), 0.3, None),       # sofa
        (box_mesh((1.4, 0.7, 1.0), 0.05), T((0.3, 0.35, 0.4)), (0.55, 0.4, 0.28), 0.3, None),          # bàn
        (lathe(((0.0, 0.0), (0.22, 0.0), (0.24, 0.45), (0.0, 0.45)), 24), T((0.4, 0.7, 0.4)),
         (0.95, 0.95, 0.95), 0.9, (0.4, 1.0, 0.4)),                                                  # cốc trà nóng
        (box_mesh((0.9, 1.6, 0.3), 0.05), T((-4.0, 0.8, -1.8)), (0.25, 0.25, 0.28), 0.25 + 0.75 * heater_on,
         (-4.0, 0.9, -1.6)),                                                                        # đèn sưởi
        (box_mesh((2.4, 1.4, 0.12), 0.04), T((2.6, 1.9, -2.35)), (0.08, 0.08, 0.1), 0.35, None),       # ti vi
    ]
    for mesh, xf, col, temp, _ in objs:
        m.draw(mesh, xform=xf, color=tuple(thermal(col, temp, th)), glow=0.6 * th * temp)
    if heater_on > 0:                                       # thanh sưởi đỏ rực
        for j in range(3):
            s3.line((-4.35, 0.5 + 0.35 * j, -1.6), (-3.65, 0.5 + 0.35 * j, -1.6), (1.5, 0.4, 0.15), px=7,
                    a=heater_on)
        s3.glow(add, (-4.0, 0.9, -1.4), 2.4, np.array([1.3, 0.4, 0.1]) * 0.5 * heater_on)
    # mọi vật phát hồng ngoại: vòng lan toả, vật nóng phát mạnh hơn
    if 2.0 < u < T11_THERM + 0.5:
        ka = seg(u, 2.0, 2.6) * (1 - seg(u, T11_THERM, T11_THERM + 0.5))
        for p, strength in (((0.4, 1.0, 0.4), 1.0), ((-2.2, 1.0, -1.0), 0.35), ((0.3, 0.8, 0.9), 0.3)):
            for r in range(3):
                ph = (u * (0.5 + 0.6 * strength) + r / 3) % 1.0
                thh = np.linspace(0, 2 * math.pi, 48)
                R = 0.3 + (0.6 + 1.4 * strength) * ph
                s3.strip(np.stack([p[0] + R * np.cos(thh), p[1] + R * np.sin(thh), np.full_like(thh, p[2] + 0.3)], 1),
                         np.array([1.3, 0.35, 0.2]), px=2 + 3 * strength, a=0.7 * ka * strength * (1 - ph))
    # điều khiển: chớp hồng ngoại -> ti vi bật
    rp = np.array([1.2, 0.85, 1.6])
    m.draw(box_mesh((0.18, 0.08, 0.6), 0.03), xform=T(rp), color=tuple(thermal((0.15, 0.15, 0.18), 0.35, th)))
    if u > 9.4:
        k = seg(u, 10.6, 11.6)
        tv = np.array([2.6, 1.9, -2.25])
        for i in range(4):
            f = k - i * 0.12
            if 0 < f < 1:
                s3.glow(add, rp + (tv - rp) * f, 0.4, np.array([1.3, 0.25, 0.2]) * 0.8)
        if k >= 1:
            s3.quads([[tv + (-1.1, -0.6, 0.08), tv + (1.1, -0.6, 0.08), tv + (1.1, 0.6, 0.08),
                       tv + (-1.1, 0.6, 0.08)]], (0.4, 0.75, 1.3), a=seg(u, 11.6, 12.0), glow=0.8)
    flush(img, m, s3)
    here(img, add, u, "ir")
    line(img, "≈ 1 µm – 1 mm", CX, BAR_Y + 60, u, 0.3, None, style="label", color=MUTED)
    wipe(img, ribbon("INFRARED", 58), CX, TOP, u, 0.2)
    pop_in(img, note("hotter → stronger IR", 44, w=500, h=130, angle=-3), CX, FORM_Y + 60, u, 4.9, T11_THERM)
    pop_in(img, chip("thermal camera", 46, angle=-2), CX, LOW, u, 7.4, 8.4)
    chip_at(img, cam, (-4.0, 1.8, -1.6), "heater", u, 8.4, dy=-60, size=40)
    chip_at(img, cam, rp, "TV remote", u, 9.4, dy=60, size=38)
    pop_in(img, chip("invisible to the eye", 44, fg=(40, 80, 170), angle=2), CX, LOW, u, 11.7)
    return 0.0, 0.0


# =====================================================================  KHUNG 12 — tử ngoại
T12_LAB, T12_OZONE = 3.6, 10.5
C_UV = np.array([0.75, 0.35, 1.35])


def khung12(img, add, u, D):
    if u < T12_LAB:                                           # thước lớn: trượt qua cầu vồng sang tử ngoại
        k = in_out_cubic(seg(u, 0.4, 3.0))
        zoom_l, zoom_r = -5.6 - 0.6 * k, -6.9 - 0.6 * k        # cửa sổ log λ đang xem
        x0, x1, y = 70, 1010, 960
        n = 120
        for i in range(n):
            lg = zoom_l + (zoom_r - zoom_l) * (i + 0.5) / n
            col = G.band_color(lg)
            img.put(RECT, x0 + (x1 - x0) * (i + 0.5) / n, y, (x1 - x0) / n / 2 + 0.6, 120, col, 1.0, z=0)
        xs = np.linspace(x0, x1, 300)                          # sợi sóng bước sóng ngắn dần
        lgs = zoom_l + (zoom_r - zoom_l) * (xs - x0) / (x1 - x0)
        lam_px = 120 * 10 ** ((lgs + 6.12) * 0.9)
        ph = np.r_[0, np.cumsum(2 * math.pi * np.diff(xs) / lam_px[1:])] - u * 8
        pts = list(zip(xs, y - 220 + 50 * np.sin(ph)))
        for p, q in zip(pts, pts[1:]):
            draw_line(img, p, q, (1.2, 1.2, 1.3), 4, 1.0)
        bx = x0 + (x1 - x0) * (-6.42 - zoom_l) / (zoom_r - zoom_l)   # ranh giới tím | tử ngoại
        if x0 < bx < x1:
            draw_line(img, (bx, y - 150), (bx, y + 150), (1.0, 1.0, 1.0), 3, 1.0)
            line(img, "violet | UV", bx, y + 200, u, 1.6, None, style="label", color=(220, 200, 255))
        line(img, "visible light", 300, y - 360, u, 0.3, 2.4, style="h2", color=(255, 240, 200))
        pop_in(img, chip("ULTRAVIOLET", 50, fg=(110, 40, 190)), 760, y - 360, u, 2.9)
        cam = None
    elif u < T12_OZONE:
        cam = cam_path(u, [(T12_LAB, look_at((0.0, 3.2, 11.5), (0, 0.9, 0), 38, sy=100)),
                           (T12_OZONE, look_at((-2.0, 2.8, 11.0), (0, 0.9, 0), 38, sy=100))])
        m, s3 = scene(cam, 8, 40)
        ka = seg(u, T12_LAB, T12_LAB + 0.4)
        m.draw(box_mesh((9.0, 0.2, 5.0), 0.04), xform=T((0, -0.1, 0)), color=(0.2, 0.2, 0.26), alpha=ka)
        lamp = np.array([0.0, 2.3, -0.5])                      # đèn UV (ống dài)
        m.draw(cylinder_mesh(0.14, 6.0, 20), xform=T(lamp) @ Rz(math.pi / 2), color=(0.9, 0.7, 1.4), glow=1.0,
               alpha=ka)
        s3.glow(add, lamp, 4.0, C_UV * 0.35 * ka)
        s3.quads([[(-3.0, 0.01, -1.5), (3.0, 0.01, -1.5), (3.0, 0.01, 1.5), (-3.0, 0.01, 1.5)]][::-1],
                 C_UV * 0.25, a=0.5 * ka, glow=0.6)
        dish = np.array([-1.8, 0.05, 0.6])                    # đĩa vi khuẩn
        m.draw(cylinder_mesh(1.0, 0.12, 40), xform=T(dish), color=(0.85, 0.9, 0.95), alpha=0.5 * ka)
        rng = np.random.default_rng(5)
        dead = seg(u, 5.4, 6.2)
        for i in range(16):
            r, t = rng.uniform(0, 0.8), rng.uniform(0, 2 * math.pi)
            p = dish + (r * math.cos(t), 0.15, r * math.sin(t))
            m.draw(sphere_mesh(0.09, 12), xform=T(p) @ S((1.6, 0.8, 0.8)),
                   color=tuple(np.array([0.3, 1.0, 0.4]) * (1 - dead) + np.array([0.25, 0.22, 0.2]) * dead),
                   alpha=ka)
        note_p = np.array([1.8, 0.03, 0.5])                   # tờ tiền: sợi phát quang
        m.draw(box_mesh((2.0, 0.02, 1.0), 0.01), xform=T(note_p), color=(0.55, 0.62, 0.55), alpha=ka)
        glowk = seg(u, 6.5, 7.0)
        for j in range(5):
            s3.line(note_p + (-0.8 + 0.35 * j, 0.03, -0.35), note_p + (-0.6 + 0.35 * j, 0.03, 0.35),
                    (0.3, 1.4, 1.0), px=4, a=glowk)
        s3.glow(add, note_p, 1.6, np.array([0.3, 1.2, 0.9]) * 0.35 * glowk)
        for i in range(6):                                    # tia UV từ đèn xuống
            x = -2.5 + i
            G.wave_strip(s3, add, lamp + (x, -0.2, 0), (x, 0.2, 0.6), 0.25, 0.05, u, C_UV, a=0.6 * ka, px=2.5,
                         glow=False)
        flush(img, m, s3)
        chip_at(img, cam, dish, "kills bacteria", u, 5.4, 8.1, dy=90, size=38)
        chip_at(img, cam, note_p, "fluorescence", u, 6.6, dy=90, size=38, fg=(20, 120, 100))
        pop_in(img, chip("vitamin D", 46, fg=GREEN, angle=-2), 300, LOW, u, 8.3)
        pop_in(img, chip("sunburn!", 46, angle=3), 780, LOW, u, 9.7)
    else:
        cam = cam_path(u, [(T12_OZONE, look_at((0.0, -1.0, 17.0), (0.0, -1.5, 0), 40, sy=150)),
                           (D, look_at((1.0, -1.0, 15.5), (0.0, -1.2, 0), 40, sy=150))])
        m, s3 = scene(cam, 10, 50)
        G.earth(img, s3, add, cam, spin=1.2 + u * 0.01, iono_col=(1.2, 0.7, 0.35), iono_a=0.55)
        for i in range(7):                                    # tia UV từ Mặt Trời: phần lớn dừng ở tầng ôzôn
            x = -3.0 + i
            top = np.array([x, 6.0, 0.6])
            hit = np.array([x, -G.EARTH_R + math.sqrt(max(0.0, G.IONO_R ** 2 - x * x)), 0.6])
            t0 = 10.8 + 0.2 * i
            k = seg(u, t0, t0 + 0.8)
            if i == 3:                                        # một phần nhỏ lọt xuống
                ground = np.array([x, -G.EARTH_R + math.sqrt(G.EARTH_R ** 2 - x * x), 0.6])
                ray(s3, add, [top, hit, ground], k, C_UV, u, lam=0.3, amp=0.05, a=0.6)
            else:
                ray(s3, add, [top, hit], k, C_UV, u, lam=0.3, amp=0.06)
                if k >= 1:
                    s3.glow(add, hit, 0.7, np.array([1.3, 0.8, 0.4]) * (0.5 + 0.3 * math.sin(u * 9 + i)))
        flush(img, m, s3)
        pop_in(img, frame_box("OZONE LAYER", "blocks most UV", 58, 50), CX, LOW, u, 11.4)
    here(img, add, u, "uv")
    line(img, "≈ 10 nm – 380 nm", CX, BAR_Y + 60, u, 0.3, None, style="label", color=MUTED)
    wipe(img, ribbon("ULTRAVIOLET", 58), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 13 — tổng kết
APPS = [("mw", "AM radio"), ("sw", "world radio"), ("vhf", "FM · TV · phone"), ("ir", "remote · heat"),
        ("vis", "light"), ("uv", "sterilize")]


def khung13(img, add, u, D):
    fade = 1 - seg(u, D - 0.8, D)
    y = 900
    X = G.spectrum_bar(img, add, u, 70, 860, y, 70, t0=0.0, a=fade, labels=False)
    if u > 0.3:                                               # một sợi sóng chạy suốt thước, cùng tốc độ
        xs = np.linspace(70, 860, 400)
        lg = G.LOG_L + (G.LOG_R - G.LOG_L) * (xs - 70) / 790
        lam_px = 260 * np.exp(-(xs - 70) / 790 * 4.2)
        ph = np.r_[0, np.cumsum(2 * math.pi * np.diff(xs) / lam_px[1:])] - u * 7
        pts = list(zip(xs, y - 170 + 45 * np.sin(ph)))
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            draw_line(img, p, q, G.band_color(lg[i]), 5, seg(u, 0.3, 1.0) * fade)
    for i, (key, app) in enumerate(APPS):                     # nhãn ứng dụng bay vào, so le trên/dưới
        l0, l1 = [(b[2], b[3]) for b in G.BANDS if b[0] == key][0]
        xc = X((l0 + l1) / 2)
        yy = y + 130 + 85 * (i % 3)
        xx = min(max(xc, 170), 900)
        k = seg(u, 1.0 + 0.35 * i, 1.4 + 0.35 * i) * fade
        draw_line(img, (xc, y + 40), (xc, yy - 25), (0.7, 0.72, 0.8), 2, k)
        pop_in(img, chip(app, 32, angle=(-2 if i % 2 else 2)), xx, yy, u, 1.0 + 0.35 * i, a=fade)
    # phần sau tử ngoại: tia X, gamma (dấu hỏi)
    for j, (lab, xx) in enumerate((("X-RAY ?", 930), ("GAMMA ?", 930))):
        t0 = 7.7 + 0.9 * j
        k = seg(u, t0, t0 + 0.4)
        img.put(RECT, 905 + 60 * j, y, 28, 35, (0.2, 0.2, 0.25), 0.9 * k * fade, z=6)
    pop_in(img, chip("X-RAY ?", 38, fg=(60, 60, 70), angle=-3), 860, y - 300, u, 7.7, a=fade)
    pop_in(img, chip("GAMMA ?", 38, fg=(60, 60, 70), angle=3), 860, y - 400, u, 8.6, a=fade)
    wipe(img, ribbon("SAME WAVE · SAME SPEED c", 46), CX, TOP, u, 0.2, a=fade)
    line(img, "only λ is different", CX, TOP + 110, u, 3.0, None, style="h2", color=(255, 220, 120), a=fade)
    pop_in(img, zigzag("NEXT VIDEO", "X-rays & gamma rays", 58, 48), CX, LOW, u, 9.1, a=fade)
    return 0.0, 0.0
