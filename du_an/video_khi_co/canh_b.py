"""Khung 5–7: ai nguy hiểm nhất, CO còn từ đâu · bên trong máy báo CO · sưởi sao cho an toàn."""

import math

import numpy as np

from core.engine import RECT
from core.khong_gian import cam_path
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk

N_BEP_DAT = "Ảnh minh hoạ: bếp đất nung đốt than, Tanzania\nAgness Abubakar Saidi, CC BY-SA 4.0, Wikimedia Commons"
N_MAY = "Ảnh: máy báo khí CO gắn tường, Hà Lan\nDonald Trung Quoc Don, CC BY-SA 4.0, Wikimedia Commons"
N_CB = "Ảnh: cảm biến CO điện hoá (ống vàng) trong máy báo\nAug wiki 1257, CC BY-SA 4.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "[Trẻ nhỏ], [phụ nữ mang thai],",
    "[người già] và người [bệnh tim phổi]",
    "bị ảnh hưởng [nhanh và nặng hơn].",
    "Và CO không chỉ đến từ than:",
    "[bếp củi],",
    "[máy phát điện] chạy trong nhà,",
    "[ô tô nổ máy] trong ga ra đóng kín,",
    "đều có thể sinh ra",
    "lượng CO [chết người].",
])


def khoi_xa(s3, p, d, u, k=1.0, n=14):
    """Khói xả chứa CO: chấm xám nở to và trôi theo hướng d."""
    d = np.asarray(d, float)
    for i in range(n):
        ph = (u * 0.5 + i / n) % 1.0
        q = np.asarray(p, float) + d * ph * 1.6 + np.array([0.15 * math.sin(i * 2.1), 0.5 * ph * ph, 0.2 * math.cos(i)])
        s3.sphere(tuple(q), (0.05 + 0.22 * ph) * k, G.C_CO, a=0.5 * (1 - ph) * k)


def ve_ga_ra(m, s3, add, u, a=1.0, k_car=1.0, k_gen=1.0):
    m.draw(G.box_mesh((7.0, 0.06, 5.0)), xform=T((0, -0.03, -0.5)), color=(0.36, 0.36, 0.38), alpha=a)
    m.draw(G.box_mesh((7.0, 2.8, 0.1)), xform=T((0, 1.4, -3.0)), color=(0.62, 0.60, 0.58), alpha=a)
    m.draw(G.box_mesh((0.1, 2.8, 5.0)), xform=T((-3.5, 1.4, -0.5)), color=(0.58, 0.56, 0.55), alpha=a)
    for k in range(8):                      # cửa cuốn đóng trên tường sau
        m.draw(G.box_mesh((2.6, 0.24, 0.06)), xform=T((0.6, 0.15 + 0.27 * k, -2.93)), color=(0.5, 0.52, 0.56),
               metal=0.5, alpha=a)
    # ô tô
    X = T((-0.6, 0, -1.2))
    body = (0.15, 0.45, 0.85)
    m.draw(G.box_mesh((2.4, 0.55, 1.1), bevel=0.18), xform=X @ T((0, 0.55, 0)), color=body, metal=0.5, alpha=a)
    m.draw(G.box_mesh((1.3, 0.5, 1.0), bevel=0.2), xform=X @ T((-0.1, 1.0, 0)), color=(0.2, 0.3, 0.45), metal=0.6,
           alpha=a)
    for wx in (-0.8, 0.8):
        for wz in (-0.55, 0.55):
            m.draw(G.cylinder_mesh(0.3, 0.2, 24), xform=X @ T((wx, 0.3, wz)) @ Rx(math.pi / 2),
                   color=(0.08, 0.08, 0.09), alpha=a)
    if k_car > 0:
        khoi_xa(s3, G.apply(X, (1.25, 0.35, 0.3)), (1.0, 0.1, 0.3), u, k_car)
    # máy phát điện
    Xg = T((2.0, 0, -1.8))
    m.draw(G.box_mesh((0.8, 0.55, 0.55), bevel=0.05), xform=Xg @ T((0, 0.35, 0)), color=(0.95, 0.65, 0.1), alpha=a)
    m.draw(G.box_mesh((0.9, 0.06, 0.6)), xform=Xg @ T((0, 0.66, 0)), color=(0.15, 0.15, 0.15), alpha=a)
    if k_gen > 0:
        khoi_xa(s3, G.apply(Xg, (0.0, 0.75, 0.0)), (-0.3, 0.6, 0.6), u * 1.3, k_gen)


