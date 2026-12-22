from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061929/0A3845/10273C', 0, 0, 1080, 1920)
        d.oval('41737E', 288, 911, 763, 1088, k=3, a=0.59)
        d.rect('6C9A9F', 0, 0, 1080, 1920, k=4, a=0.16)
        for n in range(46):
            xx = (319 * n + 18 * u) % 1217 - 63
            yy = n * 151 % 1922
            d.line('87BBBD', 2, (xx, yy), (xx + 41, yy + 8, xx + 54, yy - 11, xx + 81, yy), a=0.13)
        with d.group(519, 1010, r=0.42):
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
            d.rect('D4B67A/FFE8AA/E5CB89', -156, 281, 312, 176)
            d.shape('AE8148', (107, 457), (156, 401), (156, 457))
            d.line('664829', 12, (-28, 340), (-24, 312, 28, 317, 26, 343), (25, 361, 0, 359, 0, 385))
            d.oval('664829', 0, 407, 8)
        d.oval('081320', 518, 446, 801, 403, k=3)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate01.png', u, 0.0, 9.05, credit='Nguồn · NASA Earth Observatory/USGS', fade=0.)
