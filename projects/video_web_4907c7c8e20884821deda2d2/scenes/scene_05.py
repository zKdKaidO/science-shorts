from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0c1022/213852/101126', 0, 0, 1080, 1920)
        z = 8.2
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2f80b3', 590, 951, 804, 480, k=3, a=0.38)
        d.line('ffb16b', 91, (734, 1017), (892, 1062), (1051, 1154))
        d.oval('d7e7e7/748da1', 492, 897, 332)
        d.oval('fb9059/d64944', 492, 897, 311)
        d.oval('526285/142539', 492, 897, 279)
        d.oval('93dcec/315d81', 225, 897, 87, 166)
        d.oval('c0fbff/6da6c1', 292, 897, 48, 137)
        d.oval('0a1d28', 201, 897, 23, 98)
        for i in range(38):
            a = -1.41 + i * 0.079
            if abs(a - 0.44) > 0.16:
                d.line('ffdb6c', 9, (492 + 263 * cos(a), 897 + 263 * sin(a)), (492 + 289 * cos(a), 897 + 289 * sin(a)))
        for j in range(8):
            y = 1008 + 6 * j
            d.line('ffde93', 4, (629, 658 + 63 * j), (765, 730 + 59 * j, 714, y, 770, y), (917, y + 53, 1070, y + 138), a=e)
        for j in range(32):
            d.line('f4febb', 5, (756 + 86 * cos(tau * j / 32), 1023 + 86 * sin(tau * j / 32)), (756 + 86 * cos(tau * (j + 1) / 32), 1023 + 86 * sin(tau * (j + 1) / 32)), a=f)
    blit(img, text('Võng mạc', BV_XBOLD, 44, (255, 174, 112)), 864, 663, 1)
    blit(img, text('Điểm mù', BV_XBOLD, 42, (255, 244, 171)), 821, 1178, f)
    blit(img, text('Sơ đồ mắt', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
