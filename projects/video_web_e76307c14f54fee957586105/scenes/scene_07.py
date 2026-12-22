from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    pan = ease(u, 17.41, 18.45)
    glare = ease(u, 14.8, 16.48)
    with vector_layer(img) as d:
        d.rect('020A18/14233B/04091B', 0, 0, 1080, 1920)
        d.oval('22486A', 790, 706, 713, 1101, k=3, a=0.47)
        for n in range(71):
            d.oval('D0E3F4', n * 367 % 1091, n * 229 % 1914, 1 + n % 3, a=0.43 + 0.18 * cos(n + u * 0.75))
        with d.group(531 - 2053 * pan, 987):
            for n in range(97):
                a = 2.4 * n
                h = 190 + 211 * (0.5 + 0.5 * sin(71 * n)) ** 2
                with d.group(0, 0, r=a + 0.013 * u):
                    d.line('AEFF72', 3 + n % 6, (139, 0), (204, -37, h, 54, h + 12, 0), a=0.15 + sin(n * 81) * 0.1)
            d.oval('B5FE59', 0, 0, 451, k=3)
            d.oval('E2FF8B', 0, 0, 193)
            d.oval('050916', 0, 0, 182)
            d.oval('F8FDCC', 0, 0, 186, a=0.78 * glare)
            d.oval('FEFFD7', 0, 0, 1304, k=3, a=0.83 * glare)
        if pan > 0:
            with d.group(521 + 1278 * (1 - pan), 934):
                d.shape('1D4E6C/182F44/051320', (-419, 68), (-413, -105), (-245, -272), (218, -272), (412, -104), (419, 68), (387, 203), (-416, 203))
                d.shape('101924/436787', (-334, -109), (-217, -237), (196, -237), (329, -109))
                d.rect('091525', -212, 72, 424, 99)
                for n in range(5):
                    d.line('447183', 5, (-191, 82 + n * 19), (191, 82 + n * 19))
                for side in [-1, 1]:
                    d.rect('030C16', side * 295 - 81, 176, 164, 96)
                    d.oval('FFF8D1', side * 295, 0, 94, 57)
                    d.oval('FFFEEF', side * 295, 0, 429, 394, k=3, a=0.46 * ease(u, 18.01, 19.38))
                    d.oval('FFFFE0', side * 295, 0, 159, 124, k=3)
        d.oval('071326', 511, 421, 862, 366, k=3, a=0.88)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate07.png', u, 4.5, 14.75, credit='Nguồn · ESA/Proba-3/ASPIICS', fade=0.)
