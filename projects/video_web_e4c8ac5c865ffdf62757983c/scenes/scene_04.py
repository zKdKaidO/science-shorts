from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        tip = 1160 + 349 * ease(u, 0.18, 1.44) - 691 * ease(u, 1.82, 2.91)
        grow = ease(u, 1.94, 2.35) + 0.93 * ease(u, 13.15, 16.96)
        fall = min(1, max(0, (u - 17.38) * 1.72)) ** 2
        pull = ease(u, 8.22, 8.9) * (1 - ease(u, 16.92, 17.39))
        weight = ease(u, 5.69, 6.42) * (1 - ease(u, 17.06, 17.34))
        d.rect('092434/1C5062/0E2A40', 0, 0, 1080, 1920)
        d.oval('6FCDD5', 477, 1023, 776, 766, k=3, a=0.53)
        d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.1)
        water = 1466
        d.oval('499CA6', 540, water, 478, 57)
        d.oval('246476', 540, water, 464, 45)
        with d.group(514, tip):
            d.shape('A34D29/FFE49D/70321C', (68, -1080), (214, -1080), (53, 0), (-57, 0), k=1)
            for j in range(6):
                d.line('733D28', 3, (92 + 18 * j, -1077), (-40 + 15 * j, -8), a=0.42)
            d.oval('8F472A/DA924A', -2, 0, 56, 20)
            d.oval('EABE74', -2, 1, 40, 13)
        if grow > 0.005:
            rad = grow * 89
            cy = tip + rad + 24 + fall * 612 + sin(6 * u) * 5
            w = 50 * (1 - ease(fall, 0, 0.022))
            if w > 1:
                d.shape('8FD6E6/4DA1AC', (514 - w, tip - 4), (514 - w, tip + 47, 514 - rad, cy - 48, 514 - rad * 0.95, cy), (514 + rad * 0.95, cy), (514 + rad, cy - 48, 514 + w, tip + 47, 514 + w, tip - 4))
            with d.group(514, cy, s=rad / 52, sy=rad / 51):
                d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                d.oval('F4FFFE', -7, -36, 5, 4)
                d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
            for side in (-1, 1):
                xx = 514 + side * 58
                d.line('FFDD80', 8, (xx + side * 41, tip + 108), (xx, tip + 6), a=pull)
                d.shape('FFDD80', (xx, tip - 8), (xx - 21 * side, tip + 36), (xx + 31 * side, tip + 23), a=pull)
            yy = cy + rad + 28
            if yy < 1444:
                d.line('ACF2FF', 10, (514, yy), (514, yy + 66), a=weight)
                d.shape('ACF2FF', (514, yy + 95), (491, yy + 57), (537, yy + 57), a=weight)
        d.rect('42AABE/0A3154', 62, water, 956, 607, a=0.78)
        d.line('94E2E7', 6, (62, water), (74, water + 75, 1006, water + 75, 1018, water))
        for i in range(3):
            a = (u * 0.64 + 0.33 * i) % 1
            d.oval('92E8EC', 529, 1465 + 18 * a, 309 * a, 28 * a, a=(1 - a) * 0.22)
