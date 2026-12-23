from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('091524/122f44/081725', 0, 0, 1080, 1920)
        d.oval('186077', 540, 920, 830, 827, k=3, a=0.73)
        for b in range(6):
            d.line('a1e9ed', 2, (0, 750 + 180 * b), (1080, 620 + 180 * b), a=0.055)
        d.shape('b5ffff', (0, 70), (0, 550), (910, 0), (285, 0), a=0.026)
        d.shape('b5ffff', (810, 1920), (1080, 1920), (1080, 1350), a=0.038)
        go = 0.19 * ease(t, 0.03, 0.16) + 0.41 * ease(t, 0.16, 0.39) + 0.4 * ease(t, 0.61, 0.935)
        high = 0
        charge = ease(t, 0.151, 0.431)
        values = [0.515 + 0.33 * charge + 0.07 * ease(t, 0.631, 0.95), 0.519 + 0.059 * charge]
        for b in range(2):
            y = 928 + 456 * b
            x = 216 + 410 * go
            with d.group(0, y):
                d.rect('2c708b/0c243a', 56, 0, 894, 53)
                d.shape('75b7ca/3185a2', (56, 0), (102, -25), (998, -25), (950, 0))
                d.shape('103f56', (950, 0), (998, -25), (998, 24), (950, 53))
                d.line('c8fbff', 5, (56, 0), (951, 0))
                for j in range(3):
                    d.shape('bffaff', (169 + j * 236, 4), (227 + j * 236, 4), (194 + j * 236, 50), (136 + j * 236, 50), a=0.18)
            with d.group(x, y - 101 - high, s=0.66):
                c = 'ffaf61' if b else '70f2fa'
                d.oval('041529', 0, 149, 198, 27, k=3, a=0.95)
                d.oval('ffbc7b' if b else 'adffff', 0, 0, 152)
                d.oval('bd5724/cb6926/652033' if b else '1e536e/12658a/061e47', 0, 0, 147, k=2)
                d.oval('ff942c' if b else '0dd5e8', 12, 71, 135, 76, k=3, a=0.88)
                d.shape('ffdfa5/da8f56/993e26' if b else '9ff3ff/268fb3/2e6a95', (-137, -20), (-114, -185, 84, -168, 138, -24), (58, -85, -80, 66, -137, -20), a=0.77)
                d.line('ffd395' if b else '8bfffa', 7, (-119, 67), (-56, 162, 32, 137, 91, 104), a=0.84)
                if b:
                    for j in range(27):
                        a = j * 2.4
                        rad = 132 * sqrt((j + 1) / 28)
                        d.oval('fff2cd', rad * cos(a), rad * sin(a), 3 + j % 3, a=0.55)
                else:
                    d.oval('b3ffff', 77, 49, 38, 22, k=3)
                d.oval('ffffff', -67, -79, 32, 16, a=0.83 if b == 0 else 0.47)
                d.oval('ffffff', -38, -103, 10, 8, a=0.9)
                for j in range(2):
                    if j <= b:
                        at = 22 * j - 11 * b
                        d.line('ffffff', 9, (at, -64), (at, 45))
                        d.oval('ffffff', at, 57, 6)
                d.oval(c, 21, 156, 86, 9, k=3, a=0.88)
                d.rect('365676/ebffff/2c5a73', -27, -263, 54, 128, k=1)
                d.rect('0e293e', -109, -204, 218, 48)
                d.rect('7492a2/d2eeed/365474', -105, -200, 210, 40)
                d.shape('accdd9/4e7182/2e475f', (-111, -181), (-148, -89), (-124, -57), (-69, -153), (69, -153), (125, -57), (148, -89), (111, -181))
                for a in (-1, 1):
                    d.oval('2d485e', a * 89, -172, 12)
                    d.line('c0d6dd', 4, (a * 89 - 6, -172), (a * 89 + 6, -172))
                d.line('d2e5ef', 20, (12, -228), (207, -228))
                d.line('f5ae67' if b else '77fcff', 10, (205, -228), (247, -228))
                d.shape('f5ae67' if b else '77fcff', (242, -249), (277, -228), (242, -207))
            value = values[b]
            with d.group(0, y + 86):
                d.rect('071627', 164, 0, 722, 38)
                d.rect('264555', 168, 4, 713, 30)
                d.rect('ff9956/ffe493' if b else '2daecb/81fff7', 168, 4, 702 * value, 30, k=1)
                for j in range(11):
                    d.rect('ceeaf3', 168 + j * 70, 39, 3, 13 if j % 5 else 22, a=0.65)
                d.line('fffceb', 5, (168 + 702 * value, -5), (168 + 702 * value, 40))
        for b in range(2):
            for j in range(11):
                x = 196 + j * 45
                y = 928 + b * 456
                if x < 202 + 410 * go and (b == 0 or j % 3 == 1):
                    d.oval('ffe093', x, y + 1, 10, a=charge)
                    d.oval('fff5c4', x, y - 5, 4, a=charge)
            d.oval('ffdf66', 216 + 410 * go, y, 98, 26, k=3, a=charge * (1 - 0.69 * b))
