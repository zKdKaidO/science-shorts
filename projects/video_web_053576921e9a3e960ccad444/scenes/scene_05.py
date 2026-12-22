from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('081326/172F43/091526', 0, 0, 1080, 1920)
        d.oval('325E78', 510, 897, 669, 812, k=3, a=0.59)
        for i in range(21):
            d.line('628799', 2, (18 + i * 53, 0), (18 + i * 53, 1920), a=0.11)
        d.rect('799295', 0, 0, 1080, 1920, k=4, a=0.09)
        if u < 3.75:
            g = ease(u, 0.31, 3.26)
            d.line('B46528', 55, (214, 889 + 181 * g), (866, 889 + 181 * g))
            d.line('FFD187', 25, (214, 876 + 181 * g), (866, 876 + 181 * g))
            cy = 1271 - 201 * g
            for i in range(10):
                x = 246 + i * 65
                d.line('0D344B', 24, (x, cy - 90), (x + 62, cy - 83, x + 52, cy + 87, x - 11, cy + 93))
                d.line('68E9E2', 13, (x, cy - 90), (x + 62, cy - 83, x + 52, cy + 87, x - 11, cy + 93), (x - 28, cy + 93, x + 44, cy - 88, x + 65, cy - 90))
        else:
            sweep = ease(u, 4.06, 8.84)
            col = 'FFBE67' if u > 16.12 else '58DAE2'
            for j in range(3):
                with d.group(540, 907 + 186 * j, r=[-0.18, 0.16, -0.18][j]):
                    for i in range(13):
                        x = i * 62 - 373
                        if i <= sweep * 13:
                            d.oval('1C626E', x, 0, 26, 53)
                            d.oval('10283C', x, 0, 19, 43)
                    d.line('BA5E2B', 33, (-400, 0), (-399 + 795 * sweep, 0))
                    d.line('FFCA75', 19, (-400, -5), (-398 + 795 * sweep, -5))
                    for i in range(13):
                        x = i * 62 - 373
                        if i <= sweep * 13:
                            d.line(col, 13, (x, -47), (x + 32, -40, x + 31, 44, x, 47))
                            d.line('E8FEED', 4, (x, -47), (x + 30, -40, x + 30, 44, x, 47))
                    if sweep < 1:
                        d.oval('C4FFFF', -396 + 795 * sweep, 0, 126, k=3, a=0.87)
                        d.line('B5F9FF', 8, (-397 + 795 * sweep, -141), (-397 + 795 * sweep, 141))
            for i in range(6):
                d.oval('CCFFFF', 194 + i * 137, 1433, 9, a=0.12 + ease(u, 15.31, 16.12) * 0.77)