def khung5(img, add, u, D):
    t3, t4, t5 = t(PD5, 3), t(PD5, 4), t(PD5, 5)
    # nền: hemoglobin xoay chậm, tối (giữ mạch hình từ khung 3)
    ah = 1 - smooth(seg(u, t3 - 0.3, t3 + 0.3))
    if ah > 0.01:
        camh = lk((0.0, 0.8, 8.5), (0, -0.6, 0), 40)
        m, s3 = G.scene(camh, 3, 30)
        R = Ry(u * 0.3)
        s0 = G.HB_SITES
        G.HB_SITES = [G.apply(R, d) for d in s0]
        G.ve_hemoglobin(m, s3, add, u, a=0.55 * ah, co=(1, 0.6, 1, 0.3), o2=(0, 0.4, 0, 0.7))
        G.HB_SITES = s0
        G.flush(img, m, s3)
    for i, txt in enumerate(["[trẻ nhỏ]", "[phụ nữ mang thai]", "[người già]", "[bệnh tim, phổi]"]):
        G.chu_tren(img, txt, u, t(PD5, 0) + 0.7 * i if i < 2 else t(PD5, 1) + 0.6 * (i - 2), t3, y=330 + 92 * i,
                   size=66)
    G.chu_tren(img, "nặng hơn, [nhanh hơn]", u, t(PD5, 2), t3, y=760, size=58)
    # ảnh thật bếp than/củi
    ab = 0.0
    if u >= t5 - 0.3:
        cam = cam_path(u, [(t5, lk((4.2, 2.6, 3.4), (0.4, 0.6, -1.4), 42)),
                           (t(PD5, 6), lk((3.6, 2.0, 2.6), (0.0, 0.6, -1.3), 42)),
                           (D, lk((4.4, 2.9, 3.9), (0.0, 0.8, -1.2), 42))])
        m, s3 = G.scene(cam, 10, 60)
        ag = smooth(seg(u, t5 - 0.3, t5 + 0.3))
        ve_ga_ra(m, s3, add, u, a=ag, k_car=smooth(seg(u, t(PD5, 6), t(PD5, 6) + 0.5)),
                 k_gen=smooth(seg(u, t5 + 0.3, t5 + 0.8)))
        G.dam_co(s3, u, 0.6 * seg(u, t(PD5, 7), D), a=ag)
        G.flush(img, m, s3)
        G.nhan(img, cam, (2.0, 0.8, -1.8), "máy phát điện", u, t5 + 0.4, None, dy=-80)
        G.nhan(img, cam, (-0.6, 1.4, -1.2), "ô tô nổ máy", u, t(PD5, 6) + 0.2, None, dy=-70)
    ab = G.anh(img, "bep_dat.jpg", u, t3 - 0.3, t5 + 0.3, cx=0.5, cy=0.5, z=(0.95, 1.06))
    G.toi_duoi(img, 0.6 + 0.4 * ab)
    G.nguon(img, N_BEP_DAT, ab)
    G.chu_tren(img, "bếp than, [bếp củi]", u, t3 + 0.2, t5, y=400)
    G.chu_tren(img, "[ga ra đóng kín]", u, t(PD5, 6), t(PD5, 8), y=380)
    G.chu_tren(img, "lượng CO [chết người]", u, t(PD5, 8), None, y=380)
    G.phu_de_khung(img, u, PD5)


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Mũi của chúng ta [không ngửi được] CO,",
    "nhưng [máy báo CO] thì có.",
    "Bên trong là một [pin điện hoá] nhỏ:",
    "CO đi vào",
    "bị [ô-xi hoá] ở một điện cực,",
    "sinh ra [dòng điện] rất yếu.",
    "Càng nhiều CO,",
    "dòng điện [càng lớn].",
    "[Vượt ngưỡng], máy [hú còi],",
    "kể cả khi bạn đang [ngủ say].",
])

WIRE = [(0.62, 0.35, 0), (1.35, 0.35, 0), (1.35, -0.35, 0), (0.62, -0.35, 0)]


