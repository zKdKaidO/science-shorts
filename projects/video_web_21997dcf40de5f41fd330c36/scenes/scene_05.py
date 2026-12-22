from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    fx = ease(u, 3.75, 5.2)
    end = ease(u, 12.0, 15.8)
    x = 793 - 81 * ease(u, 5, 11.1) - 174 * ease(u, 11.7, 14.15)
    y = 700 - 337 * end
    h = 1124 - 198 * end
    a = 544 + 34 * sin(u * 0.21)
    gap = 124
    with vector_layer(img) as d:
        d.rect('081827/101F33/081422', 0, 0, 1080, 1920)
        d.oval('177391', 645, 770, 780, 940, a=0.23, k=3)
        for j in range(17):
            d.line('5893BA', 1, (0, 80 + j * 110), (1080, 80 + j * 110), a=0.09)
            d.line('5893BA', 1, (j * 110 - 10, 0), (j * 110 - 10, 1920), a=0.08)
        for n in range(48):
            d.oval('B8DDE9', n * 137.3 % 1080, n * 237.31 % 1150, 1 + n % 3, a=0.32 + 0.25 * sin(u + n))
        d.oval('28789E', 460, h + 197, 990, 540, a=0.65, k=3)
        d.rect('1582A1/124660/092338', 0, h, 1080, 1900 - h, k=0)
        for side in [-1, 1]:
            z = a + gap * side
            with d.group(z, h, s=1):
                edge = side * 638
                d.shape('459FB3/195773/163C56', (0, -60), (edge, -60), (edge, 279), (462 * side, 244), (374 * side, 302), (192 * side, 310), (75 * side, 249), (31 * side, 134), (52 * side, 98), (23 * side, 61))
                d.shape('D1F2FF/94C6E2', (0, -58), (34 * side, -111), (edge, -129), (edge, -55))
                d.line('F6FBFF', 8, (0, -58), (edge, -58))
                for n in range(16):
                    v = n * 137.3 % 548 + 44
                    d.line('C1F3FA', 4, ((v - 25) * side, -72 - n % 4 * 7), (v * side, -74 - n % 4 * 7), a=0.58)
                    d.line('A8E2FC', 3, (v * side, -43), (v * side + 7, 15 + n * 7), a=0.2)
                d.line('609AB9', 3, (148 * side, -122), (178 * side, -89), (161 * side, -83), (215 * side, -58))
        for n in range(5):
            d.line('70E7E9', 3, (a - 107, h + 15 + n * 14), (a - 81 + n * 24, h + 15 + n * 14), a=0.28)
        d.line('81E9FF', 4, (a - gap - 4, h), (a + gap + 4, h))
        if u > 5.55:
            for n in range(9):
                age = u - (5.58 + n * 1.12)
                if 0 <= age < 1.12:
                    xx = x
                    ey = h - (58 if xx > a + gap or xx < a - gap else 0)
                    v = age / 1.12
                    yy = y + 81 + (ey - y - 81) * (1 - abs(2 * v - 1))
                    d.line('40FF8C', 7, (xx, y + 81), (xx, ey), a=0.31)
                    d.line('ABFF75', 6, (xx, yy), (xx, min(ey, yy + 32)))
                    d.oval('77FF63', xx, yy, 41, 42, k=3, a=0.58)
                    d.oval('F2FFB0', xx, yy, 7)
                    if v > 0.5:
                        d.oval('ADFF77', xx, ey, 55 * (v - 0.5) + 8, 8, a=1.6 * (1 - v))
        with d.group(x, y, s=0.83 + 0.06 * sin(u * 0.7)):
            d.rect('7AABBB', -271, -6, 542, 13)
            for side in [-1, 1]:
                with d.group(side * 163, 0):
                    d.rect('8CA8C8', -89, -46, 178, 92)
                    d.rect('163776/1C528C/112B5A', -85, -42, 170, 84, k=1)
                    for n in range(9):
                        d.line('83BBDF', 2, (-85 + n * 21.25, -42), (-85 + n * 21.25, 42), a=0.78)
                    for n in [-22, 0, 22]:
                        d.line('70B0DC', 2, (-85, n), (85, n), a=0.76)
            d.shape('D1E1EA/7795AA', (-59, -55), (58, -55), (70, 24), (38, 51), (-53, 51))
            d.rect('BC7A29/FFD06A/946528', -47, -42, 94, 78, k=1)
            for n in range(5):
                d.line('FFE8A3', 2, (-45, -41 + n * 16), (45, -37 + n * 16))
            d.rect('A5B7C7/FFFFFF/7897A8', -24, 45, 48, 34, k=1)
            d.oval('203E4A', 0, 79, 22, 8)
            d.oval('82FC84', 0, 80, 9, 4)
        if u > 15:
            b = ease(u, 15, 17.5)
            d.line('58E4FF', 4, (a - b * 417, h), (a + b * 417, h), a=b)
            for n in range(24):
                xx = 130 + 34 * n
                yy = h - (58 if xx > a + gap or xx < a - gap else 0)
                d.oval('CCFF8C', xx, yy, 6, a=ease(u, 15 + n * 0.11, 15.18 + n * 0.11))
            d.line('C6F6FF', 3, (a + 56, h + 8), (a + 56, h + 75), (a + 125, h + 110), a=b)
    if 4.45 < u < 11.5:
        blit(img, text('ICESat-2', BV_XBOLD, 42, (224, 245, 255)), 244, 684)
    if u > 16.1:
        blit(img, text('Mực nước', BV_XBOLD, 43, (185, 243, 255)), a + 172, h + 150)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_05', u, 0.0, 3.8333333333333335, credit='Nguồn · NASA / Jim Yungel', fade=0.)
