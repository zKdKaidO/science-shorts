from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('100E25/211943/090D20', 0, 0, 1080, 1920)
        d.oval('384C99', 391, 799, 879, 800, k=3, a=0.55)
        d.rect('594868', 0, 0, 1080, 1920, k=4, a=0.12)
        with d.group(540, 1109, r=0.081 * cos(u) * (1 - ease(u, 3, 5)), s=1 + 0.12 * ease(u, 3.1, 5.1)):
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
            for j in range(5):
                f = ease(u, 7.15 + 0.23 * j, 7.47 + 0.23 * j)
                d.oval('FFFFFF', (j - 2) * 48, -256, 11, a=f)
            d.oval('F7E58C', 50 * sin(u), 236 - 45 * ease(u, 4.23, 5.55), 19, k=3, a=1 - ease(u, 5.57, 6.2))