def _wire_pt(k):
    """Điểm trên dây ngoài, k 0..1 (từ điện cực trên vòng ra điện cực dưới)."""
    L = [np.linalg.norm(np.subtract(WIRE[i + 1], WIRE[i])) for i in range(3)]
    s = k * sum(L)
    for i in range(3):
        if s <= L[i]:
            return np.asarray(WIRE[i]) + (np.subtract(WIRE[i + 1], WIRE[i])) * (s / L[i])
        s -= L[i]
    return np.asarray(WIRE[-1], float)


def ve_pin_dien_hoa(m, s3, add, u, a, lv):
    """Pin điện hoá cắt đứng: màng lọc, điện cực làm việc, chất điện phân, điện cực đối; dây ngoài."""
    m.draw(G.cylinder_mesh(0.62, 0.7, 48), xform=T((0, 0, 0)), color=(1.0, 0.92, 0.45), alpha=0.28 * a, glow=0.1)
    m.draw(G.cylinder_mesh(0.6, 0.05, 48), xform=T((0, 0.35, 0)), color=(0.25, 0.25, 0.28), metal=0.6, alpha=a)
    m.draw(G.cylinder_mesh(0.6, 0.05, 48), xform=T((0, -0.35, 0)), color=(0.25, 0.25, 0.28), metal=0.6, alpha=a)
    m.draw(G.cylinder_mesh(0.62, 0.03, 48), xform=T((0, 0.52, 0)), color=(0.85, 0.85, 0.9), alpha=0.6 * a)
    m.draw(G.tube_along(tuple(WIRE), 0.025, 10), color=(0.85, 0.55, 0.2), metal=0.7, alpha=a)
    # CO vào → CO2 ra
    n = 8
    for i in range(n):
        if G.hsh(i, 3) > lv:
            continue
        ph = (u / 2.2 + i / n) % 1.0
        site = np.array([0.45 * math.cos(i * 2.3), 0.4, 0.45 * math.sin(i * 2.3)])
        if ph < 0.5:
            k = smooth(ph / 0.5)
            G.phan_tu(s3, site + (0, 1.4 * (1 - k), 0), "CO", a=a, r=0.08, rot=i)
        else:
            k = (ph - 0.5) / 0.5
            G.phan_tu(s3, site + (0.2 * math.sin(i), 1.5 * k, 0), "CO2", a=a * (1 - k), r=0.08, rot=i + u)
            if ph < 0.56:
                s3.glow(add, tuple(site), 0.5 * a, (1.0, 0.9, 0.5))
    # electron chạy trên dây
    ne = int(3 + 16 * lv)
    for j in range(ne):
        k = (u * (0.25 + 0.6 * lv) + j / ne) % 1.0
        s3.sphere(tuple(_wire_pt(k) + (0, 0, 0.0)), 0.04, G.C_E, a=a)
    s3.glow(add, (1.35, 0, 0), 0.5 * lv * a, G.C_E)


