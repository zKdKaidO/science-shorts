from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        sea = 1196
        d.rect('061B37/326995/FAE0BC', 0, 0, 1080, sea)
        d.oval('FFEDBB', 912, sea - 217, 101)
        d.oval('FFE388', 909, sea - 220, 323, k=3, a=0.43)
        d.rect('278EB1/07466E/04132D', 0, sea, 1080, 1920 - sea)
        d.rect('718BB2', 0, 0, 1080, 1920, k=4, a=0.11)
        for j in range(66):
            x = (j * 227 + u * 21) % 1200
            y = sea + 29 + j * 113 % 1022
            d.line('9EDDE0', 4, (x, y), (x - 75, y + 3), a=0.22)
        base = 879
        wed = ease(u, 5.66, 7.15)
        f = ease(u, 7.91, 9.77)
        g = ease(u, 10.33, 12.37)
        out = ease(u, 12.42, 16.54)
        d.shape('E0FCFE/579EC2/286382', (-10, base - 92), (208, base - 67), (318, base), (573, base), (670, base - 86), (755, base - 105), (763, sea + 267), (0, sea + 283))
        d.shape('38DDEE/075D84', (229 + 86 * out, base - 53 + 52 * out), (630 - 52 * out, base - 53 + 52 * out), (573, base), (318, base), a=1 - 0.89 * out)
        wid = 4 + 34 * f
        d.shape('154360', (468 - wid, base), (468 + wid, base), (475, base + 297))
        d.shape('219ACC', (468 - wid, base - 3), (468 + wid, base - 3), (475, base + 295 * wed), a=wed)
        if u < 10.48:
            for sg in (-1, 1):
                with d.group(468 + sg * (48 + 79 * f), 977, r=pi if sg < 0 else 0):
                    d.line('FFA757', 9, (-64, 0), (12, 0), a=f)
                    d.shape('FFB55C', (1, -26), (37, 0), (1, 26), a=f)
        else:
            d.line('138BBF', 28, (470, 990), (753, 990), (817, 1000, 805, sea), a=g * (1 - out))
            for i in range(11):
                j = (u * 1.4 + i * 0.17) % 1
                d.oval('B1F0FF', 809 + 54 * sin(i * 14.3) * j, sea - 121 * j * (1 - j), 7, a=g * (1 - out))
        d.rect('063B5A', 0, sea, 1080, 1920 - sea, a=0.58)
        d.line('ADE9FF', 7, (758, sea), (1080, sea))
