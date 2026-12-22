from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    cover = ease(u, D * 0.5, D * 0.624)
    pan = ease(u, D * 0.46, D * 0.603)
    t = u / D
    with vector_layer(img) as d:
        d.rect('0D344D/467D8B/FFCF95', 0, 0, 1080, 1920)
        d.oval('FEC276', 877 - 757 * pan, 693 - 398 * pan, 486, 460, k=3, a=0.77)
        d.oval('FFF0C9', 877 - 757 * pan, 693 - 398 * pan, 116)
        for n in range(7):
            d.shape('F5B744', (858 - 757 * pan, 690 - 398 * pan), (872 - 757 * pan, 704 - 398 * pan), (n * 214 - 520, 1920), (n * 247 - 650, 1920), a=0.12)
        d.shape('977D70/423842', (0, 1354), (154, 1251), (489, 1279), (757, 1132), (1080, 1389), (1080, 1920), (0, 1920))
        d.rect('31313E/141E29', 0, 1450, 1080, 470)
        with d.group(529, 963 - 414 * pan, s=1 - 0.105 * pan):
            if cover > 0:
                d.rect('A1D5EA/51919F', -403, -411, 775 * cover, 810, a=0.22 * cover)
            d.line('253B49', 7, (-881 + 481 * cover, -262), (-210, -227), (801 - 431 * cover, -263))
            with d.group(-106, -231, r=0.037 * sin(u * 3) * (1 - cover)):
                d.rect('163C52/103557', -164, -8, 320, 493)
                for n in range(23):
                    x = -186 + 16 * n
                    z = 14 * sin(u * 3 + 2.8 * n) * (1 - cover)
                    d.shape('478CBD/2C699F/0E4564', (x, 0), (x + 17, 0), (x + 21 + z, 477 + 7 * sin(n * 0.68)), (x + z - 2, 477 + 7 * sin(n * 0.7)), k=1)
                    d.line('98CFDC', 3, (x, 465), (x + z, 492 + n % 3 * 6), a=0.69)
                h = 398 - 216 * ease(t, 0.09, 0.29) + 132 * ease(t, 0.4, 0.58) - 204 * ease(t, 0.62, 0.87)
                d.rect('033048', -182, 476 - h, 366, h, a=0.49)
                for n in range(22):
                    d.line('9DD5E7', 1, (-179, 11 + n * 20), (174, 11 + n * 20), a=0.19)
                for x in [-158, 121]:
                    d.rect('AE6944/FAD998/7D4A32', x, -66, 23, 118, k=1)
                    d.oval('594636', x + 11, -11, 7)
            if cover > 0:
                with d.group(0, 915 * (1 - cover)):
                    d.line('DEF9FC', 12, (-402, 379), (-402, -406), (373, -406), (373, 369), (297, 434), (-401, 406), (-402, 379), a=cover)
                    d.line('9CE6ED', 5, (-372, -381), (346, -381), (346, 345), a=0.89 * cover)
                    d.shape('DBF7FF', (-356, -391), (-262, -391), (-352, 316), (-394, 325), a=0.09 * cover)
            for j in range(29):
                v = (j * 0.371 + u * 0.33) % 1
                a = ease(t, 0.083, 0.123) * (1 - ease(t, 0.27, 0.32)) + ease(t, 0.62, 0.66) * (1 - ease(t, 0.81, 0.89))
                x = 77 + 262 * v + 8 * cos(v * 10 + j)
                y = -95 + 262 * sin(j * 4.1) - v * 207 * (1 - cover) - 26 * sin(v * 7 + j)
                d.oval('A9EFF9', x, y, 15, 15, a=a * (1 - v) * 0.21, k=3)
                d.oval('EDFDFF', x, y, 3 + j % 4, a=a * 0.79)
            for j in range(7):
                a = ease(t, 0.679 + j * 0.016, 0.747 + j * 0.014)
                y = -292 + j * 82
                d.oval('74DEF1/2789A6', 344, y, 12 * a + 1, 17 * a + 1, a=a)
                d.oval('D9F9FF', 341, y - 5, 5, a=a)
            f = ease(t, 0.815, 0.941)
            d.line('73DCEF', 9, (339, 228), (339, 228 + 128 * f), (339 - 40 * f, 228 + 194 * f), a=f)
            with d.group(305 + 540 * (1 - ease(t, 0.827, 0.938)), 619, s=0.75):
                d.oval('21445B', 0, 7, 129, 18, a=0.52, k=3)
                d.shape('B8EAF3/4C96AD', (-102, -182), (-78, 0), (78, 0), (102, -182), a=0.55)
                d.line('CAEFFA', 7, (-102, -182), (-78, 0), (78, 0), (102, -182))
                d.oval('A8D5E8', 0, -182, 102, 14)
                d.oval('376673', 0, -182, 93, 10)
                d.line('FCFFFF', 9, (-82, -160), (-65, -21))
            b = ease(t, 0.944, 0.989)
            d.oval('96F3FE', 297, 423 + 159 * b * b, 10, 16, a=ease(t, 0.92, 0.945))
        d.oval('0C243F', 506, 1343, 627, 211, a=0.58 * pan, k=3)
