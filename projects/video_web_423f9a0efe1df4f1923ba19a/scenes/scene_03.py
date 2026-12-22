from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071f27/295343/071a26', 0, 0, 1080, 1920)
        z = 13.46
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(88):
            d.oval('b5de80', j * 783 % 1170, 574 + j * 281 % 751, 12 + j % 16, 12, k=3, a=0.16 * (1 + 0.3 * sin(u + j)))
        index = min(5, int(6 * ease(u, z - 0.5, D - 3)))
        d.rect('3b623a/173a29', 75, 611, 930, 621)
        for j in range(61):
            d.oval('9da741', 95 + 117 * j % 889, 642 + 17 * j % 556, 72, 37, a=0.09, k=3)
        with d.group(75, 611, s=3.1):
            channels = [[(104, 0), (130, 17, 173, 72, 188, 82), (203, 117, 179, 139, 145, 103), (123, 85, 89, 55, 69, 83), (46, 128, 117, 110, 117, 149), (118, 168, 111, 187, 115, 200)], [(94, 0), (100, 29, 157, 64, 191, 89), (203, 130, 179, 146, 151, 111), (120, 77, 72, 51, 55, 82), (37, 119, 82, 103, 106, 116), (131, 140, 104, 171, 111, 200)], [(86, 0), (98, 34, 158, 59, 189, 75), (214, 117, 177, 137, 151, 117), (104, 84, 68, 33, 50, 83), (37, 141, 98, 73, 111, 100), (131, 121, 114, 174, 110, 200)], [(94, 0), (116, 42, 203, 53, 196, 88), (194, 159, 112, 82, 85, 63), (49, 37, 37, 75, 43, 94), (53, 131, 70, 72, 107, 96), (127, 106, 124, 162, 108, 200)], [(80, 0), (114, 51, 211, 58, 197, 100), (193, 154, 161, 88, 139, 90), (100, 92, 135, 134, 110, 200)], [(87, 0), (124, 66, 212, 50, 196, 105), (211, 163, 169, 148, 164, 105), (163, 61, 111, 74, 123, 108), (127, 140, 122, 169, 98, 200)]]
            if index >= 4:
                d.line('799373' if index == 5 else 'be9d65', 6, (122, 99), (77, 58, 42, 21, 41, 93), (41, 135, 94, 66, 122, 99))
            d.line('d6b274', 10, *channels[index])
            d.line('fee5a3', 3, *channels[index])
            if index >= 4:
                d.line('cfbb88', 6, (195, 93), (191, 114, 176, 118, 164, 113))
        d.oval('27372d', 850, 741, 24)
        d.oval('ff6951', 850, 741, 18)
        d.oval('ffddc1', 844, 736, 6)
    blit(img, text(['1985', '1997', '2007', '2013', '2017', '2023'][index], BV_XBOLD, 58, (255, 246, 209)), 857, 1159, 1)
    blit(img, text('Landsat · NASA SVS · vẽ lại', BV_XBOLD, 33, (254, 241, 199)), 540, 584, 1)
    blit(img, text('Ucayali · Peru', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
