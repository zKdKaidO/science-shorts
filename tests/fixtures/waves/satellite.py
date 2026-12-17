import math
from functools import lru_cache
import numpy as np
from core.design_tokens import CX, MUTED
from core.khong_gian import cam_path, look_at
from core.the_chu import GREEN, chip, note, pop_in, ribbon, wipe
from core.typography import line
from geometry.hinh_hoc import box_mesh, cylinder_mesh, lathe
from core.engine import seg
from . import drawing as G
from .fields import LOW, TOP, T, S, Rz, chip_at, flush, scene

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
