"""Khung 2 · Một trận mưa hiếm: cốc mưa năm thường → biển ấm lên (El Niño) → mây vào bờ → mưa lớn, lũ quét."""
import numpy as np

from core.hoat_hinh import out_cubic, seg
from .. import visuals as G
from ..visuals import E, vector_layer

D2 = 12.34
PD2 = G.cum(D2, [
    ("Bình thường, có nơi cả năm", 0.0),
    ("chỉ được [vài giọt mưa].", 1.55),
    ("Nhưng giữa năm nay,", 2.95),
    ("hiện tượng [El Niño]", 4.5),
    ("làm nước biển [ấm lên bất thường],", 5.68),
    ("kéo về những trận [mưa lớn hiếm thấy],", 7.55),
    ("lớn tới mức gây cả [lũ quét].", 9.82),
])
T_BIEN, T_MUA = 2.95, 8.6
HZ = .50
COAST = 560.          # x bờ biển trên màn hình
GY = 960.             # mặt đất / mặt biển


def mat_troi(d, x, y, a, r=70):
    d.oval("fff3b0", x, y, r * 3.2, a=.25 * a, k=3)
    d.oval("fff8d8/ffd25e", x, y, r, a=a, k=2)


def may(d, x, y, s, a, toi=0.):
    c = "f4f7fb/b9c4d2" if toi < .5 else "9aa6b6/5a6676"
    for dx, dy, r in ((-70, 10, 60), (-10, -20, 80), (70, 6, 62), (130, 22, 44), (-120, 26, 40)):
        d.oval(c, x + dx * s, y + dy * s, r * s, r * .8 * s, a=a, k=2)


def bo_bien(y):
    """x của đường bờ biển theo y: bờ cong chéo từ chân trời xuống góc trái dưới."""
    t = np.clip((np.asarray(y, float) - GY) / (1920 - GY), 0, 1)
    return COAST + 120 * t - 520 * t ** 1.6


def mua(d, x0, x1, y0, y1, u, n, a):
    rng = np.random.default_rng(3)
    xs = rng.uniform(x0, x1, n)
    ph = rng.random(n)
    L = y1 - y0
    for x, p in zip(xs, ph):
        y = y0 + ((p + 1.6 * u) % 1.) * L
        d.line("cfeaff", 3, (x, y), (x - 8, y + 34), a=.55 * a)


