from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        z = ease(u, 7.78, 10.38)
        k = ease(u, 12.280000000000001, 12.98)
        g = ease(u, 13.64, 14.14)
        d.rect('d9e8ee/9fbccb/6b8ea1', 0, 0, 1080, 1920)
        with d.group(540, 522 + 90 * z, r=0, s=1 + 0.75 * z, sy=1 + 0.75 * z, anchor=(540, 522 - 20)):
            S = [(x, 522 - 34 + 64 * (cos((x - 375) / 92 * pi / 2) if abs(x - 375) < 92 else 0) + 58 * (cos((x - 700) / 84 * pi / 2) if abs(x - 700) < 84 else 0)) for x in [i * 12 for i in range(91)]]
            d.shape('f3bd97/c9806a/7a3f45', *S, (1080, 1920), (0, 1920))
            d.line('ffe1c4', 9, *S, a=0.95)
            d.line('d98f6d', 5, *[(x, y + 26) for (x, y) in S], a=0.55)
            d.shape('d58d5f/b96f55', *[(x, y + 34) for (x, y) in S], (1080, 800), (0, 800), a=0.0)
            for i in range(40):
                d.oval('ffd9a6', i * 131.7 % 1080, 690 + i * 61.3 % 190, 26 + i % 4 * 7, 18 + i % 3 * 5, a=0.2)
                d.oval('fff0cf', i * 131.7 % 1080 - 6, 685 + i * 61.3 % 190, 13, 8, a=0.14)
            for i in range(7):
                d.line('8e4048', 10, *[(j * 60, 905 + i * 150 + 9 * sin(j * 0.8 + i)) for j in range(19)], a=0.18)
            pp = 5 * 1 * max(0, sin(u * 7.2)) ** 3
            d.line('5e1c26', 118 + 2 * pp, *[(j * 60, 1010 + 10 * sin(j * 0.35)) for j in range(19)])
            d.line('e0574f', 102 + 2 * pp, *[(j * 60, 1010 + 10 * sin(j * 0.35)) for j in range(19)])
            d.line('a3222e', 80 + 2 * pp, *[(j * 60, 1010 + 10 * sin(j * 0.35)) for j in range(19)])
            d.line('c93a40', 40, *[(j * 60, 1010 - 8 + 10 * sin(j * 0.35)) for j in range(19)], a=0.7)
            for i in range(22):
                x = (i * 97.3 + u * (150 + i % 4 * 26) + 30 * sin(u * 7.2)) % 1160 - 40
                y = 1010 + 10 * sin(x / 60 * 0.35) + i * 37 % 62 - 31
                d.oval('ff9a8c', x, y, 13, 8, a=0.75)
                d.oval('8c1822', x + 1, y + 1, 6, 3.4, a=0.6)
            d.rect('5b3a38', 294, 470, 492, 18, a=0.45)
            P = [(375 + 90 * cos(i * tau / 40) + 0 * -1, 483 + (68 if sin(i * tau / 40) > 0 else 9) * sin(i * tau / 40)) for i in range(41)]
            d.shape('f4fcff/9cc6d8', *P, a=0.85 * (0.35 + 0.65 * k))
            d.line('27404c', 12, *P, a=0.5 * (0.35 + 0.65 * k))
            d.line('ffffff', 7, *P, a=0.35 + 0.65 * k)
            d.oval('ffffff', 341 + 0 * -1, 494, 17, 7, a=0.9 * (0.35 + 0.65 * k))
            P = [(700 + 82 * cos(i * tau / 40) + 0 * 1, 483 + (62 if sin(i * tau / 40) > 0 else 9) * sin(i * tau / 40)) for i in range(41)]
            d.shape('f4fcff/9cc6d8', *P, a=0.85 * (0.35 + 0.65 * k))
            d.line('27404c', 12, *P, a=0.5 * (0.35 + 0.65 * k))
            d.line('ffffff', 7, *P, a=0.35 + 0.65 * k)
            d.oval('ffffff', 666 + 0 * 1, 494, 17, 7, a=0.9 * (0.35 + 0.65 * k))
            with d.group(540, 470, r=0, s=1):
                d.oval('000000', 0, -120, 330, 230, a=0.3 * 1, k=3)
                d.line('1a2229', 46, (0, -420), (10, -560, -60, -700), a=1)
                d.line('3d4a54', 30, (-4, -420), (6, -560, -64, -700), a=1)
                d.shape('3b444b', (-96, -430), (96, -430), (128, -330, 122, -240), (170, -190, 236, -150, 246, -70), (246, 0), (-246, 0), (-246, -70), (-236, -150, -170, -190, -122, -240), (-128, -330, -96, -430), a=1)
                d.shape('b9b4a6/f8f5ec/a9a395', (-88, -423), (88, -423), (119, -330, 113, -236), (160, -184, 227, -146, 237, -68), (237, -34), (-237, -34), (-237, -68), (-227, -146, -160, -184, -113, -236), (-119, -330, -88, -423), a=1, k=1)
                d.shape('ffffff', (-60, -410), (-40, -410), (-74, -330, -66, -236), (-100, -180, -180, -150, -196, -70), (-214, -70), (-200, -150, -120, -190, -92, -236), (-98, -330, -60, -410), a=0.55 * 1)
                d.shape('55626b/2c363e', (-243, -38), (243, -38), (243, -2), (-243, -2), a=1)
                d.shape('7fb7cf/3e7b97', (-218, -14), (218, -14), (218, 0), (-218, 0), a=1)
                for i in range(24):
                    d.rect('0f2732', -214 + i * 18, -13, 3, 12, a=0.6 * 1)
                for i in range(5):
                    d.line('8b8577', 5, (-64, -392 + i * 22), (64, -392 + i * 22), a=0.5 * 1)
                d.oval('4fd0ff', 0, -196, 9, a=1)
                d.oval('4fd0ff', 0, -196, 26, a=0.5 * 1, k=3)
            for i in range(26):
                s = 1 if i // 2 * 2 < i else -1
                x0 = 375 if s < 0 else 700
                d.oval('ffffff', x0 + (i * 29 % 120 - 60) * 0.8 + 5 * sin(u * 3 + i), 488 + i * 17 % 36 + 4 * cos(u * 2.6 + i * 2), 4, a=0.9 * k)
            w = 1 + 0.08 * sin(u * 6) * g
            d.line('ffd84a', 7, *[(375 + 116 * w * cos(i * tau / 40), 508 + 70 * w * sin(i * tau / 40)) for i in range(41)], a=g)
            d.line('ffd84a', 7, *[(700 + 108 * w * cos(i * tau / 40), 506 + 66 * w * sin(i * tau / 40)) for i in range(41)], a=g)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_02', u, 0.0, 7.98, credit='Nguồn · Shixart1985 / CC BY 2.0', fade=0.)
