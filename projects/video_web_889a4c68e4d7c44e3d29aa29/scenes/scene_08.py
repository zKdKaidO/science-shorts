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
    with vector_layer(img) as d:
        d.rect('061929/0A3845/10273C', 0, 0, 1080, 1920)
        d.oval('41737E', 288, 911, 763, 1088, k=3, a=0.59)
        d.rect('6C9A9F', 0, 0, 1080, 1920, k=4, a=0.16)
        for n in range(46):
            xx = (319 * n + 18 * u) % 1217 - 63
            yy = n * 151 % 1922
            d.line('87BBBD', 2, (xx, yy), (xx + 41, yy + 8, xx + 54, yy - 11, xx + 81, yy), a=0.13)
        with d.group(527, 1044, r=0.45, s=0.94):
            for n in range(6):
                side = 1 if n % 2 == 0 else -1
                cx = side * 123
                cy = 246 - 123 * n
                phase = side * (0.48 * u + 0.17 * n)
                t = 1
                d.oval('9ECBD6', cx, cy, 147, 144, k=3, a=0.4 * t)
                for row in range(4):
                    with d.group(cx, cy, s=0.93 + row * 0.061, r=phase):
                        d.line('DCECEB', 14 - row * 2, *[((11 + 1.96 * i) * cos(i * 0.239), (11 + 1.96 * i) * sin(i * 0.239) * side) for i in range(56)], a=(0.31 + 0.09 * row) * t)
                d.oval('F8E49D' if side < 0 else '8BEEFD', cx, cy, 14, a=t)
            for side in [-1, 1]:
                col = 'FFF19D' if side < 0 else '80F5FF'
                x = side * 123
                y = 246 if side > 0 else 123
                start = 1.97 if side < 0 else 2.73
                d.line(col, 5, (x, y - 492), (x, y - 492 + 492 * ease(u, start, start + 1.17)))
                t = ease(u, 3.76, 7.35)
                cx = x * (1 - t)
                cy = y - 492 + t * (834 - y)
                if t > 0:
                    d.line(col, 5, (x, y), (x * (1 - t), y + t * (342 - y)))
                    d.oval(col, cx, cy, 18)
                    d.oval(col, cx, cy, 59, k=3)
            d.oval('FAF8D9', 0, 332, 116, k=3, a=ease(u, 8.12, 9.06))
            with d.group(0, -(1 - ease(u, 0, 1.3)) * 1230 - 1370 * ease(u, 10.98, 12.18)):
                d.rect('D4B67A/FFE8AA/E5CB89', -156, 281, 312, 176)
                d.shape('AE8148', (107, 457), (156, 401), (156, 457))
                d.line('664829', 12, (-28, 340), (-24, 312, 28, 317, 26, 343), (25, 361, 0, 359, 0, 385))
                d.oval('664829', 0, 407, 8)
        d.oval('081926', 508, 428, 864, 394, k=3, a=0.94)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate08.png', u, 12.18, 19.52, credit='Nguồn · NASA Earth Observatory/USGS', fade=0.)