def khung2(img, add, u, D):
    warm = E(u, 6.0, 7.3)
    G.nen(img, hz=HZ, warm=.3 * warm, dim=.25 * E(u, T_MUA - .6, T_MUA + .4))
    # A · năm thường: nắng gắt, vài giọt rơi vào cốc
    aA = 1 - E(u, T_BIEN, T_BIEN + .4)
    with vector_layer(img) as d:
        mat_troi(d, 820, 420, max(aA, 1 - E(u, 7.4, 8.4)))
        if aA > 0:
            G.coc(d, 540, 720, .03 + .02 * E(u, 1.5, 2.6), aA, 180, 250)
            for k, t in enumerate((1.6, 2.1, 2.55)):
                p = seg(u, t, t + .45)
                if 0 < p < 1:
                    G.giot(d, 540 + 30 * (k - 1), 380 + 340 * p, .9, aA)
    G.tag(img, "Năm thường", 540, 540, aA * E(u, .3, .6), 30)
    G.tieu_de(img, "BÌNH THƯỜNG: [VÀI GIỌT MƯA]", u, 1.5, T_BIEN - .1)
    # B · Thái Bình Dương ấm lên, mây bốc lên, trôi vào đất liền
    aB = E(u, T_BIEN, T_BIEN + .5)
    if aB > 0:
        with vector_layer(img) as d:
            # biển bên trái, bờ cong chéo xuống: xanh → cam khi ấm lên
            c_bien = f"{_hoa(('2f7fc9', 'ff9a4a'), warm)}/{_hoa(('0d3c78', 'b2402a'), warm)}"
            ys = np.linspace(GY - 4, 1920, 40)
            bo = bo_bien(ys)
            d.shape(c_bien, (0, GY - 4), *[(x, y) for x, y in zip(bo, ys)], (0, 1920), a=aB, k=0)
            G.duong(d, "fff1d0", 6, bo, ys, a=.7 * aB)            # vệt sóng vỗ bờ
            for i in range(9):     # sóng
                y = GY + 20 + 100 * i
                xs = np.linspace(0, bo_bien(y) - 20, 40)
                G.duong(d, "d8f0ff", 3, xs, y + 7 * np.sin(xs * .03 + 2.2 * u + i), a=.3 * aB)
            if warm > 0:            # mũi tên nhiệt nhỏ
                for i in range(4):
                    ph = (u * .6 + i / 4) % 1
                    x = 70 + 110 * i
                    d.line("ffd2a0", 5, (x, GY + 160 - 120 * ph), (x, GY + 110 - 120 * ph), a=.7 * warm * aB * (1 - ph))
            # mây: bốc từ biển, trôi sang phải vào đất liền
            m = out_cubic(seg(u, 7.0, 9.2))
            for j, (x0, y0, s) in enumerate(((160, 760, .9), (330, 690, 1.1), (60, 640, .8))):
                ra = E(u, 6.6 + .3 * j, 7.3 + .3 * j)
                may(d, x0 + 520 * m, y0 - 250 * E(u, 6.6, 8.0), s, aB * ra, toi=E(u, 8.0, 8.6))
        G.tag(img, "Thái Bình Dương", 240, 1080, aB * E(u, 3.4, 3.8) * (1 - E(u, T_MUA, T_MUA + .4)), 30)
        G.tag(img, "Đất liền", 820, 1100, aB * E(u, 3.7, 4.1) * (1 - E(u, T_MUA, T_MUA + .4)), 30)
        G.tag(img, "Nước biển ấm lên", 240, 1160, aB * E(u, 6.2, 6.6) * (1 - E(u, T_MUA, T_MUA + .4)), 28, nen_c="8a2a14")
        G.tieu_de(img, "[EL NIÑO]", u, 5.2, 7.25)
    # C · mưa lớn trên đất liền, cốc đầy, dòng lũ chảy
    aC = E(u, T_MUA - .3, T_MUA + .2)
    if aC > 0:
        with vector_layer(img) as d:
            may(d, 760, 560, 1.6, aC, toi=1.)
            may(d, 400, 520, 1.3, aC, toi=1.)
            mua(d, 0, 1080, 560, 1300, u, 140, aC)
            G.coc(d, 820, 820, .05 + .85 * out_cubic(seg(u, 8.8, 11.0)), aC, 160, 230)
            lu = out_cubic(seg(u, 10.4, 12.0))
            if lu > 0:   # dòng lũ nâu đục chảy qua mặt cát
                xs = np.linspace(1080, 1080 - 1100 * lu, 50)
                for k in range(3):
                    G.duong(d, "b98a5a" if k else "8a6238", 26 - 7 * k, xs,
                            1130 + 18 * k + 14 * np.sin(xs * .02 + 3 * u + k), a=.85 * aC)
        G.tag(img, "Năm nay", 820, 640, aC * E(u, 9.0, 9.3), 30)
        G.tieu_de(img, "EL NIÑO: [MƯA LỚN HIẾM THẤY]", u, 7.55, D)
        G.ghi_chu(img, "Sơ đồ minh họa", aC)
    if aB > 0 and aC < 1:
        G.ghi_chu(img, "Sơ đồ minh họa", aB * (1 - aC))
    G.cap(img, u, PD2)


def _hoa(cs, t):
    a, b = (np.array(list(bytes.fromhex(c)), float) for c in cs)
    v = a + (b - a) * min(1., max(0., t))
    return "".join(f"{int(round(x)):02x}" for x in v)

