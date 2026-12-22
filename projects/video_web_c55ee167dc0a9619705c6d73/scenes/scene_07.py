from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    e1 = ease(u, 5.0, 8.2)
    e2 = ease(u, 13.86, 15.7)
    fy = 1000 - 140 * ease(u, 8.1, 9.5)
    s1 = 1.0 + 0.45 * e1
    sc = s1 + (0.5 - s1) * e2
    ax0 = 400 - 30 * e1
    ay0 = 900 - 40 * e1
    ax = ax0 + (800 - ax0) * e2
    ay = ay0 + (1250 - ay0) * e2
    px = 430 + 110 * e2
    py = fy + (800 - fy) * e2
    P = [(150, 560), (205, 640), (238, 700), (300, 768), (330, 842), (392, 905), (430, 980), (498, 1040), (530, 1112), (598, 1170), (650, 1240)]
    n = len(P)
    nx = 0.81
    ny = -0.59
    tx = 0.59
    ty = 0.81
    hw = 15.6
    rc = ease(u, 3.3, 5.0)
    wr = ease(u, 5.24, 6.9)
    g = ease(u, 9.56, 13.4)
    q = min(max(u - 9.56, 0.0), 3.84)
    flow = u - 0.8 * (q * q / 7.68 + max(u - 13.4, 0.0))
    mc = rc * (n - 1)
    ic = min(int(mc), n - 2)
    fc = mc - ic
    vis = P[:ic + 1] + [(P[ic][0] + (P[ic + 1][0] - P[ic][0]) * fc, P[ic][1] + (P[ic + 1][1] - P[ic][1]) * fc)]
    hv = hw * min(1.0, rc * 1.6)
    up = [(x + nx * hv * (0.88 + 0.16 * sin(k * 2.1)), y + ny * hv * (0.88 + 0.16 * sin(k * 2.1))) for (k, (x, y)) in enumerate(vis)]
    lo = [(x - nx * hv * (0.88 + 0.16 * sin(k * 2.1)), y - ny * hv * (0.88 + 0.16 * sin(k * 2.1))) for (k, (x, y)) in enumerate(vis)]
    mw = wr * (n - 1)
    iw = min(int(mw), n - 2)
    fw = mw - iw
    wv = P[:iw + 1] + [(P[iw][0] + (P[iw + 1][0] - P[iw][0]) * fw, P[iw][1] + (P[iw + 1][1] - P[iw][1]) * fw)]
    gl = [(P[i][0] + (P[i + 1][0] - P[i][0]) * (m - i), P[i][1] + (P[i + 1][1] - P[i][1]) * (m - i)) for k in range(9) for sk in [(flow * 0.16 + k / 9.0) % 1.0] if sk <= wr for m in [sk * (n - 1)] for i in [min(int(m), n - 2)]]
    cal = [(cx + nx * sd * dist, cy + ny * sd * dist, ph) for j in range(16) for b in [0.05 + 0.9 * ((j * 0.137 + 0.08) % 1.0)] for m in [b * (n - 1)] for i in [min(int(m), n - 2)] for cx in [P[i][0] + (P[i + 1][0] - P[i][0]) * (m - i)] for cy in [P[i][1] + (P[i + 1][1] - P[i][1]) * (m - i)] for sd in [1 if j % 2 else -1] for ph in [cycle(u + j * 0.29, 1.7)] for dist in [hw + 85 * (1 - ph)]]
    ca = ease(u, 7.2, 7.9) * (1 - 0.7 * g)
    cr = [(bx, by, sd, gi, L) for i in range(63) for sd in [1, -1] for b in [0.04 + 0.92 * (i + 0.31 * sin(i * 12.54 + sd * 7)) / 62.0] for m in [b * (n - 1)] for j in [min(int(m), n - 2)] for bx in [P[j][0] + (P[j + 1][0] - P[j][0]) * (m - j) + nx * sd * hw * 0.9] for by in [P[j][1] + (P[j + 1][1] - P[j][1]) * (m - j) + ny * sd * hw * 0.9] for gi in [ease(u, 9.56 + 0.09 * ((i * 5 + (sd + 1) * 2) % 11), 12.6 + 0.08 * (i * 3 % 7))] if gi > 0 for L in [hw * 1.02 * gi * (0.81 + 0.34 * sin(i * 1.7 + sd))]]
    BP = [(1180, 1230), (1225, 1330), (1205, 1430), (1262, 1530), (1240, 1640), (1302, 1760), (1290, 1900), (1320, 2050)]
    nb = len(BP)
    bl = [(x - 48 - 14 * sin(k * 2.3), y) for (k, (x, y)) in enumerate(BP)]
    br = [(x + 50 + 16 * cos(k * 1.9), y + 6) for (k, (x, y)) in enumerate(BP)]
    bgl = [(BP[i][0] + (BP[i + 1][0] - BP[i][0]) * (m - i), BP[i][1] + (BP[i + 1][1] - BP[i][1]) * (m - i)) for k in range(7) for sk in [(u * 0.3 + k / 7.0) % 1.0] for m in [sk * (nb - 1)] for i in [min(int(m), nb - 2)]]
    deb = [(x + k % 2 * 2 - 1, y, k) for (k, (x, y)) in enumerate(bl[1:-1] + br[1:-1])]
    PB = [(x, y, r, i) for i in range(90) for x in [-900 + i * 397 % 3200] for y in [-500 + i * 631 % 3900] for r in [16 + i * 53 % 38] if (x - 400) ** 2 + (y - 900) ** 2 > (r + 330) ** 2]
    GP = [(400 + (300 + 16 * sin(3 * a + 0.4) + 9 * cos(5 * a) + 6 * sin(9 * a)) * cos(a), 900 + (285 + 16 * sin(3 * a + 0.4) + 9 * cos(5 * a) + 6 * sin(9 * a)) * sin(a)) for a in [tau * i / 48.0 for i in range(48)]]
    PO = [(400 + r * cos(a), 900 + r * sin(a), 4 + i * 7 % 9) for i in range(18) for a in [i * 2.4] for r in [40 + i * 37 % 220]]
    dph = cycle(u, 0.9)
    da = ease(u, 5.0, 5.6) * (1 - 0.85 * g) * (1 - e2)
    with vector_layer(img) as d:
        d.rect('3b3631/2c2824', 0, 0, 1080, 1920)
        with d.group(px, py, s=sc, anchor=(ax, ay)):
            d.rect('9a9083/7a7165/585047', -1200, -800, 3800, 4600)
            d.rect('a39a8c/5f574d', -1200, -800, 3800, 4600, a=0.22, k=4)
            for (x, y, r, i) in PB:
                d.oval('2e2924', x + 5, y + 7, r * 1.05, r * 0.85, a=0.35, k=3)
                d.oval(['aaa192/7a7266', '8f877b/645d53', 'b7ad9c/857c6e'][i % 3], x, y, r, r * 0.82)
            d.shape('161310/0b0908', *bl + br[::-1])
            d.line('c2b9a8', 3, *bl, a=0.6)
            d.line('2a241e', 3, *br, a=0.8)
            d.line('6fb6e8', 22, *BP, a=0.5)
            for (x, y) in bgl:
                d.oval('e8f7ff', x, y, 7, 4, a=0.8)
            for (x, y, k) in deb:
                d.oval('6e665c/4a433b', x, y + 18, 6 + k % 4, 4 + k % 3)
            d.oval('1e1a16', 432, 936, 312, 300, a=0.45, k=3)
            d.shape('fffaf0/efe6d2/d2c6a8', *GP, k=2)
            d.oval('ffffff', 320, 810, 160, 120, a=0.25, k=3)
            for (x, y, r) in PO:
                d.oval('c9bc9e', x, y, r, r * 0.8, a=0.5)
            if rc > 0.02:
                d.shape('1c1814/0e0c0a', *up + lo[::-1])
                d.line('2a241e', 2, *up, a=0.8)
                d.line('f4ecd8', 2, *lo, a=0.55)
            if da > 0:
                d.oval('bfe6ff', 150, 560 - 70 * (1 - dph), 6, 8, a=da * (1 - dph * 0.6))
            if wr > 0.02:
                d.line('7cc4f2', 2 * hw * 0.7 * (1 - 0.58 * g), *wv, a=0.85)
            if ca > 0:
                for (x, y, ph) in cal:
                    d.oval('fff4dc', x, y, 4.5, 4.5, a=ca * (0.4 + 0.6 * ph))
            for (bx, by, sd, gi, L) in cr:
                bw = 3 + (7 + 3 * cos(bx)) * gi
                d.shape('FFF3BA/CFCAB3', (bx - tx * bw, by - ty * bw), (bx - nx * sd * L * 0.6 - tx * bw * 0.7, by - ny * sd * L * 0.6 - ty * bw * 0.7), (bx - nx * sd * L + tx * bw * 0.2, by - ny * sd * L + ty * bw * 0.2), (bx + tx * bw, by + ty * bw), a=min(1.0, gi * 3))
            for (x, y) in gl:
                d.oval('e8f7ff', x, y, 5 * (1 - 0.5 * g), 3, a=0.8)
        if 9.55 < u < 13.92:
            a = ease(u, 9.55, 10.41) * (1 - ease(u, 13.5, 13.92))
            d.oval('291E15', 703, 372, 432, 138, a=0.72 * a, k=3)
            d.line('26221E', 7, (673, 427), (613, 556), (394, 818), a=0.58 * a)
            d.line('FFEAA5', 4, (673, 427), (613, 556), (394, 818), a=a)
            d.oval('FFD677', 394, 818, 10, a=a)
    if 9.82 < u < 13.78:
        blit(img, text('Tinh thể khoáng', BV_XBOLD, 48, (255, 244, 186)), 688, 373)