def khung6(img, add, u, D):
    t2, t3, t6, t8 = t(PD6, 2), t(PD6, 3), t(PD6, 6), t(PD6, 8)
    a0 = G.anh(img, "may_bao_co.jpg", u, -0.4, t2 + 0.2, cx=0.5, cy=0.45, z=(0.95, 1.08))
    a1 = G.anh(img, "cam_bien_co.jpg", u, t2, t3 + 0.3, cx=0.5, cy=0.5, z=(1.0, 1.12))
    if u > t3 - 0.3 and u < t8 + 0.3:
        cam = cam_path(u, [(t3, lk((0.4, 1.6, 3.6), (0.4, 0.1, 0), 40)), (t6, lk((1.2, 1.2, 3.2), (0.5, 0.1, 0), 40)),
                           (t8, lk((0.8, 1.5, 3.4), (0.5, 0.1, 0), 40))])
        ap = smooth(seg(u, t3 - 0.3, t3 + 0.2)) * (1 - smooth(seg(u, t8 - 0.2, t8 + 0.3)))
        m, s3 = G.scene(cam, 4, 30)
        lv = 0.25 + 0.75 * smooth(seg(u, t6, t(PD6, 7) + 0.6))
        ve_pin_dien_hoa(m, s3, add, u, ap, lv)
        G.flush(img, m, s3)
        x, y, _ = cam.p((1.35, 0.0, 0))
        G.gauge(img, min(x + 150, 930), y, 100, 0.1 + 0.85 * lv, "dòng điện", red_from=0.75, a=ap)
        G.nhan(img, cam, (0, 0.38, 0.6), "điện cực", u, t(PD6, 4), t6, dx=-150, dy=0, a=ap)
    if u >= t8 - 0.3:
        cam = cam_path(u, [(t8, lk((0.0, 0.1, 1.9), (0, 0, 0), 40)), (D, lk((0.4, 0.2, 2.3), (0, 0, 0), 40))])
        aa = smooth(seg(u, t8 - 0.3, t8 + 0.3))
        m, s3 = G.scene(cam, 3, 30)
        G.ve_may_bao(m, s3, add, T((0, 0, 0)), u, a=aa, alarm=1.0)
        G.flush(img, m, s3)
        x, y, _ = cam.p((0, 0, 0))
        G.song_coi(img, x, y, u, t8, a=aa, r0=220, r1=520)
    G.toi_duoi(img, 0.6 + 0.4 * max(a0, a1))
    G.nguon(img, N_MAY, a0)
    G.nguon(img, N_CB, a1)
    G.chu_tren(img, "cảm biến [điện hoá]", u, t2, t6, y=380)
    G.chu_tren(img, "CO nhiều, [dòng điện lớn]", u, t6, t8, y=380, size=74, width=1000)
    G.chu_tren(img, "vượt ngưỡng: [hú còi]", u, t8, None, y=380)
    G.phu_de_khung(img, u, PD6)


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Máy báo CO gia đình",
    "loại có cảm biến điện hoá",
    "giá khoảng [một triệu rưỡi đồng],",
    "nên gắn [gần phòng ngủ].",
    "Nhưng cách [an toàn nhất]",
    "vẫn là [không đốt than, củi]",
    "trong phòng kín.",
    "Nếu thấy người [đau đầu, lơ mơ]",
    "quanh chậu than:",
    "[mở hết cửa],",
    "đưa ra [chỗ thoáng]",
    "và gọi [115].",
])


def khung7(img, add, u, D):
    t2, t4, t5, t7, t9 = t(PD7, 2), t(PD7, 4), t(PD7, 5), t(PD7, 7), t(PD7, 9)
    cam = cam_path(u, [(0.0, lk((0.9, 1.9, 2.4), (-1.6, 1.5, -0.3), 42)),
                       (t4 - 0.3, lk((1.2, 1.9, 2.6), (-1.4, 1.3, -0.4), 42)),
                       (t4 + 0.8, lk((2.9, 2.5, 3.8), (-0.3, 0.6, -0.8), 42)),
                       (t9, lk((2.6, 2.2, 3.4), (-0.4, 0.6, -0.8), 42)),
                       (D, lk((3.1, 2.6, 4.2), (-0.5, 0.8, -0.6), 42))])
    m, s3 = G.scene(cam, 10, 60)
    gone = smooth(seg(u, t5 + 0.6, t5 + 1.4))
    G.ve_phong(m, s3, add, u, door=0.9 * smooth(seg(u, t9, t9 + 1.0)), win_open=smooth(seg(u, t9 + 0.3, t9 + 1.3)),
               brazier=1 - gone, ember=1 - gone, heater=smooth(seg(u, t5 + 1.0, t5 + 1.8)), warm=0.6,
               person=1.0)
    Xd = T(G.DET_WALL) @ Ry(math.pi / 2)
    G.ve_may_bao(m, s3, add, Xd, u, alarm=0.0)
    G.flush(img, m, s3)
    G.nhan(img, cam, G.DET_WALL, "máy báo CO", u, 0.3, t4, dy=-110)
    if t5 < u < t5 + 1.5:
        x, y, _ = cam.p((G.BRAZIER[0], 0.15, G.BRAZIER[2]))
        G.dau_x(img, x, y, 70, a=smooth(seg(u, t5, t5 + 0.3)) * (1 - seg(u, t5 + 1.0, t5 + 1.5)))
    G.chu_tren(img, "giá ≈ [1.500.000 đ]", u, t2, t4, y=360, size=76)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t2 + 0.2, t4, y=450, size=34, width=1000)
    G.chu_tren(img, "[không đốt than] trong phòng kín", u, t4, t7, y=380, size=70, width=1000)
    for i, txt in enumerate(["[mở hết cửa]", "ra [chỗ thoáng]", "gọi [115]"]):
        G.chu_tren(img, txt, u, (t9, t(PD7, 10), t(PD7, 11))[i], None, y=330 + 100 * i, size=74)
    G.phu_de_khung(img, u, PD7)
