"""Khung 1–6: văn bản E10 · hai phân tử · phân cực · etanol kéo ẩm · tách lớp · ống hút ở đáy.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.engine import RECT, W, add_glow, blit, circle, line as draw_line
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, pop_in, ribbon, slam, wipe, zigzag
from core.typography import count, line
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


# =====================================================================  KHUNG 1 — văn bản quy định tượng trưng
def _doc_xf(u):
    """(tâm x, tâm y, tỉ lệ) của tờ văn bản theo thời gian."""
    y_in = 1500 - 520 * out_cubic(seg(u, 0.0, 0.8))
    z = in_out_cubic(seg(u, 3.5, 4.6))
    s = 0.98 + 0.40 * z
    # khi phóng to, đưa dòng "ethanol: 10 %" (y văn bản 520) về y màn hình ~ 860
    cy = y_in * (1 - z) + (860 - (520 - G.DOC_H / 2) * s) * z
    cx = CX - 60 * z
    return cx, cy, s


def _doc_pt(xf, dx, dy):
    cx, cy, s = xf
    return cx + (dx - G.DOC_W / 2) * s, cy + (dy - G.DOC_H / 2) * s


def khung1(img, add, u, D):
    fade = 1 - 0.8 * seg(u, 6.0, 7.0) - 0.2 * seg(u, 8.3, 9.0)
    if fade > 0.01:
        xf = _doc_xf(u)
        cx, cy, s = xf
        blit(img, G.doc_paper(), cx, cy, a=fade, scale=s)
        # dải tô sáng (vẽ dưới chữ)
        for t0, yy, col in ((1.8, 742, (1.0, 0.85, 0.25)), (4.6, 520, (0.55, 1.0, 0.55))):
            k = out_cubic(seg(u, t0, t0 + 0.45))
            if k > 0:
                x0, y0 = _doc_pt(xf, 50, yy - 4)
                x1 = x0 + (G.DOC_W - 150) * s * k
                img.put(RECT, (x0 + x1) / 2, y0 + 3 * s, (x1 - x0) / 2, 24 * s, col, 0.45 * fade)
        for i, (yy, kind, _) in enumerate(G.DOC_LINES):
            t0 = 0.45 + 0.17 * i
            k = seg(u, t0, t0 + 0.3)
            if k > 0:
                x, y = _doc_pt(xf, G.DOC_W / 2, yy + 8 * (1 - k))
                blit(img, G.doc_line(i), x, y, a=k * fade, scale=s)
        sx, sy = _doc_pt(xf, 560, 930)
        slam(img, G.stamp_img(), sx, sy, u, 3.0, a=fade)
    wipe(img, ribbon("E10", 72), CX, TOP, u, 3.7)
    # 10 ô: 9 xăng, 1 etanol bay ra từ dòng "10 % ethanol"
    if u > 6.0:
        xf = _doc_xf(6.0)
        sx, sy = _doc_pt(xf, 330, 520)
        for i in range(10):
            t0 = 6.1 + 0.09 * i
            k = out_back(seg(u, t0, t0 + 0.55))
            if k <= 0:
                continue
            tx, ty = CX - 4.5 * 82 + i * 82, 1190
            x, y = sx + (tx - sx) * k, sy + (ty - sy) * k
            eth = i == 9
            grow = 1 + 1.4 * seg(u, 8.3, 8.9) if eth else 1.0
            a = 1 - seg(u, 8.5, 9.0) if eth else 1 - seg(u, 10.3, 10.8)
            col = tuple(G.C_ETH * 0.9) if eth else tuple(G.C_FUEL * 0.95)
            if a > 0:
                img.put(RECT, x, y, 34 * grow, 34 * grow, col, a, z=8)
                add_glow(add, x, y, 90 * grow, np.asarray(col) * 0.25 * a)
        pop_in(img, chip("90 % gasoline · 10 % ethanol", 40, fg=G.T_INK), CX, 1310, u, 7.1, 10.3)
    # phân tử etanol 3D + bóng mờ ly bia
    if u > 8.3:
        cam = look_at((0, 0.2, 9.0), (0, 0.2, 0), 38)
        m, s3 = G.scene(cam, 4, 30)
        k = out_back(seg(u, 8.5, 9.3))
        if k > 0:
            X = T((0.0, 0.5 + 0.5 * seg(u, 10.3, 11.3), 0)) @ Ry(0.6 * u) @ Rx(0.35) @ S(0.62 * max(k, 0.01))
            G.draw_mol(m, "ethanol", X, glow=0.1)
        ga = 0.38 * seg(u, 9.0, 9.5) * (1 - seg(u, 10.6, 11.2))
        if ga > 0.01:
            GX = T((1.15, -0.9, -1.2)) @ S(0.75)
            m.draw(G.beer_mesh(), xform=GX, color=(1.1, 0.72, 0.18), glow=0.3, alpha=ga)
            m.draw(G.foam_mesh(), xform=GX, color=(1.1, 1.05, 0.95), glow=0.2, alpha=ga)
            m.draw(G.glass_mesh(), xform=GX, color=(0.8, 0.9, 1.0), metal=0.6, alpha=ga * 0.6)
        G.flush(img, m, s3)
        pop_in(img, chip("ethanol = the alcohol in drinks", 38, fg=G.T_ETH), CX, 1330, u, 9.1, 10.6)
    if u > 10.3:
        zz = zigzag("YOUR BIKE ON E10?", "", 58, 50, width=860)
        pop_in(img, zz, CX, 1260, u, 10.8)
    return impact_shake(u, 3.05, 7.0)


# =====================================================================  KHUNG 2 — hai phân tử
CROWD = [(4 + i % 9, i) for i in range(14)]


def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.6, 0.8, 12.5), (0, 0.2, 0), 38)),
                       (8.3, look_at((-0.4, 0.4, 11.0), (0, 0.2, 0), 38)),
                       (D, look_at((0.3, 0.2, 10.6), (0, 0.0, 0), 38))])
    m, s3 = G.scene(cam, 6, 30)
    # đám đông ankan C4…C12 ở phía sau
    crowd_a = 0.55 * seg(u, 0.0, 0.8) * (1 - 0.6 * seg(u, 2.6, 3.4))
    for n, i in CROWD:
        x = -3.2 + 6.4 * G.hsh(i, 1) + 0.15 * math.sin(u * 0.5 + i)
        y = -3.6 + 7.2 * G.hsh(i, 2) + 0.2 * math.sin(u * 0.4 + 2 * i)
        z = -2.5 - 4.0 * G.hsh(i, 3)
        X = T((x, y, z)) @ Rz(G.hsh(i, 4) * 6 + 0.2 * u) @ Ry(G.hsh(i, 5) * 6 + 0.3 * u) @ S(0.42)
        G.draw_mol(m, "chain%d" % n, X, a=crowd_a, tint=G.C_FUEL * 0.8)
    # iso-octan tiến ra trước, rồi lên nửa trên
    k_in = out_cubic(seg(u, 2.6, 3.8))
    k_up = in_out_cubic(seg(u, 8.3, 9.3))
    pos = np.array([0, 0.1, -4 + 4 * k_in]) * (1 - k_up) + np.array([0, 1.55, 0]) * k_up
    sc = 0.55 - 0.12 * k_up
    if k_in > 0:
        XO = T(pos) @ Ry(0.35 * u) @ Rx(0.25) @ S(sc)
        ge = "C" if 6.3 < u < 7.3 else "H" if 7.3 <= u < 8.3 else None
        gk = 0.9 * math.sin(math.pi * seg(u, 6.3, 7.3)) if ge == "C" else 0.9 * math.sin(math.pi * seg(u, 7.3, 8.3))
        G.draw_mol(m, "isooctane", XO, a=min(1, k_in * 1.5), glow_elem=ge, glow_k=gk)
    # etanol ở nửa dưới
    k_e = out_back(seg(u, 8.6, 9.4))
    XE = T((0, -1.35, 0)) @ Ry(0.5 * u) @ Rx(0.3) @ S(0.62 * max(k_e, 0.01))
    if k_e > 0:
        G.draw_mol(m, "ethanol", XE)
        o, h = G.oh_pair()
        if u > 11.4:
            p = G.apply(XE, (o + h) / 2)
            s3.glow(add, p, 1.6, np.array([1.0, 0.4, 0.3]) * 0.6 * seg(u, 11.4, 11.8))
    G.flush(img, m, s3)
    pop_in(img, chip("gasoline: C4 – C12 hydrocarbons", 42, fg=G.T_FUEL), CX, TOP, u, 2.8, 8.4)
    if k_in > 0 and u < 8.3:
        pop_in(img, chip("e.g. C₈H₁₈", 40, fg=G.T_FUEL), CX, 1330, u, 4.6, 8.3)
    if 6.3 < u < 8.3:
        pop_in(img, chip("only C + H", 40, fg=G.T_INK), CX, 1430, u, 6.6, 8.3)
    if u > 8.3:
        G.chip_at(img, cam, G.apply(XE, (0, 0, 0)), "ethanol", u, 9.2, dx=-260, dy=-40, fg=G.T_ETH)
        o, h = G.oh_pair()
        G.chip_at(img, cam, G.apply(XE, (o + h) / 2), "–OH group", u, 11.6, dx=190, dy=-110, fg=G.T_O)
        pop_in(img, formula_card("C₂H₅OH", 64, "ethanol"), CX, LOW + 10, u, 9.8)
    return None


# =====================================================================  KHUNG 3 — phân cực
def khung3(img, add, u, D):
    o, h = G.oh_pair()
    XE0 = Ry(0.18 * u) @ S(0.8)
    mid = G.apply(XE0, (o + h) / 2)
    k_pull = in_out_cubic(seg(u, 5.8, 7.4))
    k_two = in_out_cubic(seg(u, 8.3, 9.6))
    cam = cam_path(u, [(0.0, look_at(mid + np.array([0.4, 0.5, 5.6]), mid, 38)),
                       (5.8, look_at(mid + np.array([0.3, 0.4, 6.0]), mid, 38)),
                       (7.4, look_at((0.2, 0.3, 8.0), (0, 0.0, 0), 38)),
                       (8.3, look_at((0.2, 0.3, 8.0), (0, 0.0, 0), 38)),
                       (9.6, look_at((0.3, 0.2, 10.2), (0, 0.0, 0), 38))])
    m, s3 = G.scene(cam, 3, 30)
    XE = T((0, 1.45 * k_two, 0)) @ Ry(0.18 * u) @ S(0.8 - 0.15 * k_two)
    G.draw_mol(m, "ethanol", XE)
    po, ph = G.apply(XE, o), G.apply(XE, h)
    # đám mây electron của liên kết O–H: trượt về phía O
    cl = G.smooth(seg(u, 0.8, 2.8))
    ca = 0.42 * seg(u, 0.4, 0.9) * (1 - seg(u, 3.0, 3.8))
    if ca > 0.01:
        c = (po + ph) / 2 * (1 - 0.6 * cl) + po * 0.6 * cl
        d = ph - po
        L = np.linalg.norm(d)
        X = T(c) @ G.align_y(d) @ S((0.32, L * (0.62 - 0.12 * cl), 0.32))
        m.draw(G.sphere_mesh(1.0, 24), xform=X, color=(0.75, 0.80, 1.0), glow=0.6, alpha=ca)
    ea = 0.32 * seg(u, 2.8, 3.6)
    if ea > 0.01:
        G.draw_esp(m, "ethanol", XE, a=ea)
    if k_two > 0:
        XI = T((0, -1.5, 0)) @ Ry(0.25 * u) @ Rx(0.25) @ S(0.45 * max(0.01, out_back(seg(u, 8.6, 9.6))))
        G.draw_mol(m, "isooctane", XI)
        if u > 9.6:
            G.draw_esp(m, "isooctane", XI, a=0.36 * seg(u, 9.6, 10.3), polar=False)
    G.flush(img, m, s3)
    wipe(img, ribbon("O PULLS ELECTRONS", 54), CX, TOP, u, 0.3, 5.6)
    if u < 7.0:
        G.chip_at(img, cam, po, "δ−", u, 3.6, 6.4, dx=-120, dy=-60, fg=G.T_O, size=56)
        G.chip_at(img, cam, ph, "δ+", u, 5.0, 6.4, dx=120, dy=-60, fg=(30, 80, 200), size=56)
    pop_in(img, chip("POLAR", 52, fg=G.T_O), CX, 1290 if u < 8.3 else 560, u, 6.8)
    if u > 9.0:
        pop_in(img, chip("NON-POLAR", 52, fg=G.T_GOOD), CX, 1420, u, 10.6)
        pop_in(img, chip("gasoline", 38, fg=G.T_FUEL), CX, 1330, u, 9.8)
    return None


# =====================================================================  KHUNG 4 — etanol kéo hơi ẩm
_ETH_ANG = (0.3, 2.4, 4.4)


def _cluster(m, s3, add, u, C, sc=1.0, a=1.0, approach=1.0, bonds=1.0, rot=0.0):
    """Một phân tử nước + 3 etanol quanh nó (toạ độ Å, thu phóng sc, tâm C)."""
    R0 = T(C) @ Rz(rot) @ S(sc)
    XW = R0 @ Rz(0.3 * math.sin(u))
    G.draw_mol(m, "water", XW, a=a)
    ws = [G.apply(XW, p) for _, p in G.molecule("water")[0]]
    o_loc, h_loc = G.oh_pair()
    for i, ang in enumerate(_ETH_ANG):
        d = np.array([math.cos(ang), math.sin(ang), 0.0])
        r = 2.9 + 4.0 * (1 - approach)
        R = Rz(ang + math.pi)
        Xi = R0 @ T(d * r - G.apply(R, o_loc)) @ R
        G.draw_mol(m, "ethanol", Xi, a=a)
        if bonds > 0:
            po = G.apply(Xi, o_loc)
            q = min(ws, key=lambda w: np.linalg.norm(w - po))
            G.hbond(s3, po, q, a=bonds * a)


def khung4(img, add, u, D):
    k_tank = in_out_cubic(seg(u, 4.6, 5.6))
    if k_tank < 1:
        cam = cam_path(u, [(0.0, look_at((0.4, 0.6, 17.0), (0, 0, 0), 38)),
                           (4.9, look_at((0.6, 0.9, 13.0), (0, 0, 0), 38))])
        m, s3 = G.scene(cam, 6, 40)
        _cluster(m, s3, add, u, (0, 0, 0), a=1 - k_tank, approach=out_cubic(seg(u, 0.4, 3.0)),
                 bonds=seg(u, 2.6, 3.3), rot=0.15 * u)
        G.flush(img, m, s3)
        pop_in(img, chip("hydrogen bonds", 44, fg=(0, 120, 160)), CX, 1380, u, 3.2, 4.6)
        wipe(img, ribbon("WATER IS POLAR TOO", 54), CX, TOP, u, 0.3, 4.6)
    if k_tank > 0:
        shift = in_out_cubic(seg(u, 8.9, 10.2))
        cam = cam_path(u, [(4.6, look_at((1.2, 1.8, 8.6), (0.0, 0.4, 0), 38)),
                           (8.9, look_at((0.8, 1.4, 7.6), (0.0, 0.2, 0), 38)),
                           (10.2, look_at((2.6, 1.6, 8.2), (1.2, 0.5, 0), 38))])
        m, s3 = G.scene(cam, 4, 40)
        X = T((0, 0, 0))
        G.draw_tank(m, s3, X, u, water_A=0.0, fuel_A=3.9, a=k_tank)
        eng = G.box_mesh((0.7, 0.6, 0.6), 0.1)
        ex = G.TANK_HW + 1.25
        m.draw(eng, xform=T((ex, G.TANK_HH + 0.45, 0)), color=(0.45, 0.47, 0.52), metal=0.7, alpha=k_tank)
        # hơi ẩm bay từ không khí vào lỗ thông hơi rồi tan trong xăng
        vent = np.array([-0.2, G.TANK_HH + 0.4, 0])
        for i in range(16):
            t0 = 5.0 + 0.22 * i
            st = np.array([-2.6 + 1.2 * G.hsh(i, 1), 1.6 + 0.9 * G.hsh(i, 2), -0.4 + 0.8 * G.hsh(i, 3)])
            inside = np.array([-1.3 + 2.4 * G.hsh(i, 4), -0.7 + 1.1 * G.hsh(i, 5), -0.45 + 0.9 * G.hsh(i, 6)])
            k1, k2 = in_out_cubic(seg(u, t0, t0 + 0.9)), in_out_cubic(seg(u, t0 + 0.9, t0 + 2.0))
            if k1 <= 0:
                continue
            p = st + (vent - st) * k1 + (inside - vent) * k2
            # đi ra động cơ
            t3 = 9.4 + 0.18 * i
            k3 = seg(u, t3, t3 + 1.0)
            k4 = seg(u, t3 + 1.0, t3 + 1.9)
            mouth = np.array([G.PICK_X, G.PICK_Y, 0])
            top = np.array([G.PICK_X, G.TANK_HH + 0.3, 0])
            enginep = np.array([ex, G.TANK_HH + 0.45, 0])
            if k3 > 0:
                p = p + (mouth - p) * in_out_cubic(k3)
            if k4 > 0:
                p = mouth + (top - mouth) * min(1, k4 * 2) + (enginep - top) * max(0, k4 * 2 - 1)
            if k4 >= 1:
                continue
            s3.sphere(p, 0.07, (0.35, 0.65, 1.0), a=k_tank)
            s3.glow(add, p, 0.35, G.C_WATER * 0.35)
            if k2 > 0.5:                                # cụm etanol vây quanh (chấm xanh lục)
                for j in range(2):
                    q = p + 0.12 * np.array([math.cos(j * 3.1 + i), math.sin(j * 3.1 + i), 0.3])
                    s3.sphere(q, 0.05, (0.45, 1.0, 0.55), a=k_tank * seg(k2, 0.5, 1.0))
        # hơi nước thoát ra
        for i in range(10):
            t0 = 10.8 + 0.28 * i
            k = seg(u, t0, t0 + 1.6)
            if 0 < k < 1:
                p = np.array([ex + 0.4 + 0.8 * k, G.TANK_HH + 0.6 + 1.0 * k, 0.1 * math.sin(i)])
                s3.glow(add, p, 0.5 + 0.9 * k, np.array([0.8, 0.85, 0.95]) * 0.35 * (1 - k))
        G.flush(img, m, s3)
        pop_in(img, chip("moisture from the air", 42, fg=G.T_WATER), CX, TOP + 120, u, 5.6, 8.9)
        pop_in(img, chip("small amount: stays dissolved", 42, fg=G.T_ETH), CX, 1400, u, 7.8)
        pop_in(img, chip("→ engine → vapor", 42, fg=G.T_INK), CX, TOP + 120, u, 11.4)
    return None


# =====================================================================  KHUNG 5 — tách lớp
TUBE_FILL = 1.55
W_LAYER = 0.95


def khung5(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.6, 0.6, 9.4), (0, -0.2, 0), 38)),
                       (D, look_at((-0.7, 0.3, 9.0), (0, -0.3, 0), 38))])
    m, s3 = G.scene(cam, 5, 40)
    sep = G.smooth(seg(u, 6.4, 9.0))
    yb = G.TUBE_BOT + W_LAYER * sep                   # mặt phân cách
    pale = seg(u, 10.0, 11.0)
    fc = G.C_FUEL * (1 - 0.45 * pale) + np.array([1.0, 0.95, 0.75]) * 0.45 * pale
    lf = G.tube_liquid(G.lvl(max(yb, G.TUBE_BOT + 0.06)), G.lvl(TUBE_FILL))
    if sep > 0.01:
        lw = G.tube_liquid(G.lvl(G.TUBE_BOT + 0.06), G.lvl(yb))
        if lw is not None:
            m.draw(lw, color=tuple(G.C_WATER * 0.75 + G.C_ETH * 0.15), glow=0.25, alpha=0.9)
    if lf is not None:
        m.draw(lf, color=tuple(fc * 0.9), glow=0.2, alpha=0.55)
    m.draw(G.tube_glass(), color=(0.75, 0.88, 1.0), metal=0.7, alpha=0.18)
    # hạt: nước (xanh dương) xuất hiện, etanol (xanh lục) kéo lại, giọt chìm xuống
    nw = int(round(22 * seg(u, 0.3, 3.0)))
    cloud = seg(u, 3.0, 3.8) * (1 - seg(u, 8.5, 9.5))
    for i in range(22):
        if i >= nw:
            break
        r = 0.45 * math.sqrt(G.hsh(i, 1))
        th = 6.283 * G.hsh(i, 2)
        y = -2.0 + 3.3 * G.hsh(i, 3)
        p = np.array([r * math.cos(th), y + 0.05 * math.sin(u * 2 + i), r * math.sin(th)])
        ks = G.smooth(seg(u, 6.4 + 0.08 * (i % 8), 8.6 + 0.05 * (i % 8)))
        dest = np.array([p[0] * 0.8, G.TUBE_BOT + 0.25 + 0.5 * G.hsh(i, 6), p[2] * 0.8])
        p = p + (dest - p) * ks
        grow = 1 + 1.3 * seg(u, 4.0, 6.0)
        a = 1 - seg(u, 8.6, 9.4)
        if a > 0:
            s3.sphere(p, 0.055 * grow, (0.35, 0.6, 1.1), a=a)
            s3.glow(add, p, 0.3 * grow, G.C_WATER * 0.3 * a)
        # etanol bị kéo về giọt nước
        if 3.9 < u < 9.4:
            for j in range(2):
                q0 = p + np.array([0.35 * math.cos(i + j * 2.5), 0.3 * math.sin(i * 1.7 + j), 0.2])
                kk = G.smooth(seg(u, 4.0 + 0.04 * i, 6.0 + 0.04 * i))
                q = q0 + (p - q0) * kk * 0.8
                s3.sphere(q, 0.045, (0.45, 1.0, 0.55), a=a * seg(u, 3.9, 4.3))
    if cloud > 0.01:                                   # vẩn đục
        for i in range(60):
            r = 0.5 * math.sqrt(G.hsh(i, 7))
            th = 6.283 * G.hsh(i, 8)
            p = (r * math.cos(th), -2.0 + 3.4 * G.hsh(i, 9), r * math.sin(th))
            s3.sphere(p, 0.09, (0.95, 0.95, 0.9), a=0.22 * cloud)
    G.flush(img, m, s3)
    # thanh đo % nước
    k = seg(u, 0.3, 3.0)
    x0, x1, yb2 = 200, 880, 1440
    img.put(RECT, CX, yb2, (x1 - x0) / 2 + 6, 16, (0.12, 0.14, 0.2), 0.9)
    fx = x0 + (x1 - x0) * 0.8 * k
    img.put(RECT, (x0 + fx) / 2, yb2, max(1, (fx - x0) / 2), 11, tuple(G.C_WATER), 1.0)
    draw_line(img, (x0 + (x1 - x0) * 0.8, yb2 - 30), (x0 + (x1 - x0) * 0.8, yb2 + 30), (1.0, 0.4, 0.3), 4)
    count(img, 0, 0.5, CX, yb2 - 80, u, 0.3, dur=2.7, decimals=1, style="h2", unit="% water")
    wipe(img, ribbon("≈ 0.5 % WATER → SEPARATION", 50), CX, TOP, u, 3.2)
    top_y = 0.6
    G.chip_at(img, cam, (0.5, top_y, 0), "gasoline ~0.74 g/cm³", u, 8.2, 10.0, dx=-200, dy=0, fg=G.T_FUEL, size=36)
    G.chip_at(img, cam, (0.5, G.TUBE_BOT + 0.45, 0), "water + ethanol", u, 8.0, dx=200, dy=-40, fg=G.T_WATER,
              size=36)
    G.chip_at(img, cam, (0.5, G.TUBE_BOT + 0.45, 0), "water 1.00 g/cm³", u, 9.0, dx=200, dy=40, fg=G.T_WATER,
              size=36)
    G.chip_at(img, cam, (0.5, top_y, 0), "top layer: less ethanol", u, 10.6, dx=-200, dy=0, fg=G.T_INK, size=36)
    return impact_shake(u, 9.0, 3.0)


# =====================================================================  KHUNG 6 — ống hút ở đáy
WATER_OLD = 0.50


def khung6(img, add, u, D):
    k_both = in_out_cubic(seg(u, 9.8, 11.0))
    XO = T((0, 1.15 * k_both, 0)) @ S(1.0 - 0.18 * k_both)
    XN = T((0, -1.35, 0)) @ S(0.82)
    cam = cam_path(u, [(0.0, look_at((0.9, 1.3, 8.6), (0.2, -0.15, 0), 38)),
                       (9.8, look_at((0.6, 1.0, 8.2), (0.2, -0.05, 0), 38)),
                       (11.0, look_at((0.8, 0.9, 11.2), (0.2, -0.2, 0), 38))])
    m, s3 = G.scene(cam, 4, 40)
    old_a = seg(u, 3.3, 4.2)
    G.draw_tank(m, s3, XO, u, water_A=WATER_OLD, fuel_A=2.4, old=False)
    if old_a > 0:
        m.draw(G.rust_mesh(), xform=XO, color=G.C_RUST, alpha=0.95 * old_a)
        m.draw(G.sediment_mesh(), xform=XO, color=(0.40, 0.25, 0.14), alpha=old_a)
    mouth = G.apply(XO, (G.PICK_X, G.PICK_Y, 0))
    pulse = 0.5 + 0.5 * math.sin(u * 7)
    if 0.6 < u < 9.8:
        s3.glow(add, mouth, 0.9 + 0.3 * pulse, np.array([1.0, 0.85, 0.3]) * 0.5 * seg(u, 0.6, 1.0))
    # giọt nước bị hút lên ống
    path = [(G.PICK_X, G.PICK_Y), (G.PICK_X, G.TANK_HH + 0.05), (G.PICK_X + 0.15, G.TANK_HH + 0.35),
            (G.TANK_HW + 0.9, G.TANK_HH + 0.45)]
    L = [0] + list(np.cumsum([math.dist(a, b) for a, b in zip(path, path[1:])]))
    for i in range(10):
        t0 = 6.4 + 0.33 * i
        k = seg(u, t0, t0 + 1.4)
        if 0 < k < 1:
            d = k * L[-1]
            j = max(0, min(len(path) - 2, int(np.searchsorted(L, d)) - 1))
            f = (d - L[j]) / (L[j + 1] - L[j])
            q = np.array(path[j]) + (np.array(path[j + 1]) - np.array(path[j])) * f
            p = G.apply(XO, (q[0], q[1], 0))
            s3.sphere(p, 0.07, (0.3, 0.6, 1.2), a=1.0)
            s3.glow(add, p, 0.35, G.C_WATER * 0.5)
    # đầu ra: tia lửa chập chờn
    out = G.apply(XO, (G.TANK_HW + 1.0, G.TANK_HH + 0.45, 0))
    if 8.0 < u < 9.8:
        fl = 1.0 if (int(u * 9) % 3 == 0) else 0.15
        s3.glow(add, out, 0.8, np.array([1.0, 0.7, 0.3]) * fl)
    if k_both > 0:
        fuel_new = 3.9 - 1.1 * seg(u, 11.0, 13.6)
        kn = seg(u, 10.7, 11.3)
        if kn > 0:
            G.draw_tank(m, s3, XN, u, water_A=0.0, fuel_A=fuel_new, shell_a=0.22 * kn, a=kn)
    G.flush(img, m, s3)
    wipe(img, ribbon("THE PICKUP SITS LOW", 54), CX, TOP, u, 0.3, 9.6)
    if u < 9.8:
        G.chip_at(img, cam, mouth, "fuel pickup", u, 1.2, 9.6, dx=210, dy=60, fg=G.T_INK)
    pop_in(img, chip("OLD: rust · sediment · water", 42, fg=G.T_RUST), CX, 1350 if u < 9.8 else 480, u, 4.4)
    if 8.0 < u < 9.8:
        pop_in(img, chip("hard start · jerky", 44, fg=(200, 40, 40), angle=-4), 760, 560, u, 8.1, 9.7)
    if k_both > 0:
        pop_in(img, chip("NEW: sealed · fresh fuel", 42, fg=G.T_GOOD), CX, 1460, u, 11.2)
    return impact_shake(u, 8.15, 4.0)
