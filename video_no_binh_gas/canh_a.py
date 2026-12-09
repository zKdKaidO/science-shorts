"""Khung 1–5: móc hai vụ nổ · gas lỏng trong bình · nặng hơn không khí · mùi cảnh báo · khoảng nồng độ cháy nổ.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.engine import RECT, add_glow, circle, line as draw_line
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, pop_in, ribbon, wipe
from core.typography import count, line as tline
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, lathe
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def kitchen_cam(u, keys, f=1.45):
    """Máy quay trong bếp; f > 1 lùi máy ra xa theo hướng nhìn (giữ góc nhìn)."""
    return cam_path(u, [(t, look_at(np.asarray(c) + (np.asarray(e) - np.asarray(c)) * f, c, 38)) for t, e, c in keys])


# =====================================================================  KHUNG 1 — hai vụ nổ
def khung1(img, add, u, D):
    km = 1 - seg(u, 8.6, 9.4)
    if km > 0.01:
        cx, cy, k = 560, 930, 62
        pts = [G.map_xy(la, lo, cx, cy, k) for la, lo in G.VN_OUTLINE]
        n = len(pts) - 1
        drawn = n * out_cubic(seg(u, 0.1, 2.2))
        for i in range(n):
            f = min(1.0, max(0.0, drawn - i))
            if f <= 0:
                break
            p, q = pts[i], pts[i + 1]
            q2 = (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
            draw_line(img, p, q2, (0.45, 0.70, 1.0), 4, km)
            add_glow(add, (p[0] + q2[0]) / 2, (p[1] + q2[1]) / 2, 40, (0.05 * km, 0.10 * km, 0.2 * km))
        for key, t0, label, dx in (("hcm", 3.2, "HCMC · 13 Nov", -220), ("hn", 4.4, "Hanoi · 24 Nov", 230)):
            x, y = G.map_xy(*G.CITY[key], cx, cy, k)
            kk = seg(u, t0, t0 + 0.3)
            if kk > 0:
                pulse = 0.5 + 0.5 * math.sin(u * 6)
                circle(img, (x, y), 12, (1.0, 0.25, 0.2), a=km * kk)
                circle(img, (x, y), 22 + 30 * ((u * 1.2) % 1), (1.0, 0.3, 0.25), width=3,
                       a=km * kk * (1 - (u * 1.2) % 1))
                add_glow(add, x, y, 110 + 30 * pulse, (0.5 * km, 0.08 * km, 0.05 * km))
                pop_in(img, chip(label, 40, fg=(200, 40, 40)), x + dx, y, u, t0 + 0.1, 8.6, a=km)
        pop_in(img, chip("causes under investigation", 36, fg=G.T_INK), CX, 1440, u, 7.2, 8.6, a=km)
    if u > 8.6:
        ka = seg(u, 8.6, 9.4)
        cam = kitchen_cam(u, [(8.6, (2.6, 3.4, 4.6), (-0.2, 0.9, -0.6)),
                              (D, (1.4, 1.9, 3.4), (-0.6, 0.6, -0.8))])
        m, s3 = G.scene(cam, 5, 30)
        G.draw_kitchen(m, s3, add, a=ka)
        G.leak_puffs(s3, add, u, 10.4, n=16, a=ka)
        G.flush(img, m, s3)
        wipe(img, ribbon("WHY IS KITCHEN GAS SO DANGEROUS?", 46), CX, TOP, u, 9.8)
    return None


# =====================================================================  KHUNG 2 — chất lỏng nén
def _liquid(level):
    prof = ((0.0, 0.035), (0.163, 0.035), (0.163, level), (0.0, level))
    return lathe(prof, 36)


_LIQ = _liquid(0.36)


def khung2(img, add, u, D):
    kb = in_out_cubic(seg(u, 7.2, 8.0))
    if kb < 1:
        cam = cam_path(u, [(0.0, look_at((1.6, 1.6, 6.2), (0.4, 0.8, 0), 38)),
                           (7.4, look_at((0.9, 1.7, 5.6), (0.4, 0.9, 0), 38))])
        m, s3 = G.scene(cam, 3, 30)
        X = T((-0.25, 0, 0)) @ S(1.9)
        a = 1 - kb
        wheel = -4.0 * in_out_cubic(seg(u, 5.7, 6.4))
        m.draw(_LIQ, xform=X, color=(0.78, 0.65, 1.05), glow=0.25, alpha=0.75 * a)
        G.draw_gas_cyl(m, X, a=a, wheel_rot=wheel, cut=True)
        # sôi: bọt nổi lên trong chất lỏng
        if u > 5.8:
            for i in range(26):
                ph = (u * 0.9 + G.hsh(i, 1)) % 1.0
                r = 0.13 * math.sqrt(G.hsh(i, 2))
                th = 6.283 * G.hsh(i, 3)
                p = G.apply(X, (r * math.cos(th), 0.05 + 0.3 * ph, r * math.sin(th)))
                s3.sphere(p, 0.025 + 0.02 * ph, (0.95, 0.9, 1.0), a=0.6 * a * seg(u, 5.8, 6.2))
            # hơi thoát khỏi van
            for i in range(14):
                ph = (u * 0.6 + G.hsh(i, 5)) % 1.0
                p = G.apply(X, (0.0, 0.72, 0)) + np.array([0.15 + 0.9 * ph, 0.3 * ph, 0.1 * math.sin(i)])
                s3.sphere(p, 0.06 + 0.12 * ph, tuple(np.minimum(G.C_GAS, 1)), a=0.3 * a * (1 - ph))
        # phân tử propan / butan
        for name, pos, t0 in (("chain3", (1.15, 1.55, 0.2), 1.6), ("chain4", (1.2, 0.85, 0.2), 2.8)):
            k = out_back(seg(u, t0, t0 + 0.6))
            if k > 0:
                G.draw_mol(m, name, T(pos) @ Ry(0.6 * u) @ Rx(0.3) @ S(0.2 * k), a=a)
        G.flush(img, m, s3)
        if u < 7.4:
            G.chip_at(img, cam, (1.15, 1.55, 0.2), "propane", u, 1.8, 7.2, dy=-80, fg=G.T_GAS, size=38)
            G.chip_at(img, cam, (1.2, 0.85, 0.2), "butane", u, 3.0, 7.2, dy=90, fg=G.T_GAS, size=38)
            G.chip_at(img, cam, G.apply(X, (0, 0.2, 0)), "liquid under pressure", u, 4.0, 7.2, dx=0, dy=-260,
                      fg=G.T_INK, size=38)
    if kb > 0:
        cam = look_at((1.4, 1.3, 3.4), (0.55, 0.45, 0), 38)
        m, s3 = G.scene(cam, 3, 30)
        m.draw(box_mesh((0.12, 0.12, 0.12), 0.01), xform=T((-0.5, 0.06, 0.3)), color=(0.78, 0.65, 1.05),
               glow=0.3, alpha=0.9 * kb)
        e = 0.12 + (0.756 - 0.12) * G.smooth(seg(u, 8.4, 10.4))
        if u > 8.3:
            m.draw(box_mesh((e, e, e), 0.02), xform=T((0.6, e / 2, 0)), color=tuple(G.C_GAS), glow=0.5,
                   alpha=0.35 * kb)
            for i in range(30):
                p = np.array([0.6 + (G.hsh(i, 1) - 0.5) * e * 0.9, e * (0.05 + 0.9 * G.hsh(i, 2)),
                              (G.hsh(i, 3) - 0.5) * e * 0.9])
                s3.sphere(p, 0.015, (0.85, 0.7, 1.0), a=kb * 0.8)
        G.flush(img, m, s3)
        G.chip_at(img, cam, (-0.5, 0.0, 0.3), "1 L liquid", u, 7.8, fg=G.T_INK, dy=70, size=38)
        if u > 8.4:
            px, py, _ = cam.p((0.6, 0.85, 0))
            count(img, 1, 250, px, min(py, 1100) - 60, u, 8.4, dur=2.0, style="number", unit="L gas")
    pop_in(img, formula_card("C₃H₈ · C₄H₁₀", 60, "propane · butane"), CX, LOW + 10, u, 1.6, 7.3)
    return None


# =====================================================================  KHUNG 3 — nặng hơn không khí
def khung3(img, add, u, D):
    kk = in_out_cubic(seg(u, 3.8, 4.6))
    if kk < 1:
        tilt = 0.17 * out_back(seg(u, 0.8, 1.6)) + 0.13 * out_back(seg(u, 2.2, 3.0))
        cam = look_at((0.0, 1.4, 9.0), (0, 0.9, 0), 38)
        m, s3 = G.scene(cam, 3, 30)
        a = 1 - kk
        heavy = 1.0 if u < 2.2 else 1.3
        ends = G.draw_balance(m, s3, add, tilt, a=a, right_col=G.C_GAS * heavy, left_col=G.C_AIR)
        for side, (c, col, r) in enumerate(((ends[0], (0.5, 0.75, 1.0), 0.035),
                                            (ends[1], (0.75, 0.5, 1.0), 0.035 if u < 2.2 else 0.045))):
            for i in range(14):                  # cùng thể tích → cùng số phân tử
                p = c + 0.24 * np.array([G.hsh(i, 1) * 2 - 1, G.hsh(i, 2) * 2 - 1, G.hsh(i, 3) * 2 - 1])
                p = p + 0.03 * np.array([math.sin(u * 3 + i), math.cos(u * 2.5 + i), 0])
                s3.sphere(p, r, col, a=a)
        G.flush(img, m, s3)
        G.chip_at(img, cam, ends[0], "air · M ≈ 29", u, 0.4, 3.8, dy=-230, fg=G.T_AIR, size=38)
        lab = "propane 44 → ×1.5" if u < 2.2 else "butane 58 → ×2"
        G.chip_at(img, cam, ends[1], lab, u, 0.9 if u < 2.2 else 2.2, 3.8, dy=-230, fg=G.T_GAS, size=38)
        pop_in(img, chip("same volume · same number of molecules", 34, fg=G.T_INK), CX, 1440, u, 1.2, 3.8)
    if kk > 0:
        cam = kitchen_cam(u, [(3.8, (1.8, 2.0, 3.6), (-0.6, 0.5, -0.6)),
                              (7.0, (0.8, 0.55, 2.6), (-0.8, 0.15, -0.7)),
                              (D, (0.2, 0.35, 2.2), (-0.6, 0.1, -0.9))])
        m, s3 = G.scene(cam, 4, 30)
        G.draw_kitchen(m, s3, add, a=kk)
        G.leak_puffs(s3, add, u, 4.2, n=30, rate=0.16, a=kk)
        G.draw_gas_layer(m, s3, add, 0.10 * G.smooth(seg(u, 5.5, 10.0)), a=kk, u=u)
        G.flush(img, m, s3)
        wipe(img, ribbon("HEAVIER THAN AIR → SINKS", 52), CX, TOP, u, 4.4)
        pop_in(img, chip("like an invisible puddle", 42, fg=G.T_GAS), CX, 1440, u, 8.8)
    return None


# =====================================================================  KHUNG 4 — mùi là chuông báo
def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.0, 0.2, 7.0), (0, 0, 0), 38)),
                       (D, look_at((0.8, 0.3, 6.4), (0.4, 0.0, 0), 38))])
    m, s3 = G.scene(cam, 4, 30)
    for i in range(16):
        name = "chain3" if i % 2 else "chain4"
        x = -1.9 + 3.2 * G.hsh(i, 1) + 0.25 * math.sin(u * 0.4 + i)
        y = -2.4 + 4.8 * G.hsh(i, 2) + 0.2 * math.cos(u * 0.5 + i)
        z = -1.5 + 1.5 * G.hsh(i, 3)
        G.draw_mol(m, name, T((x, y, z)) @ Rz(u * 0.4 + i) @ Ry(u * 0.5 + 2 * i) @ S(0.22),
                   tint=G.C_GAS, a=0.85)
    nose_k = out_back(seg(u, 3.8, 4.6))
    NP = np.array([1.35, -0.2, 0.4])
    if nose_k > 0:
        m.draw(G.nose_mesh(), xform=T(NP) @ Ry(-0.9) @ Rx(-0.2) @ S(0.9 * nose_k), color=(0.86, 0.69, 0.58),
               metal=0.1, glow=0.05)
    # chất tạo mùi: rất thưa, phát sáng vàng; từ 4.6 bay vào mũi
    for i in range(3):
        st = np.array([-1.4 + 1.2 * i, 1.4 - 1.1 * i, 0.3])
        k = in_out_cubic(seg(u, 4.6 + 0.5 * i, 7.6 + 0.5 * i))
        p = st + (NP + np.array([-0.1, -0.05, 0.2]) - st) * k
        ka = seg(u, 1.8 + 0.3 * i, 2.3 + 0.3 * i) * (1 - seg(k, 0.9, 1.0))
        if ka > 0:
            G.draw_mol(m, "ethanol", T(p) @ Ry(u + i) @ S(0.22), tint=(1.3, 1.1, 0.2), glow=0.6, a=ka)
            s3.glow(add, p, 0.8, np.array([1.0, 0.85, 0.2]) * 0.5 * ka)
    G.flush(img, m, s3)
    pop_in(img, chip("odorless gas", 44, fg=G.T_GAS), CX, TOP, u, 0.3, 9.2)
    pop_in(img, chip("+ odorant (tiny amount)", 42, fg=(170, 120, 0)), CX, 1440, u, 2.0, 9.2)
    if u > 9.3:                                        # chuông báo: vòng sóng lan ra
        x, y, _ = cam.p(NP)
        for j in range(3):
            ph = ((u - 9.3) * 0.9 + j / 3) % 1
            circle(img, (x, y), 60 + 260 * ph, (1.0, 0.8, 0.2), width=5, a=(1 - ph) * seg(u, 9.3, 9.6))
        wipe(img, ribbon("THE SMELL IS A BUILT-IN ALARM", 48), CX, TOP, u, 9.4)
    return None


# =====================================================================  KHUNG 5 — khoảng nồng độ cháy nổ
G_X0, G_X1, G_Y = 120, 960, 560
G_MAX = 15.0


def _gx(c):
    return G_X0 + (G_X1 - G_X0) * min(c, G_MAX) / G_MAX


def _conc(u):
    """Nồng độ kim chỉ (%) theo thời gian."""
    if u < 5.4:
        return 7.5 * in_out_cubic(seg(u, 3.4, 4.6))
    if u < 8.6:
        return 7.5 + (1.0 - 7.5) * in_out_cubic(seg(u, 5.5, 6.3)) + (13.0 - 1.0) * in_out_cubic(seg(u, 7.0, 7.9))
    return 13.0 + (0.0 - 13.0) * in_out_cubic(seg(u, 8.6, 9.0)) + 5.0 * in_out_cubic(seg(u, 9.0, 11.0))


def khung5(img, add, u, D):
    cam = kitchen_cam(u, [(0.0, (2.2, 1.8, 4.4), (-0.3, 0.4, -0.5)),
                          (D, (1.2, 1.0, 3.6), (-0.4, 0.2, -0.6))])
    m, s3 = G.scene(cam, 4, 30)
    G.draw_kitchen(m, s3, add)
    c = _conc(u) if u > 8.6 else 0.0
    h = 0.03 + 0.12 * seg(u, 9.0, 11.0)
    danger = seg(c, 1.6, 2.4)
    col = G.C_GAS * (1 - danger) + np.array([1.4, 0.35, 0.2]) * danger
    G.draw_gas_layer(m, s3, add, h if u > 8.6 else 0.03, col=col, u=u,
                     a=1.0 + 0.4 * danger * (0.5 + 0.5 * math.sin(u * 10)))
    G.flush(img, m, s3)
    # thanh đo
    ka = seg(u, 0.3, 0.8)
    img.put(RECT, (G_X0 + G_X1) / 2, G_Y, (G_X1 - G_X0) / 2 + 6, 30, (0.08, 0.09, 0.13), 0.9 * ka)
    zones = ((0.0, 2.0, (0.30, 0.65, 1.0), 1.5), (2.0, 10.0, (1.25, 0.40, 0.15), 3.0), (10.0, G_MAX, (0.6, 0.35, 1.0), 4.4))
    for c0, c1, zc, t0 in zones:
        k = out_cubic(seg(u, t0, t0 + 0.5))
        if k > 0:
            x0, x1 = _gx(c0), _gx(c0) + (_gx(c1) - _gx(c0)) * k
            img.put(RECT, (x0 + x1) / 2, G_Y, (x1 - x0) / 2, 24, zc, 0.95)
    for v in (0, 2, 10, 15):
        if ka > 0:
            tline(img, "%d %%" % v, _gx(v), G_Y + 62, u, 0.6, None, style="caption", a=ka)
    nc = _conc(u)
    if u > 3.3:
        x = _gx(nc)
        draw_line(img, (x, G_Y - 50), (x, G_Y + 34), (1.0, 1.0, 1.0), 6)
        add_glow(add, x, G_Y - 50, 50, (0.3, 0.3, 0.3))
    pop_in(img, chip("too lean", 36, fg=(30, 110, 200)), _gx(1.0) + 40, G_Y - 110, u, 5.6, 8.6)
    pop_in(img, chip("FLAMMABLE ~2–10 %", 40, fg=(200, 70, 20)), CX, G_Y - 110 if u < 5.5 or u > 8.6 else 400, u,
           3.0)
    pop_in(img, chip("too rich: no O₂", 36, fg=(110, 50, 190)), _gx(12.5) - 60, G_Y - 110, u, 7.2, 8.6)
    pop_in(img, chip("propane 2.1–9.5 %", 38, fg=G.T_INK), CX, 1440, u, 4.0, 8.6)
    if danger > 0.5:
        pop_in(img, chip("DANGER ZONE", 48, fg=(200, 40, 40), angle=-3), CX, 1440, u, 10.4)
    return None
