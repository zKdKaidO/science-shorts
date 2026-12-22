from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        angle = 0.28 * (ease(u, 11.51, 12.05) - ease(u, 12.05, 12.55))
        flash = ease(u, 11.66, 12.9) * (1 - 0.64 * ease(u, 13, 18.6))
        with d.group(540, 846, s=0.78 + 0.26 * ease(u, 2, 9), anchor=(510, 816)):
            d.shape('699b48/325234/102328', (-30, 837), (300, 744, 700, 896, 1110, 784), (1100, 1490), (-10, 1520))
            d.shape('ffad66/b93637/511a2a', (-5, 840), (300, 753, 700, 901, 1090, 795), (1090, 1000), (520, 1160, 260, 928, -10, 1000))
            for i in range(22):
                x = i * 52 - 10
                d.oval('5d1321', x, 870 + 20 * sin(i * 0.4), 21, 13, a=0.8)
                d.oval('e57856', x, 867 + 20 * sin(i * 0.4), 17, 9)
                d.line('bedc84', 4, (x, 1130), (x - 20, 1210, x + 80, 1280, x + 65, 1400), a=0.38)
            d.oval('371725', 510, 839, 111, 32, k=2)
            d.oval('ffc77a/b86d39/6a1929', 510, 823, 83, 29, k=2)
            with d.group(510, 816, r=angle):
                d.shape('ffdf99/dda050/8b341a', (-40, 0), (-16, -93, -16, -163, -10, -234), (-4, -300, 0, -315, 2, -313), (12, -276, 10, -120, 36, 0), k=1)
                d.line('fff1bc', 3, (-19, -21), (-8, -151, 0, -300))
            d.oval('fff48f', 510, 824, 185, 110, k=3, a=0.8 * flash)
            d.oval('ffffb4', 510, 820, 24, 20, k=3, a=flash)
        d.oval('52fe81', 540, 931, 525, 337, k=3, a=0.89 * flash)
        for i in range(45):
            x = 175 + i * 85 % 712 + 8 * sin(u * 0.9 + i)
            y = 870 + i * 67 % 244 + 8 * cos(u + i * 13)
            d.oval('cbff94', x, y, 24, k=3, a=flash)
            d.oval('e5ffbc', x, y, 4, a=flash)
        for i in range(6):
            d.line('f5e39a', 2, (115 + i * 169, 810), (155 + i * 152, 975, 80 + i * 166, 1066, 167 + i * 147, 1100), a=0.42)
    blit(img, text('Ca²', BV_XBOLD, 53, (182, 255, 140)), 730, 720, ease(u, 6, 6.4))
    blit(img, text('+', BV_XBOLD, 36, (182, 255, 140)), 794, 709, ease(u, 6, 6.4))
    blit(img, text('Mô phỏng · màu quy ước', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
