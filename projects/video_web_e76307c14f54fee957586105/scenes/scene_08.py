from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    pan = ease(u, 9.51, 10.23)
    yy = 1004 - 492 * pan
    close = ease(u, 15.94, 17.46)
    with vector_layer(img) as d:
        d.rect('020A18/14233B/04091B', 0, 0, 1080, 1920)
        d.oval('22486A', 790, 706, 713, 1101, k=3, a=0.47)
        for n in range(71):
            d.oval('D0E3F4', n * 367 % 1091, n * 229 % 1914, 1 + n % 3, a=0.43 + 0.18 * cos(n + u * 0.75))
        if u < 6:
            d.oval('BCD2EC', 516, 926, 535, k=3)
            d.oval('030715', 516, 926, 245)
        if u >= 5.41:
            with d.group(0, yy - 1344 * close):
                d.oval('84BEFF/265B8F/0C2147', 505, 1571 + 2300 * close, 1300, 1140)
                for n in range(32):
                    xx = n * 319 % 1197
                    y = 525 + 2300 * close + n * 181 % 534 + 0.00032 * (xx - 509) * (xx - 509)
                    d.oval('C9EBFA', xx, y, 134, 33, k=3, a=0.7)
                with d.group(227, 0, s=0.79):
                    d.rect('9BA3B3/3E4D64', -92, -54, 83, 118)
                    d.rect('DBC892/A07A39', -107, -42, 31, 89, k=1)
                    for sign in [-1, 1]:
                        with d.group(-56, sign * 112):
                            d.rect('B5CBE2', -57, -45, 114, 91)
                            for m in range(5):
                                for f in range(4):
                                    d.rect('285897/0C1B48', -53 + 22 * m, -41 + 21 * f, 19, 19)
                    d.oval('F7D991/907C40/233551', 7, 0, 39, 169, k=1)
                    d.oval('25364A/050D18', 16, 0, 36, 165, k=1)
                    d.line('AABBC3', 5, (31, 0), (74, 0))
                    d.oval('F6D782', 74, 0, 12)
                with d.group(785, 0, s=0.91):
                    d.rect('E8DDBF/927343/63451D', -15, -88, 143, 176)
                    d.shape('FFE6B2/906D3F', (-15, -88), (20, -120), (148, -120), (128, -88))
                    d.shape('A9935E/463C30', (128, -88), (148, -120), (148, 62), (128, 88))
                    for n in range(7):
                        d.line('FFE79B', 2, (7 + 16 * n, -76), (7 + 16 * n, 73), a=0.45)
                    for sign in [-1, 1]:
                        with d.group(58, sign * 169):
                            d.rect('C5DBF6', -81, -63, 162, 126)
                            for n in range(6):
                                for m in range(4):
                                    d.rect('427CA3/0E2857', -78 + 26 * n, -60 + 30 * m, 23, 28)
                    d.rect('D3DEED/4F5F76/0D1425', -121, -59, 153, 118)
                    d.oval('F4F1DE/6F8296', -121, 0, 37, 60)
                    d.oval('0C1728/315784', -121, 0, 27, 46)
                    d.oval('87BFD9', -129, -9, 9, 19, a=0.67)
                d.shape('020510', (246, -131), (674, -18), (674, 18), (246, 131), a=0.88)
                d.line('FAEA91', 3, (246, -131), (674, -18))
                d.line('FAEA91', 3, (246, 131), (674, 18))
                if 14.59 < u < 16.23:
                    with d.group(643, 283, s=0.73):
                        d.oval('FAFBF7/71879C', 137, 14, 78, 86)
                        d.oval('16273C', 142, 12, 48, 55)
                        d.shape('ECEBD9/9FB7C9/4C6077', (-146, -71), (-136, 158, 125, 158, 146, -71))
                        d.oval('FDFFF5/A6B8C7', 0, -72, 146, 43)
                        d.oval('385A6B/B1C0C9', 0, -72, 132, 34)
                        d.oval('54291F/9B5C29', 0, -62, 123, 23)
            if close > 0:
                with d.group(523 + 1119 * (1 - close), 710):
                    d.oval('F1DB8F/405276/1D304D', 0, 0, 377)
                    d.oval('788EA1/243754', 0, 0, 322)
                    d.oval('0D1023', 0, 0, 238)
                    d.oval('316088/010917/167893', 0, 0, 148)
                    d.oval('B3F2F5', -56, -50, 45, 36, k=3, a=0.72)
                    for n in range(12):
                        a = tau * n / 12
                        d.oval('FAF4DC/5E6175', 282 * cos(a), 282 * sin(a), 16)
                    for side in [-1, 1]:
                        d.line('FFE1A5', 6, (238 * side, -33), (238 * side, 33))
                        d.line('FFE1A5', 3, (238 * side, 0), (150 * side, 0))
        d.oval('071326', 511, 421 + 917 * pan, 862, 367, k=3, a=0.77)
    if u > 17.59:
        blit(img, text('≈ 8 cm', BV_XBOLD, 58, (255, 225, 169)), 523, 896)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_08_739a4278d147.jpg', u, 0.0, 5.9, credit='Nguồn · Brucewaters')
