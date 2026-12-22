from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    h = 899 - 65 * ease(u, 5.56, 7.2) - 211 * ease(u, 9.05, 10.3)
    on = ease(u, 0, 1.7)
    water = ease(u, 3.7, 5.14)
    dent = ease(u, 4.93, 7.14) * 132
    with vector_layer(img) as d:
        d.rect('071423/123135/051121', 0, 0, 1080, 1920)
        d.oval('277F6E', 520, h, 752, 641, k=3, a=0.65 * on)
        with d.group(521, h):
            d.shape('254954/112F43', (-455, -128), (-92, 459), (92, 459), (455, -128))
            for sign in [-1, 1]:
                d.line('C3F3F8', 12, (450 * sign, -143), (91 * sign, 459))
                d.line('6796A4', 4, (469 * sign, -132), (100 * sign, 478))
            d.line('D4FBFF', 11, (-94, 459), (94, 459))
            d.oval('BDE1EF', 0, -143, 459, 25, a=0.79)
            d.oval('143848', 0, -144, 444, 18)
            d.shape('2EF58A/0E695C', (-565, 40), (523, -145), (526, 463), (-565, 55), a=0.28 * on)
            d.line('9FFFC5', 4, (-560, 43), (-560 + 1060 * on, 43 - on * 188), a=0.75)
            d.rect('365555/020F1A', -507, 5, 109, 87)
            d.oval('A6FFA8', -401, 47, 12, 42, a=on)
            d.oval('0AFF7E', -394, 49, 121, k=3, a=on)
            if water > 0:
                bottom = -297 + (307 + dent) * water
                d.shape('CCF5FF/68DFF3/ACEEFF', (-36, -280), (36, -280), (17, bottom), (-17, bottom), k=1, a=water)
                d.oval('91E6FF', 0, bottom, 18, 14, a=water)
                for n in range(5):
                    y = -274 + ((n * 0.2 + u * 0.87) % 1) ** 1.7 * (bottom + 272)
                    d.line('F3FFFC', 4, (-9, y), (-8, y + 23), a=0.84 * water)
                d.oval('D7B892/72583B', 0, -285, 69, 18, a=water)
            for row in range(10):
                for m in range(16):
                    if m < 6 + row:
                        z = 42 * (m - 2.5 - 0.5 * row)
                        fall = max(0, 1 - abs(z) / 223)
                        move = ease(u, 8.7, 10.5)
                        s = 1 if z > 0 else -1
                        drift = sin(3 * u + abs(z) * 0.018 + row * 0.5) * 5 * move
                        x = z + drift
                        y = 405 - 42 * row + dent * fall * row * 0.111 + 5 * cos(z + row * 2)
                        d.oval('85D4DF/366C7D/193949', x, y, 20)
                        d.oval('81FF99/24A370/155358', x, y, 19, a=0.86 * on)
                        d.oval('E5FFF1', x - 6, y - 8, 5, 4, a=0.79)
            for sign in [-1, 1]:
                for n in range(6):
                    s = ease((u - 8.81 - abs(n - 3) * 0.19 - sign * 0.17) % 4, 0.1, 1.96) * ease(u, 8.8, 9)
                    x = sign * (285 - 225 * s + 24 * (n - 3))
                    y = -14 + max(0, 1 - abs(x) / 223) * dent + 91 * s ** 5 - 33 * (n % 2)
                    d.oval('FFEFB1/FFAE50/975738', x, y, 19, a=1 - s ** 5)
                    d.oval('FFFDD2', x - 4 + 8 * cos(s * 9), y + 8 * sin(s * 9), 5, a=1 - s ** 5)
            d.oval('B6FCFF', 0, dent + 8, 78, 30, a=0.21 * water, k=3)
