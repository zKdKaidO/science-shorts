"""Khung 5–7: ai nguy hiểm nhất, CO còn từ đâu · bên trong máy báo CO · sưởi sao cho an toàn."""

import math

import numpy as np

from core.engine import RECT
from core.khong_gian import cam_path
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk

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
