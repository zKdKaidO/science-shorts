from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    pan = ease(u, 9.7, 10.63)
    zoom = 1 + 1.72 * ease(u, 10.69, 14.17)
    yy = 992 - 269 * pan
    stop = ease(u, 3.15, 3.72)
    fade = 1 - ease(u, 4.6, 5.3)
    clamp = ease(u, 13.7, 16.38)
    with vector_layer(img) as d:
        with d.group(519, yy, s=zoom):
            d.rect('242734/434551/212434', -938, -1190, 1876, 2380)
            d.oval('A5A4A1', -338, -404, 753, k=3, a=0.62)
            d.rect('A5A0A3', -938, -1190, 1876, 2380, k=4, a=0.52)
            for n in range(78):
                x = (n * 391 + 43) % 1362 - 681
                y = (n * 277 + 139) % 1784 - 892
                r = 7 + 23 * (0.5 + 0.5 * sin(5 * n)) ** 4
                if x * x + y * y > 12400:
                    d.oval('9A9EAA/343542', x, y, r * 1.26, r * 1.19, a=0.76)
                    d.oval('1B1E2A/8E8F93', x - 1, y + 2, r, r * 0.92, a=0.97)
            d.oval('E6DCCD', 0, 0, 404, 383, k=3, a=0.84)
            for n in range(82):
                a = n * 2.4
                co = cos(a)
                si = sin(a)
                h = 142 + 290 * (0.53 + 0.47 * sin(23 * n)) ** 1.88
                w = 7 + 12 * (0.5 + 0.5 * cos(7 * n))
                d.shape('F3EBDD', (co * 78 + si * w, si * 78 - co * w), (co * h + 12 * cos(h), si * h - 12 * sin(h)), (co * 78 - si * w, si * 78 + co * w), a=0.12 + 0.16 * (0.5 + 0.5 * sin(n * 487)))
            d.oval('FFF5D8', 0, 0, 200, k=3)
            d.oval('EBE7DA/7D8088/424055', 0, 0, 103, 100, k=1)
            d.oval('282938/75757A/EBE3D4', 0, 0, 90, 88, k=1)
            d.oval('131823/353747', -14, 1, 73, 81)
            d.oval('1B1C28', -5, 0, 61, 59, k=3)
            for n in range(48):
                a = tau * n / 48
                h = 95 + 5 * sin(n * 14)
                d.oval('F5EADB/7D787D', cos(a) * h, sin(a) * h, 4 + 3 * cos(n * 7), a=0.76)
        if fade > 0:
            for side in [-1, 1]:
                x = 519 + side * 374
                for (color, op) in [('FFDB7A', 1 - stop), ('FF795E', stop)]:
                    d.line(color, 8, (x, yy - 82), (x, yy + 83), a=op * fade)
                    d.oval(color, x, yy, 12, a=op * fade)
                    d.line(color, 4, (x, yy), (519 + side * 104, yy), a=op * fade)
            for side in [-1, 1]:
                d.line('FF795E', 13, (480, yy + 39 * side), (558, yy - 39 * side), a=stop * fade)
        for n in range(41):
            angle = 2.4 * n
            t = (0.59 * u + 0.21 * n) % 1
            rad = zoom * (104 + t * (177 + 97 * sin(2 * n)))
            op = ease(u, 5, 5.8) * (1 - ease(u, 9.35, 10.27)) * sin(pi * t)
            if op > 0:
                x = 519 + rad * cos(angle)
                y = yy + rad * sin(angle)
                d.line('FFE6A5', 4, (x - 24 * cos(angle), y - 24 * sin(angle)), (x, y), a=0.72 * op)
                d.oval('FFFCDB', x, y, 6, a=op)
        if u > 13:
            for side in [-1, 1]:
                x = 519 + side * (386 + (101 * zoom - 386) * clamp)
                d.line('101B33', 17, (x, yy - 85), (x, yy + 85), a=ease(u, 13, 13.7))
                d.line('101B33', 9, (x, yy), (x - side * 101 * zoom * clamp, yy))
                d.line('FFDA72', 8, (x, yy - 85), (x, yy + 85), a=ease(u, 13, 13.7))
                d.line('FFDA72', 4, (x, yy), (x - side * 101 * zoom * clamp, yy))
                d.oval('FFE8AC', x, yy, 10, a=clamp)
        d.oval('081424', 510, 440 + 907 * pan, 858, 420, k=3, a=0.92)
        if u > 17.24:
            d.rect('0D1E31', 362, 1036, 314, 95, a=0.94)
    if u > 17.24:
        blit(img, text('≈ 222 m', BV_XBOLD, 53, (255, 225, 147)), 519, 1082)
