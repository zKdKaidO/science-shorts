from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        lift = ease(u, 9.36, 10.3)
        force = ease(u, 8.44, 10.2)
        drift = -166 * max(u - 12, 0)
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        d.rect('172844/776352/492E32', 0, 0, 1080, 1920, a=1 - lift)
        if lift < 1:
            for i in range(7):
                d.rect('DEAF71', 88 + i * 153, 0, 5, 1920, a=0.11 * (1 - lift))
            d.rect('9BB8C0/56718F', 86, 459, 890, 757, a=0.78 * (1 - lift))
            for i in range(3):
                d.rect('E6C187', 87 + i * 442, 415, 12, 860, a=0.6 * (1 - lift))
            with d.group(-213 + 482 * u, 735 - 0.81 * u, r=-0.16, s=0.68):
                d.shape('F5F3D9/7892A3', (-279, -5), (-313, -93), (-248, -93), (-171, -25), (125, -25), (213, -24, 246, 12, 240, 18), (-223, 20))
                d.shape('798DA1/4A6378', (-82, 5), (85, 1), (-97, 115), (-147, 115))
                for i in range(10):
                    d.oval('143855', -161 + i * 27, -8, 7, 8)
        with d.group(512, 1298 - 376 * lift, r=(-0.075 + 0.22 * force + 0.028 * sin(u * 4) * force) * (1 - ease(u, 12.4, 14)), s=1.06):
            if force > 0.001:
                for i in range(34):
                    side = 1 if i % 2 else -1
                    z = (i * 109 - 282 * u) % 1080 - 584
                    x = side * (41 + i * 83 % 269)
                    h = side * (395 - abs(x))
                    d.line('C1F3FF', 4, (x + h * ease(-z, -217, 115), z), (x + h * ease(-z + 58, -217, 115), z - 58), a=0.7 * force)
            with d.group(0, -302, s=ease(u, 2.1, 3.19) + 0.0001):
                d.line('372F2D', 27, (0, -17), (0, 342), (1, 452, 124, 443, 122, 342))
                d.line('F2C487/B96D39', 16, (0, -17), (0, 342), (1, 452, 124, 443, 122, 342))
                d.line('303950', 16, (0, -240), (0, -149))
                for i in range(8):
                    x = -363 + 91 * i
                    z = x + 91
                    a = x * x * 0.00046
                    b = z * z * 0.00046
                    d.shape('F09864/D74625/932330' if i % 2 else 'FFF4D1/EABA68/C98637', (x, a), (0.89 * x, -112 + 0.79 * a, 0.2 * x, -201, 0, -202), (0.2 * z, -201, 0.89 * z, -112 + 0.79 * b, z, b), (x + 45, (a + b) / 2 - 42, x, a))
                d.oval('F7CB89', 0, -212, 19, 15)
        caption = 407 + 922 * lift
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
