"""So các cách nén sáng (tonemap) trên màu thật của project: lệch so với đường cũ và lệch sắc độ."""
import colorsys
import numpy as np


def lin(c): c = np.asarray(c, float); a = np.abs(c); return np.sign(c) * np.where(a <= 0.04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def srgb(c): c = np.asarray(c, float); a = np.abs(c); return np.sign(c) * np.where(a <= 0.0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055)
def goi(c, bloom=True):            # đường cũ: nén mềm từng kênh trên giá trị hiển thị (+ bloom tự thân vùng phẳng)
    c = np.asarray(c, float); c = c + (0.2 * np.maximum(c - 0.72, 0) if bloom else 0)
    c = np.minimum(c, .78) + .22 * (1 - np.exp(-np.maximum(c - .78, 0) / .22))
    return np.maximum(c, 0) ** (1 / 1.04)
def aces(c):
    x = lin(c); return srgb(np.clip(x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14), 0, 1))
M = np.array([[0.842479062253094, 0.0423282422610123, 0.0423756549057051], [0.0784335999999992, 0.878468636469772, 0.0784336],
              [0.0792237451477643, 0.0791661274605434, 0.879142973793104]]).T
Mi = np.array([[1.19687900512017, -0.0528968517574562, -0.0529716355144438], [-0.0980208811401368, 1.15190312990417, -0.0980434501171241],
               [-0.0990297440797205, -0.0989611768448433, 1.15107367264116]]).T
def agx(c):
    v = M @ lin(c); lo, hi = -12.47393, 4.026069
    v = (np.clip(np.log2(np.maximum(v, 1e-10)), lo, hi) - lo) / (hi - lo)
    v = 15.5 * v**6 - 40.14 * v**5 + 31.96 * v**4 - 6.868 * v**3 + .4298 * v**2 + .1191 * v + .00232
    return srgb(np.clip(Mi @ v, 0, None) ** 2.2)
def dinh(c):                        # chọn: đỉnh <= 1 giữ đúng đường cũ; vượt 1 thì chia theo đỉnh (giữ sắc độ),
    c = np.asarray(c, float); p = c.max()        # nâng sáng theo đường cũ của màu xám cùng đỉnh, hoà về trắng tối đa 25 %
    if p <= 1: return goi(c)
    b = goi(c / p) * (goi([p] * 3)[0] / goi([1.0] * 3)[0])
    w = .25 * (1 - np.exp(-1.6 * (p - 1)))
    return b + (goi([p] * 3)[0] - b) * w
MAU = {"INK": (242, 244, 248), "MUTED": (158, 167, 190), "ACCENT": (255, 190, 105), "COOL": (128, 200, 255), "GOOD": (130, 222, 168),
       "WARN": (255, 128, 112), "ribbon_do": (190, 30, 45), "chip_trang": (250, 250, 250)}
MAU = {k: tuple(x / 255 for x in v) for k, v in MAU.items()}
MAU.update({"C_PROTON": (.93, .5, .3), "C_NEUTRON": (.36, .62, .88), "C_LINE": (.55, .62, .8), "trang_1.0": (1, 1, 1)})
SANG = {"C_E": (1.25, .32, .30), "C_ENERGY": (1.25, .85, .40), "do_2.0": (2.0, .32, .30), "lam_1.6": (.3, .5, 1.6), "trang_1.5": (1.5, 1.5, 1.5)}
hue = lambda c: round(colorsys.rgb_to_hsv(*np.clip(c, 0, 1))[0] * 360, 1)
for ten, f in (("ACES fitted", aces), ("AgX", agx), ("đỉnh (chọn)", dinh)):
    lech = max(np.abs(np.round(f(c) * 255) - np.round(goi(c) * 255)).max() for c in MAU.values())
    print("%-12s màu đặc (đỉnh <= 1) lệch tối đa %3d/255" % (ten, lech))
    for k, c in SANG.items():
        o = np.round(f(c) * 255).astype(int)
        print("   %-9s -> %-15s sắc độ %5.1f° (vào %5.1f°, đường cũ %5.1f° %s)" % (k, tuple(o), hue(o / 255), hue(np.array(c) / max(c)), hue(goi(c)), tuple(np.round(goi(c) * 255).astype(int))))
