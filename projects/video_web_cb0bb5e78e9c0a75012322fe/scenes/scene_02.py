from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('06121c/253744/080f17', 0, 0, 1080, 1920)
        z = 14.9
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(25):
            x = i * 43
            d.line('53767e', 2, (x, 1237), (x, 915), (x + 132, 762), (x + 132, 574), a=0.31)
            d.oval('8da09e', x, 1237, 7, a=0.42)
        jump = ease(t, 0.01, 0.17)
        for j in range(2):
            sec = 1
            minute = 0
            hours = 7
            with d.group(289 + 502 * j, 910):
                d.oval('040812', 0, 16, 232)
                d.oval('f2f1dd/6c8191/ede5d5', 0, 0, 225, k=1)
                d.oval('0b1425/27424e', 0, 0, 201)
                for i in range(60):
                    a = i * tau / 60
                    r = 159 if i % 5 == 0 else 174
                    d.line('efdaaf', 6 if i % 5 == 0 else 3, (r * sin(a), -r * cos(a)), (187 * sin(a), -187 * cos(a)))
                for (a, r, w, c) in [(hours * tau / 12, 105, 15, 'f7e3a6'), (minute * tau / 60, 143, 10, 'ffedd9'), (sec * tau / 60, 174, 6, 'ff6c4c')]:
                    d.line(c, w, (0, 0), (r * sin(a), -r * cos(a)))
                d.oval('fbe59b', 0, 0, 16)
        d.oval('ff7941', 794, 1180, 64, k=3, a=ease(t, 0.14, 0.25))
        d.oval('ffb777', 794, 1180, 15, a=ease(t, 0.14, 0.25))
        if e > 0.01:
            with d.group(764, 915, s=0.78 * e):
                d.oval('25453e', 0, 0, 247)
                d.rect('0f1f30', 68, -140, 117, 279)
                for j in range(7):
                    for h in [-1, 1]:
                        d.rect('fbd381', 118 + 66 * h, -106 + j * 34, 17, 13)
                with d.group(-86, -9, s=0.69):
                    d.line('8ba3ae', 34, (0, 137), (0, 254))
                    for h in [-1, 1]:
                        x = h * (78 + 14 * sin(22 * u))
                        d.line('d5e4ed', 36, (0, 145), (72 * h, 138, 75 * h, 66), (x, -175))
                        d.line('fcbd6a', 8, (0, 145), (72 * h, 138, 75 * h, 66), (x, -175))
    blit(img, text('Chuẩn', BV_XBOLD, 43, (255, 244, 221)), 288, 624, 1)
    blit(img, text('Dư nhịp', BV_XBOLD, 43, (255, 197, 130)), 789, 624, 1)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
