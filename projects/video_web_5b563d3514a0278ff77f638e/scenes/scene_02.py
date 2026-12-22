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
        d.rect('100E25/211943/090D20', 0, 0, 1080, 1920)
        d.oval('384C99', 391, 799, 879, 800, k=3, a=0.55)
        d.rect('594868', 0, 0, 1080, 1920, k=4, a=0.12)
        if u < 4.55:
            with d.group(483, 749, r=-0.51):
                for j in range(84):
                    y = j * 11 - 301
                    for sg in (-1, 1):
                        d.line(['368D83', '5787A7', '4FC8BE', '95C977'][j % 4], 5, (0, y), (299 * sg, y - 262, 310 * sg, y - 416 + 9 * sin(u + j)))
                d.line('FFDD86', 9, (0, 629), (0, -289))
                for j in range(6):
                    d.oval(['977444', '65A95E', 'BE9948', '23644C', '00AAD7', '191943'][j], 0, -148 + j * 13, 197 - j * 25, 278 - j * 38)
        else:
            with d.group(540, 699, s=0.92):
                for i in range(3):
                    with d.group(0, 0, s=1 - i * 0.052):
                        d.shape(['0D1125', '9DAEBF/F7EFDA/8996AB', '0E142B'][i], (-227, -439), (227, -439), (302, -439, 302, -357), (302, 357), (302, 439, 227, 439), (-227, 439), (-302, 439, -302, 357), (-302, -357), (-302, -439, -227, -439))
                d.line('455067', 12, (-52, -338), (52, -338))
                d.line('F9FAFC', 8, (-174, -191), (174, -191), (174, 157), (-174, 157), (-174, -191))
                for i in range(7):
                    x = 61 * (i - 3)
                    y = 264 + 23 * sin(i + u * 2)
                    color = ['FF6F7D', 'FAA743', 'FFF590', '76EFAD', '76DFFE', '8687FD', 'E983FF'][i]
                    d.oval(color, x, y, 23)
                    d.oval(color, x, y, 54, k=3, a=0.55)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_02_527e4414ecdb.jpg', u, 0.7, 4.1, credit='Nguồn · Gordana Adamovic-Mladenovic ')
