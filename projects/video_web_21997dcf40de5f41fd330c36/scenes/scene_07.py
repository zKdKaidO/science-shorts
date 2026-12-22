from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    pan = ease(u, 8.2, 9.22)
    y = 664 - 285 * pan
    sea = y + 84
    twin = ease(u, 5.1, 7.82)
    lift = ease(u, 8.45, 10.34)
    with vector_layer(img) as d:
        d.rect('081827/101F33/081422', 0, 0, 1080, 1920)
        d.oval('177391', 645, 770, 780, 940, a=0.23, k=3)
        for j in range(17):
            d.line('5893BA', 1, (0, 80 + j * 110), (1080, 80 + j * 110), a=0.09)
            d.line('5893BA', 1, (j * 110 - 10, 0), (j * 110 - 10, 1920), a=0.08)
        d.rect('146885/123D60/0A1E31', 0, sea, 1080, 1920 - sea)
        for n in range(11):
            d.line('4C9CBD', 2, (26, sea + 77 * n), (1056, sea + 77 * n), a=0.18)
        for idx in range(2):
            xx = 361 - 199 * twin if idx == 0 else 1110 - 487 * twin
            w = 253
            sn = 18 + 50 * idx
            top = y + sn
            th = 720 - 340 * idx
            d.shape('EEF7F8/9CD9ED/3B82A7', (xx, top), (xx + w, top), (xx + w - 4, top + th * 0.76), (xx + w - 17, top + th), (xx + 15, top + th), (xx, top + th * 0.9))
            d.shape('4B94B7/255879', (xx + w * 0.65, top + th * 0.16), (xx + w, top + th * 0.46), (xx + w - 17, top + th), (xx + w * 0.32, top + th), (xx + w * 0.76, top + th * 0.78), a=0.52)
            d.shape('F0FDFF/7FCEE9', (xx, top + th * 0.12), (xx + w * 0.35, top + th * 0.24), (xx + w * 0.15, top + th * 0.54), (xx + 15, top + th), a=0.5)
            d.shape('C5F7FF/84C5DC', (xx + w * 0.53, top), (xx + w * 0.89, top), (xx + w * 0.45, top + th * 0.41), (xx + w * 0.21, top + th * 0.37), a=0.54)
            for n in range(38):
                px = xx + w * (0.09 + 0.82 * (n * 0.713 % 1))
                py = top + th * (0.08 + 0.84 * (n * 0.39173 % 1))
                d.oval('E3F7FF', px, py, 2 + n % 3, 2 + 2 * (n % 3), a=0.3)
            d.line('DDFBFF', 5, (xx, top), (xx + w, top))
            d.line('FFFFFF', 3, (xx + 30, top + 2), (xx + 52, top + th * 0.11), (xx + 43, top + th * 0.18), (xx + 78, top + th * 0.21), a=0.57)
            if sn > 0.01:
                d.rect('FFFFFF/F8FCFF/DEEDFF', xx, top - sn, w, sn)
                for n in range(9):
                    d.oval('FFFFFF', xx + w * (n + 0.5) / 9, top - sn, w / 18 + 2, min(8, sn * 0.2))
            if u < 9.95:
                d.rect('0B3752/0E3451/092338', xx - 3, sea + lift * 748, w + 6, 790)
            if u >= 10.2:
                f = ease(u, 10.2, 11.65)
                mx = xx - 25
                d.line('FFE093', 4, (mx, top), (mx, top + th * f))
                for ah in [0, th * f]:
                    d.line('FFE093', 4, (mx - 9, top + ah), (mx + 10, top + ah))
        d.line('8EEBFF', 4, (0, sea), (1080, sea))
        if u < 5.3:
            z = ease(u, 0.25, 1.6)
            d.line('FFDC8E', 4, (350, y), (240, y + 1), (183, y + 68), a=z)
            d.line('C1EDFF', 4, (627, y + 44), (771, y + 44), (821, y + 91), a=z)
            for n in range(16):
                d.oval('77CBDF', 146 + 53 * n, sea + 275 + 19 * sin(n + u), 4, 6, a=0.28)
        if u > 6.53:
            f = ease(u, 6.53, 8.09)
            for n in range(28):
                d.line('FFD76C', 4, (117 + n * 30, y - 13), (128 + n * 30, y - 13), a=f)
        if u > 11.67:
            z = ease(u, 11.67, 12.56)
            d.line('F6BD76', 6, (491, 712), (559, 712), a=z)
            d.line('F6BD76', 6, (491, 743), (559, 743), a=z)
            d.line('F6BD76', 7, (552, 690), (498, 765), a=z)
        if u > 13.6:
            d.oval('114966', 761, 1035, 189, 112, k=3, a=0.74)
            f = ease(u, 14.38, 15.14)
            d.line('FE896D', 9, (662, 1070), (662 + 190 * f, 1070 - 71 * f))
    if 1.35 < u < 5.3:
        blit(img, text('Tuyết', BV_XBOLD, 47, (255, 228, 173)), 177, y + 126)
        blit(img, text('Băng', BV_XBOLD, 47, (201, 239, 255)), 831, y + 154)
    if u > 9.2:
        blit(img, text('Tuyết mỏng', BV_XBOLD, 42, (237, 245, 255)), 284, y - 72)
        blit(img, text('Tuyết dày', BV_XBOLD, 42, (237, 245, 255)), 749, y - 72)
    if u > 13.6:
        blit(img, text('× 10', BV_XBOLD, 71, (255, 231, 207)), 757, 1036)
