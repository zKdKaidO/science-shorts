"""Khung 8–14: X-quang thấy xương · CT · soi hành lí · ứng dụng gamma · chặn bằng gì · an toàn bức xạ · tổng kết.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, add_glow, circle, line as draw_line, panel, seg
from core.hoat_hinh import in_out_cubic, out_cubic
from core.design_tokens import CX
from core.khong_gian import box, cam_path, look_at
from core.the_chu import chip, frame_box, pop_in, ribbon, slide, wipe
from core.typography import line
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh, tube_along
from thu_vien_3d.y_khoa import C_CANCER, couch, ct_scanner, ct_slice, patient, beam_sources
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz
from canh_a import FILM_C, FORM_Y, HAND_X, LOW, TOP, film_hand

# Công thức suy giảm ở khung 8 đang "cần kiểm" (kịch bản v1): nếu SGK chuyên đề không có, đặt False.
CONG_THUC_K8 = True


# =====================================================================  KHUNG 8 — vì sao X-quang thấy xương
@lru_cache(maxsize=1)
def _rays8():
    """Lưới tia song song chiếu từ trên xuống; phân loại tia: 2 = gặp xương, 1 = chỉ qua mô mềm, 0 = không qua tay."""
    Mx = np.asarray(HAND_X, float)
    bone = G.bones_mesh("flat").vertices.astype(float) @ Mx[:3, :3].T + Mx[:3, 3]
    skin = G.skin_mesh("flat").vertices.astype(float) @ Mx[:3, :3].T + Mx[:3, 3]
    out = []
    for x in np.linspace(-1.35, 1.35, 13):
        for z in np.linspace(-2.1, 2.5, 17):
            db = np.min(np.hypot(bone[:, 0] - x, bone[:, 2] - z))
            ds = np.min(np.hypot(skin[:, 0] - x, skin[:, 2] - z))
            kind = 2 if db < 0.07 else (1 if ds < 0.10 else 0)
            out.append((x, z, kind))
    return out


def khung8(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((4.6, 4.8, 9.4), (0, 1.2, 0.2), 38)),
                       (6.4, look_at((3.6, 4.2, 8.8), (0, 1.0, 0.2), 38)),
                       (8.2, look_at((0.2, 13.6, 1.6), (0, 0.0, 1.3), 38)),
                       (D, look_at((0.0, 13.4, 1.4), (0, 0.0, 1.3), 38))])
    m, s3 = G.scene(cam, 4, 30)
    lift = 3.2 * in_out_cubic(seg(u, 6.6, 7.8))
    hand_a = 1 - seg(u, 7.0, 7.8)
    film_hand(m, s3, add, skin_a=1 - 0.65 * seg(u, 3.7, 4.4), bone=seg(u, 3.7, 4.4), image=seg(u, 6.8, 8.2),
              film_dark=seg(u, 1.0, 3.0), lift=lift, hand_a=hand_a)
    # đầu phát tia X phía trên
    hx = np.array([0.0, 5.0, 0.2])
    ka = 1 - seg(u, 6.4, 7.0)
    if ka > 0:
        m.draw(box_mesh((1.2, 0.6, 1.0), 0.08), xform=T(hx), color=(0.78, 0.80, 0.85), metal=0.5, alpha=ka)
        m.draw(cylinder_mesh(0.3, 0.2, 24), xform=T(hx + (0, -0.38, 0)), color=G.C_LEAD, metal=0.4, alpha=ka)
    on = seg(u, 0.6, 1.2) * ka
    if on > 0:
        for x, z, kind in _rays8():
            top = np.array([x * 0.25, 4.6, 0.2 + (z - 0.2) * 0.25])
            mid = np.array([x, 1.2, z])
            end = np.array([x, 0.35 if kind == 2 else 0.0, z])
            fl = 0.55 + 0.45 * math.sin(u * 6 + x * 3 + z * 2)
            s3.line(top, mid, tuple(np.minimum(G.C_X, 1)), px=1.6, a=0.30 * on)
            a2 = (0.55 if kind == 0 else (0.35 if kind == 1 else 0.5)) * on * fl
            s3.line(mid, end, tuple(np.minimum(G.C_X, 1)), px=2.2, a=a2)
            if kind == 2 and u > 3.7:
                s3.glow(add, end, 0.12, np.array([1.3, 1.3, 1.4]) * 0.35 * on * seg(u, 3.7, 4.3))
    G.flush(img, m, s3)
    wipe(img, ribbon("WHY BONES SHOW UP", 54), CX, TOP, u, 0.2)
    G.chip_at(img, cam, FILM_C + (1.6, 0.2, 1.4), "soft tissue: passes", u, 1.8, 6.4, dx=-120, dy=60, fg=G.T_X,
              size=38, ymin=1000)
    G.chip_at(img, cam, FILM_C + (1.6, 0.2, 1.4), "bone (Ca): absorbs", u, 3.9, 6.4, dx=-120, dy=160, fg=G.T_INK,
              size=38, ymin=1100)
    pop_in(img, chip("bone → white", 40, fg=G.T_INK), 250, 1180, u, 7.4)
    pop_in(img, chip("tissue → dark", 40, fg=G.T_X), 830, 1180, u, 9.0)
    if CONG_THUC_K8:
        pop_in(img, G.exp_card("I = I₀·e", "−μx", 54), CX, LOW, u, 5.0)
    return None


# =====================================================================  KHUNG 9 — CT
GX = -0.95                    # vị trí vòng quay CT (ngang ngực người bệnh)


def _ell2d(img, cx, cy, rx, ry, col, w, a, n=48):
    P = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n)]
    for p, q in zip(P, P[1:]):
        draw_line(img, p, q, col, w, a)


def _slice2d(img, add, cx, cy, s, detail, streak, u, a=1.0):
    """Lát cắt ngang ngực vẽ 2D trên màn máy tính: thân, hai phổi, tim, cột sống, xương ức."""
    if streak > 0:                                            # vệt chiếu ngược (back-projection) mờ dần
        for i in range(18):
            ang = i * math.pi / 18
            dx, dy = math.cos(ang) * 240 * s, math.sin(ang) * 240 * s
            draw_line(img, (cx - dx, cy - dy), (cx + dx, cy + dy), (0.6, 0.7, 0.8), 30 * s, 0.05 * streak * a)
    if detail <= 0:
        return
    k = detail * a
    img.put(RECT, cx, cy, 200 * s, 130 * s, (0.25, 0.27, 0.30), 0.85 * k, z=120 * s)
    for zx in (-1, 1):
        img.put(RECT, cx + zx * 85 * s, cy - 5 * s, 62 * s, 85 * s, (0.04, 0.05, 0.07), k, z=55 * s)
    circle(img, (cx + 25 * s, cy + 18 * s), 46 * s, (0.55, 0.50, 0.52), a=k)
    circle(img, (cx, cy + 102 * s), 24 * s, (0.98, 0.98, 0.95), a=k)
    circle(img, (cx, cy + 102 * s), 10 * s, (0.30, 0.30, 0.32), a=k)
    img.put(RECT, cx, cy - 118 * s, 14 * s, 9 * s, (0.95, 0.95, 0.92), k, z=6 * s)
    for i in range(5):                                        # xương sườn
        ang = -2.6 + i * 0.35
        for zx in (-1, 1):
            x = cx + zx * 195 * s * abs(math.cos(ang))
            y = cy + 125 * s * math.sin(ang) * -1
            circle(img, (x, y), 7 * s, (0.95, 0.95, 0.92), a=k)


def khung9(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((4.4, 4.2, 7.8), (-0.3, 1.2, 0), 38, sy=330)),
                       (3.0, look_at((3.4, 3.8, 7.0), (-0.6, 1.2, 0), 38, sy=330)),
                       (7.0, look_at((2.0, 3.4, 6.6), (-0.9, 1.25, 0), 38, sy=330)),
                       (D, look_at((3.8, 4.0, 6.8), (-0.6, 1.2, 0), 38, sy=330))])
    m, s3 = G.scene(cam, 4, 30)
    sl = -1.6 * (1 - in_out_cubic(seg(u, 0.3, 2.8)))          # người bệnh trượt vào vòng quay
    glass = seg(u, 8.6, 9.4)
    couch(s3, 1.0, slide=sl)
    patient(s3, 1.0, slide=sl, glass=glass)
    ct_scanner(s3, add, GX, a=1.0 - 0.6 * glass, glow=seg(u, 3.0, 3.6))
    if 3.0 < u < 8.8:                                         # ống tia X + đầu thu quay quanh
        th = 2.4 * (u - 3.0) ** 1.15
        c = np.array([GX, 1.3, 0.0])
        d = np.array([0.0, math.cos(th), math.sin(th)])
        src = c + d * 1.0
        s3.sphere(src, 0.09, (1.0, 1.0, 1.1), 1.0)
        s3.glow(add, src, 0.5, G.C_X * 0.8)
        side = np.cross([1.0, 0, 0], d)
        for j in range(-4, 5):
            q = c - d * 1.0 + side * j * 0.12
            s3.line(src, q, tuple(np.minimum(G.C_X, 1)), px=1.6, a=0.45)
            s3.sphere(q, 0.035, (0.4, 0.9, 1.0), 0.9)
    if u > 9.0:                                               # các lát cắt dựng lại xếp dọc thân
        for i, x in enumerate(np.linspace(-1.45, -0.35, 6)):
            k = seg(u, 9.0 + 0.25 * i, 9.4 + 0.25 * i)
            if k > 0:
                ct_slice(s3, add, x + sl, a=k * 0.9, detail=k, size=0.85)
    G.flush(img, m, s3)
    wipe(img, ribbon("CT SCAN", 58), CX, TOP, u, 0.2)
    pop_in(img, chip("X-ray film: all layers overlap", 40, fg=G.T_INK), CX, FORM_Y, u, 0.6, 3.0)
    # màn hình máy tính
    if u > 4.6:
        ka = seg(u, 4.6, 5.0)
        panel(img, 190, 520, 890, 960, alpha=ka)
        _slice2d(img, add, 540, 745, 1.15, detail=seg(u, 7.2, 8.6), streak=seg(u, 4.8, 6.0) * (1 - seg(u, 7.6, 8.8)),
                 u=u, a=ka)
        pop_in(img, chip("hundreds of angles", 38, fg=G.T_X), CX, 1010, u, 4.2, 7.0)
        pop_in(img, chip("computer", 38, fg=G.T_INK), 300, 1010, u, 7.2, 9.0)
        pop_in(img, chip("slice", 40, fg=G.T_INK), 780, 1010, u, 8.4)
    return None


# =====================================================================  KHUNG 10 — soi hành lí
def _bag_items(m, p, a):
    """Đồ trong vali: quần áo (khối mềm), sách, chiếc kéo kim loại."""
    for i, (x, z) in enumerate(((-0.35, -0.15), (0.0, 0.18), (0.32, -0.12))):
        m.draw(box_mesh((0.36, 0.16, 0.30), 0.07), xform=T(p + (x, -0.05 + 0.02 * i, z)), color=(0.85, 0.45, 0.30),
               alpha=a)
    m.draw(box_mesh((0.26, 0.06, 0.36), 0.01), xform=T(p + (0.38, 0.08, 0.12)), color=(0.30, 0.55, 0.40), alpha=a)
    sc = T(p + (-0.05, 0.10, -0.02)) @ Ry(0.5)
    for sg in (-1, 1):
        blade = tube_along([(-0.28, 0, -0.06 * sg), (0.25, 0, 0.05 * sg)], 0.018, 8)
        m.draw(blade, xform=sc, color=(0.80, 0.84, 0.92), metal=0.95, alpha=1.0)
        th = np.linspace(0, 2 * math.pi, 20, endpoint=False)
        ringp = np.stack([-0.36 + 0.07 * np.cos(th), np.zeros_like(th), -0.09 * sg + 0.05 * np.sin(th)], 1)
        m.draw(tube_along(ringp, 0.014, 6, closed=True), xform=sc, color=(0.25, 0.25, 0.28), alpha=1.0)


def _scan_image(img, add, x0, y0, x1, y1, rev, u, frame):
    """Ảnh màu trên màn hình soi: hữu cơ cam, sách xanh lá, kim loại xanh dương; hiện dần theo rev."""
    xe = x0 + (x1 - x0) * rev
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    def ok(x):
        return x < xe

    for i, (dx, dy) in enumerate(((-130, -40), (0, 50), (120, -30))):
        if ok(cx + dx - 60):
            img.put(RECT, cx + dx, cy + dy, 85, 60, (1.0, 0.62, 0.25), 0.75, z=36)
    if ok(cx + 150):
        img.put(RECT, cx + 170, cy + 55, 40, 58, (0.30, 0.85, 0.45), 0.85, z=6)
    if ok(cx - 120):                                          # chiếc kéo
        bx, by = cx - 20, cy - 5
        for sg in (-1, 1):
            draw_line(img, (bx - 120, by - 20 * sg), (bx + 110, by + 22 * sg), (0.15, 0.35, 1.25), 11, 1.0)
            circle(img, (bx - 150, by - 32 * sg), 24, (0.15, 0.35, 1.25), width=9, a=1.0)
        add_glow(add, bx, by, 180, (0.1, 0.25, 0.9))
        if frame > 0:
            blink = 0.55 + 0.45 * math.sin(u * 10)
            for p, q in (((bx - 200, by - 75), (bx + 140, by - 75)), ((bx + 140, by - 75), (bx + 140, by + 75)),
                         ((bx + 140, by + 75), (bx - 200, by + 75)), ((bx - 200, by + 75), (bx - 200, by - 75))):
                draw_line(img, p, q, (1.3, 0.15, 0.15), 6, frame * blink)
    if rev < 1:
        draw_line(img, (xe, y0 + 10), (xe, y1 - 10), (0.6, 0.9, 1.2), 3, 0.8)
    img.put(RECT, cx, cy, (x1 - x0) / 2 - 20, (y1 - y0) / 2 - 20, (0.9, 0.9, 0.95), 0.0, z=10)


def khung10(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((-4.4, 3.6, 7.6), (-1.2, 0.6, 0), 38, sy=300)),
                       (3.0, look_at((-2.0, 3.4, 7.2), (0.2, 0.6, 0), 38, sy=300)),
                       (D, look_at((2.6, 3.6, 7.4), (1.0, 0.6, 0), 38, sy=300))])
    m, s3 = G.scene(cam, 4, 30)
    m.draw(box_mesh((9.0, 0.12, 1.3), 0.03), xform=T((0, 0.0, 0)), color=(0.12, 0.12, 0.14), metal=0.2)
    for i in range(18):                                       # vạch băng chuyền chạy
        x = -4.5 + ((i * 0.5 + u * 0.6) % 9.0)
        s3.line((x, 0.065, -0.62), (x, 0.065, 0.62), (0.3, 0.3, 0.34), px=2.0, a=0.6)
    bx = -4.2 + 4.0 * out_cubic(seg(u, 0.2, 2.8)) + 1.6 * seg(u, 3.0, 6.5)
    p = np.array([bx, 0.36, 0.0])
    inside = seg(u, 2.4, 3.0)
    _bag_items(m, p, a=1.0)
    m.draw(box_mesh((1.25, 0.58, 0.85), 0.08), xform=T(p), color=(0.20, 0.30, 0.48), metal=0.2,
           alpha=1.0 - 0.72 * inside)
    m.draw(box_mesh((2.0, 1.9, 1.9), 0.05), xform=T((0.6, 0.95, 0)), color=(0.80, 0.82, 0.86), metal=0.3, alpha=0.18)
    if u > 2.6:                                               # quạt tia X quét từ trên xuống
        src = np.array([0.6, 1.85, 0.0])
        for z in np.linspace(-0.6, 0.6, 9):
            s3.beam(add, src, (0.6, 0.07, z), 0.05, G.C_X * 0.10 * seg(u, 2.6, 3.0))
        s3.glow(add, src, 0.4, G.C_X * 0.6)
    G.flush(img, m, s3)
    wipe(img, ribbon("AIRPORT SCANNER", 56), CX, TOP, u, 0.2)
    if u > 3.0:
        ka = seg(u, 3.0, 3.4)
        panel(img, 150, 520, 930, 900, alpha=ka)
        _scan_image(img, add, 150, 520, 930, 900, seg(u, 3.2, 6.6), u, frame=seg(u, 7.6, 8.0))
    pop_in(img, chip("denser / heavier → absorbs more", 38, fg=G.T_INK), CX, 960, u, 4.2, 7.2)
    pop_in(img, chip("metal", 42, fg=(30, 70, 200)), 820, 960, u, 7.6)
    return None


# =====================================================================  KHUNG 11 — ứng dụng gamma
TUM = np.array([0.55, 0.35, 0.25])


def khung11(img, add, u, D):
    if u < 7.6:                                              # (1) xạ trị: chùm gamma hội tụ vào khối u
        cam = cam_path(u, [(0.0, look_at((2.0, 1.4, 11.5), (0, 0, 0), 38)),
                           (7.6, look_at((-4.5, 2.6, 9.8), (0.2, 0.2, 0), 38))])
        m, s3 = G.scene(cam, 5, 40)
        fa = 1 - seg(u, 7.3, 7.6)
        shrink = seg(u, 5.0, 7.2)
        s3.sphere((0, 0, 0), 2.55, (0.55, 0.62, 0.78), 0.45 * fa, glassy=True)
        s3.sphere((0, 0.25, 0), 2.05, (0.85, 0.55, 0.62), 0.25 * fa, glassy=True)
        s3.sphere((0, -2.75, -0.5), 0.85, (0.55, 0.62, 0.78), 0.2 * fa, glassy=True)
        s3.sphere(TUM, 0.36 * (1 - 0.65 * shrink), C_CANCER, fa)
        Sx, Dx = beam_sources(96, 7.0)
        n_on = 96 * seg(u, 2.0, 5.0)
        for i in range(int(n_on)):
            s3.beam(add, Sx[i], TUM, 0.06, G.C_G * 0.05 * fa)
            s3.beam(add, TUM, TUM - Dx[i] * 2.6, 0.06, G.C_G * 0.02 * fa)
        s3.glow(add, TUM, 1.0 + 2.0 * seg(u, 2.0, 5.0), np.array([1.3, 0.6, 1.4]) * 0.6 * seg(u, 2.0, 5.0) * fa)
        G.flush(img, m, s3)
        pop_in(img, chip("radiotherapy", 46, fg=G.T_G), CX, 1330, u, 2.2, 7.4)
        G.chip_at(img, cam, TUM, "tumor", u, 1.0, 5.0, dx=230, dy=0, fg=(190, 40, 50), size=38)
    elif u < 10.9:                                           # (2) khử trùng: dụng cụ + thực phẩm qua vùng gamma
        v = u - 7.6
        cam = look_at((1.0, 3.8, 9.0), (0, 0.9, 0), 38, sy=60)
        m, s3 = G.scene(cam, 4, 30)
        fa = seg(u, 7.6, 7.9) * (1 - seg(u, 10.6, 10.9))
        m.draw(box_mesh((9.0, 0.1, 1.2), 0.03), xform=T((0, 0, 0)), color=(0.14, 0.14, 0.16), alpha=fa if fa < 1 else 1)
        m.draw(box_mesh((1.2, 0.3, 1.6), 0.05), xform=T((0, 2.4, 0)), color=G.C_LEAD, metal=0.4)
        for z in np.linspace(-0.5, 0.5, 6):
            s3.beam(add, (0, 2.2, z), (0, 0.1, z), 0.25, G.C_G * 0.12 * fa)
        for i in range(6):
            x = -3.6 + i * 1.3 + v * 0.9
            item = i % 2
            p = np.array([x, 0.32, 0.0])
            if item == 0:
                m.draw(box_mesh((0.8, 0.45, 0.6), 0.04), xform=T(p), color=(0.85, 0.88, 0.92), alpha=1.0)
            else:
                for k in range(3):
                    m.draw(sphere_mesh(0.2, 16), xform=T(p + (-0.25 + 0.25 * k, -0.02, 0.1 * (k - 1))),
                           color=(0.85, 0.20, 0.18), metal=0.3)
            clean = min(1.0, max(0.0, (x + 0.1) / 0.4))
            for b in range(4):
                q = p + (0.25 * math.cos(b * 1.7 + i), 0.28, 0.2 * math.sin(b * 2.3 + i))
                if clean < 1:
                    s3.sphere(q, 0.05, (0.3, 1.1, 0.4), 1 - clean)
        G.flush(img, m, s3)
        pop_in(img, chip("sterilization", 46, fg=G.T_G), CX, 1330, u, 7.9, 10.7)
        pop_in(img, chip("medical tools · food", 38, fg=G.T_INK), CX, FORM_Y, u, 8.4, 10.7)
    else:                                                     # (3) dò vết nứt trong vật đúc
        cam = cam_path(u, [(10.9, look_at((2.8, 3.4, 13.5), (0.2, 0, 0), 38, sy=60)),
                           (D, look_at((1.8, 3.0, 13.0), (0.3, 0, 0), 38, sy=60))])
        m, s3 = G.scene(cam, 4, 30)
        m.draw(box_mesh((0.9, 0.9, 0.9), 0.05), xform=T((-2.6, 0, 0)), color=G.C_LEAD, metal=0.4)
        m.draw(box_mesh((0.06, 0.4, 0.06), 0.01), xform=T((0.2, 0.0, 0.0)) @ Rz(0.5), color=(0.05, 0.05, 0.06))
        m.draw(box_mesh((1.4, 1.6, 1.4), 0.08), xform=T((0.2, 0, 0)), color=(0.55, 0.57, 0.62), metal=0.7, alpha=0.55)
        m.draw(box_mesh((0.05, 2.0, 1.8), 0.01), xform=T((2.2, 0, 0)), color=(0.72, 0.74, 0.78))
        on = seg(u, 11.0, 11.5)
        for y in np.linspace(-0.7, 0.7, 7):
            for z in (-0.5, 0.0, 0.5):
                s3.line((-2.1, y * 0.2, z * 0.2), (2.15, y, z), tuple(np.minimum(G.C_G, 1)), px=1.6, a=0.35 * on)
        dk = seg(u, 11.8, 12.6)
        m.draw(box_mesh((0.06, 0.55, 0.12), 0.02), xform=T((2.16, 0.0, 0.0)) @ Rx(0.5), color=(0.08, 0.08, 0.10),
               alpha=max(0.01, dk))
        G.flush(img, m, s3)
        pop_in(img, chip("flaw detection", 46, fg=G.T_G), CX, 1330, u, 11.1)
        G.chip_at(img, cam, (2.2, 0.0, 0.0), "crack!", u, 12.6, None, dx=0, dy=-160, fg=(190, 40, 50), size=38)
    wipe(img, ribbon("GAMMA AT WORK", 58), CX, TOP, u, 0.2)
    return None


# =====================================================================  KHUNG 12 — chặn bằng gì?
OBS = [  # (y, độ dày, màu, nhãn, metal, chỉ lane gamma?)
    (-2.6, 0.04, (0.92, 0.90, 0.84), "paper", 0.0),
    (-1.5, 0.35, (0.86, 0.64, 0.52), "hand", 0.0),
    (-0.2, 0.10, G.C_LEAD, "lead ~mm", 0.5),
    (1.3, 0.55, G.C_LEAD, "thick lead ~cm", 0.5),
    (3.1, 1.10, (0.58, 0.58, 0.56), "concrete ~m", 0.0),
]
X_STOP_T, G_THICK_T, G_STOP_T = 4.0, 6.6, 9.6


def _front(u, t0, y0, y1, t1):
    return y0 + (y1 - y0) * seg(u, t0, t1)


def khung12(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((6.6, -0.6, 24.5), (0, -0.2, 0), 38, sy=-190)),
                       (4.6, look_at((7.0, 0.2, 25.0), (0, 0.2, 0), 38, sy=-190)),
                       (D, look_at((6.6, 1.4, 25.5), (0, 0.4, 0), 38, sy=-190))])
    m, s3 = G.scene(cam, 6, 40)
    for y, th, col, lab, met in OBS:
        m.draw(box_mesh((3.4, th, 1.6), 0.03), xform=T((0, y, 0)), color=col, metal=met)
    src_y = -3.8
    m.draw(box_mesh((3.0, 0.5, 0.8), 0.05), xform=T((0, src_y - 0.2, 0)), color=(0.30, 0.31, 0.35), metal=0.4)
    # tia X (lane trái) dừng ở tấm chì mỏng; gamma (lane phải) yếu dần, dừng ở bê tông
    lanes = [(-0.8, G.C_X, [(OBS[2][0] - 0.05, 1.0)], X_STOP_T),
             (0.8, G.C_G, [(OBS[2][0], 1.0), (OBS[3][0], 0.75), (OBS[4][0] - 0.55, 0.45)], G_STOP_T)]
    for x, col, segs, t_end in lanes:
        stop = segs[-1][0]
        head_y = src_y + (stop - src_y) * seg(u, 0.6, t_end)
        y0 = src_y
        for yb, k in segs:
            y1 = min(head_y, yb)
            if y1 > y0:
                s3.beam(add, (x, y0, 0), (x, y1, 0), 0.22, col * 0.16 * k)
                for j in range(4):
                    ph = (u * 0.8 + j / 4) % 1.0
                    yy = y0 + (y1 - y0) * ph
                    G.photon(s3, add, (x, yy, 0), (0, 1, 0), col, u, a=0.8 * k, length=0.6, lam=0.12, amp=0.06,
                             up=(1, 0, 0))
            y0 = yb + 0.3
        if head_y >= stop - 0.02:
            s3.glow(add, (x, stop, 0.3), 0.9 + 0.2 * math.sin(u * 9), col * 0.6)
    G.flush(img, m, s3)
    wipe(img, ribbon("WHAT STOPS THEM?", 56), CX, TOP, u, 0.2)
    for i, (y, th, col, lab, met) in enumerate(OBS):
        t0 = [0.8, 1.4, 2.6, 5.8, 9.0][i]
        G.chip_at(img, cam, (-1.7, y, 0.8), lab, u, t0, None, dx=-90, dy=0, fg=G.T_LEAD if met else G.T_INK, size=34,
                  ymin=420, ymax=1480)
    pop_in(img, chip("X-ray stopped", 40, fg=G.T_X), 290, LOW, u, X_STOP_T + 0.3)
    pop_in(img, chip("γ still through", 40, fg=G.T_G), 790, LOW, u, 5.0, G_STOP_T)
    pop_in(img, chip("γ stopped", 40, fg=G.T_G), 790, LOW, u, G_STOP_T + 0.3)
    return impact_shake(u, G_STOP_T, 4.0)


# =====================================================================  KHUNG 13 — an toàn bức xạ
def _card13(img, add, i, x0, y0, x1, y1, u, t0):
    if u < t0:
        return
    k = out_cubic(seg(u, t0, t0 + 0.45))
    off = (1 - k) * 600
    panel(img, x0 + off, y0, x1 + off, y1, alpha=k)
    cx, cy = (x0 + x1) / 2 + off, (y0 + y1) / 2
    title = ["TIME", "DISTANCE", "SHIELDING"][i]
    line(img, title, x0 + 40 + off, cy - 40, u, t0 + 0.15, None, style="h1", color=(255, 230, 160), align="left")
    sub = ["shorter exposure", "2× distance → ¼ dose", "lead, concrete"][i]
    line(img, sub, x0 + 40 + off, cy + 45, u, t0 + 0.3, None, style="label", color=(200, 210, 230), align="left")
    ix, iy = x1 - 130 + off, cy
    if i == 0:                                               # đồng hồ đếm ngược
        G.ring2d(img, (ix, iy), 62, (0.7, 0.75, 0.85), a=k, width=5)
        frac = 1 - seg(u, t0 + 0.3, t0 + 1.6)
        G.ring2d(img, (ix, iy), 62, (1.0, 0.75, 0.3), a=k, width=9, frac=max(0.01, frac))
        ang = -math.pi / 2 + 2 * math.pi * frac
        draw_line(img, (ix, iy), (ix + 45 * math.cos(ang), iy + 45 * math.sin(ang)), (1.0, 0.75, 0.3), 5, k)
    elif i == 1:                                             # nguồn điểm: xa gấp đôi -> tia thưa đi
        sx = ix - 120
        circle(img, (sx, iy), 12, (0.55, 0.85, 1.3), a=k)
        add_glow(add, sx, iy, 70, (0.3, 0.6, 1.0))
        d = 60 + 110 * in_out_cubic(seg(u, t0 + 0.4, t0 + 1.4))
        for j in range(9):
            ang = -0.6 + j * 0.15
            draw_line(img, (sx, iy), (sx + 200 * math.cos(ang), iy + 200 * math.sin(ang)), (0.5, 0.8, 1.2), 2, 0.5 * k)
        h = 40
        draw_line(img, (sx + d, iy - h), (sx + d, iy + h), (1.0, 0.85, 0.4), 8, k)
    else:                                                    # tấm chì chặn tia
        for j in range(4):
            yy = iy - 45 + j * 30
            draw_line(img, (ix - 120, yy), (ix - 10, yy), (0.55, 0.85, 1.3), 4, k)
        img.put(RECT, ix, iy, 16, 70, (0.30, 0.31, 0.35), k, z=4)


def khung13(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((4.6, 4.4, 7.8), (0.0, 1.5, 0), 38, sy=120)),
                       (5.4, look_at((5.6, 4.6, 7.2), (0.8, 1.5, 0), 38, sy=120)),
                       (D, look_at((5.8, 4.8, 7.4), (0.9, 1.5, 0), 38, sy=120))])
    m, s3 = G.scene(cam, 4, 30)
    couch(s3, 1.0)
    patient(s3, 1.0)
    ap = seg(u, 0.6, 1.4)                                    # áo chì phủ bụng / chậu
    if ap > 0:
        s3.quads(box((-0.35, 1.35 + 0.4 * (1 - ap), 0.0), (0.75, 0.08, 0.80)), G.C_LEAD, ap, metal=0.4)
    s3.quads(box((-0.95, 3.0, 0.0), (0.7, 0.5, 0.7)), (0.80, 0.82, 0.86), 1.0, metal=0.4)      # đầu phát
    s3.line((-0.95, 2.75, 0), (-0.95, 1.4, 0), tuple(np.minimum(G.C_X, 1)), px=2.0, a=0.35)
    s3.quads(box((3.0, 1.2, -0.3), (0.12, 2.4, 2.2)), (0.32, 0.34, 0.38), 1.0, metal=0.3)         # vách chì
    s3.quads(box((2.94, 1.6, -0.3), (0.04, 0.7, 1.2)), (0.45, 0.70, 0.85), 0.45, metal=0.9)      # kính chì
    s3.quads(box((3.6, 0.5, -0.3), (0.8, 1.0, 1.2)), (0.25, 0.27, 0.32), 1.0)                    # bàn điều khiển
    s3.glow(add, (3.4, 1.05, -0.3), 0.4, np.array([0.3, 1.0, 0.6]) * 0.5)
    G.flush(img, m, s3)
    dim = seg(u, 5.6, 6.3)
    if dim > 0:
        img.put(RECT, CX, 960, 560, 980, (0.02, 0.03, 0.05), 0.55 * dim)
    G.chip_at(img, cam, (-0.35, 1.45, 0), "lead apron", u, 1.4, 5.6, dx=-120, dy=-140, fg=G.T_LEAD, size=40)
    G.chip_at(img, cam, (3.0, 2.5, 0), "behind the shield", u, 3.8, 5.6, dx=-60, dy=-120, fg=G.T_INK, size=40)
    wipe(img, ribbon("RADIATION SAFETY", 56), CX, TOP, u, 5.4)
    for i, t0 in enumerate((6.8, 7.9, 9.0)):
        y0 = 560 + i * 300
        _card13(img, add, i, 100, y0, 980, y0 + 250, u, t0)
    return None


# =====================================================================  KHUNG 14 — tổng kết + câu hỏi
APPS = [("mw", "radio"), ("vhf", "microwave"), ("ir", "thermal cam"), ("vis", "rainbow"), ("uv", "UV lamp"),
        ("xray", "X-ray photo"), ("gamma", "radiotherapy")]


def khung14(img, add, u, D):
    y = 820
    fade1 = 1 - seg(u, 6.4, 7.0)
    X = G.spectrum_bar(img, add, u, 70, 1010, y, 64, a=1.0, labels=True)
    if u > 0.3:                                              # một sợi sóng chạy suốt thước
        xs = np.linspace(70, 1010, 700)
        lg = G.LOG_L + (G.LOG_R - G.LOG_L) * (xs - 70) / 940
        lam = 5 + 250 * ((lg - G.LOG_R) / (G.LOG_L - G.LOG_R)) ** 2.0
        ph = np.r_[0, np.cumsum(2 * math.pi * np.diff(xs) / lam[1:])] - u * 7
        pts = list(zip(xs, y - 110 + 30 * np.sin(ph)))
        ka = seg(u, 0.3, 1.0)
        for i in range(len(pts) - 1):
            draw_line(img, pts[i], pts[i + 1], G.band_color(lg[i]), 4, ka)
    for i, (key, app) in enumerate(APPS):
        l0, l1 = [(b[2], b[3]) for b in G.BANDS if b[0] == key][0]
        xc = X((l0 + l1) / 2)
        yy = 470 + 75 * (i % 3)
        xx = min(max(xc, 160), 920)
        t0 = 1.0 + 0.45 * i
        k = seg(u, t0, t0 + 0.3) * fade1
        draw_line(img, (xc, y - 40), (xc, yy + 28), (0.7, 0.72, 0.8), 2, 0.6 * k)
        pop_in(img, chip(app, 30, fg=G.T_X if key == "xray" else (G.T_G if key == "gamma" else G.T_INK),
                         angle=(-2 if i % 2 else 2)), xx, yy, u, t0, 6.4)
    wipe(img, ribbon("THE FULL SPECTRUM", 56), CX, TOP, u, 0.2, 6.6)
    # câu hỏi: tia X và gamma bay vào từ trường
    if u > 6.8:
        G.field_grid(img, u, 6.8, box=(90, 1010, 990, 1380))
        frz = 9.6
        tt = min(u, frz)
        reach = 120 + 520 * out_cubic(seg(tt, 7.4, frz))
        for yb, col, lab, tc in ((1110, (0.55, 0.85, 1.35), "X-ray", G.T_X), (1290, (0.72, 0.22, 1.30), "γ", G.T_G)):
            pts = [(x, yb + 12 * math.sin(x * 0.12 - tt * 14)) for x in np.linspace(90, reach, 90)]
            for p, q in zip(pts, pts[1:]):
                draw_line(img, p, q, col, 5, 1.0)
            add_glow(add, reach, yb, 90, tuple(np.asarray(col) * 0.5))
            pop_in(img, chip(lab, 36, fg=tc), 170, yb - 60, u, 7.3)
            if u > frz:
                pulse = 0.6 + 0.4 * math.sin(u * 7)
                line(img, "?", reach + 70, yb, u, frz + 0.1, None, style="display", color=(255, 220, 120), a=pulse)
        wipe(img, ribbon("WHICH ONE BENDS?", 56), CX, TOP, u, 7.0)
        pop_in(img, chip("X-ray & γ in a magnetic field", 40, fg=G.T_INK), CX, FORM_Y, u, 7.5)
        pop_in(img, chip("comment your answer", 42, fg=(176, 22, 30)), CX, 1460, u, 10.6)
    return None
