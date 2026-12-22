from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    bench = ease(u, 1.55, 2.38)
    lift = ease(u, 5.9, 7.45)
    close = ease(u, 10.78, 11.35)
    opening = ease(u, 8.48, 8.95)
    fall = min(1, max(0, (u - 8.95) / 1.72))
    reveal = ease(u, 11.56, 12.1)
    change = ease(u, 13.48, 14.64)
    other = ease(u, 15.15, 15.44)
    egg = ((-108, 0), (-108, -46, -60, -80, -4, -80), (58, -80, 100, -36, 100, 0), (100, 36, 58, 80, -4, 80), (-60, 80, -108, 46, -108, 0))
    with vector_layer(img) as d:
        d.rect('513824/2c201c/191421', 0, 0, 1080, 1920, k=0)
        d.oval('c68c49', 192, 270, 680, 680, a=0.34, k=3)
        d.rect('121b26/25313a/181520', 0, 0, 1080, 1920, a=bench, k=0)
        d.oval('99856e', 537, 907, 820, 660, k=3, a=0.35 * bench)
        if bench < 1:
            with d.group(-bench * 1000, 0):
                d.rect('bd864a/7a4e2a', -80, 916, 709, 84, k=0)
                d.rect('e7b878', -80, 908, 709, 13)
                for i in range(6):
                    d.line('83562e', 3, (-20, 926 + i * 11), (391, 925 + i * 12), (615, 937 + i * 9), a=0.5)
                d.oval('3b2616', 492, 904, 129, 18, k=3)
                with d.group(485 + 80 * ease(u, 0, 1.42), 780, r=0.06 + 0.12 * u, s=1.58):
                    d.shape('f7e6c8/dcb98e/9a6e45', *egg, k=0)
                    d.oval('fff7df', -31, -39, 50, 21, k=3, a=0.82)
                    for i in range(21):
                        d.oval('894421', 70 * sin(i * 311), 49 * cos(i * 78), 0.8 + i % 3, a=0.38)
        if bench > 0:
            for slot in range(2):
                x = 303 + 474 * slot
                with d.group(x + (1 - bench) * 1280, 0):
                    floorY = 1060 + close * 214
                    y0 = 691 - lift * 286
                    base = y0 + 68
                    rod = 176 if slot == 1 else -176
                    d.rect('373f48/869ba0/334047', rod - 15, 178, 30, floorY - 178, k=1)
                    d.rect('b7cecd', rod - 8, 181, 3, floorY - 182)
                    for i in range(39):
                        d.rect('1e2732', rod - 11, 206 + i * 21, 17 if i % 5 == 0 else 8, 4)
                    d.rect('d6d3c5/555f69/28232a', -208, floorY, 416, 45, k=0)
                    d.rect('eef2e2', -208, floorY, 416, 5)
                    d.rect('0f1821', -165, floorY + 46, 42, 20)
                    d.rect('0f1821', 123, floorY + 46, 42, 20)
                    with d.group(0, y0 - 540 * close):
                        d.rect('a3b3b7/506576', -196, -131, 392, 42, k=0)
                        for side in (-1, 1):
                            jaw = side * ((54 if slot == 0 else 71) + opening * 77)
                            d.rect('758a9a/354657', jaw - 11, -108, 22, 131, k=1)
                            d.oval('d3dbd6', jaw, -105, 10)
                            d.oval('455561', jaw, -105, 5)
                            d.rect('cc8040/ffcf7c', jaw - 12, -23, 24, 51, k=1)
                            d.line('2c3543', 4, (jaw - 9, 15), (jaw + 8, 15))
                    s = 0.63 + 0.64 * close
                    radius = 108 if slot == 0 else 80
                    yy = (y0 + 68 - radius * 0.63) * (1 - fall * fall) + (floorY - radius * s) * fall * fall
                    if 7.45 < u < 10.7:
                        for q in range(6):
                            d.line('ffc975', 3, (-16, base + 64 * q), (16, base + 64 * q), a=0.57)
                    d.oval('111519', 0, floorY, 128 - 42 * fall, 18, a=0.33 + 0.5 * fall, k=3)
                    broken = reveal if slot == 0 else other
                    move = 0 if slot == 0 else 246 * change * (1 - other)
                    with d.group(0, yy - move, s=s):
                        with d.group(0, 0, r=pi * 0.5 if slot == 0 else 0):
                            d.shape('f7e6c8/dcb98e/9a6e45', *egg, k=0)
                            for i in range(36):
                                d.oval('8f5529', sin(i * 36) * 71, cos(i * 57) * 45, 0.9 + i % 3 * 0.6, a=0.42)
                        d.oval('fff9dc', -27, -35, 47, 25, k=3, a=0.84)
                        if broken > 0:
                            h = 99 if slot == 0 else 73
                            d.line('4d3223', 5, (-17, h), (5, h * 0.66), (-16, h * 0.36), (12, 4), (0, -29), (13, -48), a=broken)
                            d.line('593721', 3, (-16, h * 0.36), (-38, h * 0.37), (-54, h * 0.13), a=broken)
                            d.line('593721', 3, (12, 4), (32, -5), (46, 3), (64, -33), a=broken)
                    if 12.12 < u < 13.62 and slot == 1:
                        d.oval('abeab0', 0, floorY + 3, 151, 8, k=3, a=0.78)
            if 6.5 < u < 8.7:
                d.line('ffe186', 4, (151, base), (924, base), a=0.93)
        if u > 16.12:
            a = ease(u, 16.12, 16.51)
            d.rect('0D1924/1D2E39', 85, 618, 892, 883, a=a)
            d.line('9FC1CA', 2, (523, 842), (523, 1326), a=0.41 * a)
            for side in [0, 1]:
                with d.group(307 + 438 * side, 1032):
                    for n in range(100):
                        x = 33 * (n % 10 - 4.5)
                        y = 33 * (n // 10 - 4.5)
                        broken = n < (55 if side == 0 else 5)
                        color = 'E78E5A' if broken else '487283'
                        d.oval(color, x, y, 12, a=a)
                        if broken:
                            d.line('612D17', 3, (x, y - 11), (x - 4, y - 1), (x + 4, y + 1), (x, y + 10), a=a)
    if 11.75 < u < 16.28:
        blit(img, text('Đứng dọc', BV_XBOLD, 44, (234, 227, 208)), 303, 717)
        blit(img, text('Nằm ngang', BV_XBOLD, 44, (234, 227, 208)), 777, 717)
    if 13.5 < u < 16.2:
        blit(img, text('Một lần thả khác', BV_XBOLD, 43, (255, 225, 134)), 540, 1474)
    if u > 16.39:
        blit(img, text('Thả từ 8 mm', BV_XBOLD, 59, (249, 235, 204)), 521, 687)
        blit(img, text('Dựng dọc', BV_XBOLD, 45, (241, 241, 232)), 307, 797)
        blit(img, text('Nằm ngang', BV_XBOLD, 45, (241, 241, 232)), 745, 797)
        blit(img, text('55% nứt', BV_XBOLD, 58, (248, 164, 103)), 307, 1287)
        blit(img, text('5% nứt', BV_XBOLD, 58, (248, 164, 103)), 745, 1287)
        blit(img, text('Nguồn · APS Physics', BV_XBOLD, 34, (185, 203, 211)), 521, 1414)
