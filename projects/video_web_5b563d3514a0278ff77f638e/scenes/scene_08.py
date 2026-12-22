from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('100E25/211943/090D20', 0, 0, 1080, 1920)
        d.oval('384C99', 391, 799, 879, 800, k=3, a=0.55)
        d.rect('594868', 0, 0, 1080, 1920, k=4, a=0.12)
        if u < 2.22 or u > 13.8:
            with d.group(540, 667, s=0.96):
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
        else:
            for i in range(3):
                for j in range(3):
                    x = 235 + 289 * i + j * 85
                    bright = 0.56 + 0.37 * sin(3 * u + j * 4 + i)
                    d.rect(['F84360', '40F48B', '396DF3'][j], x - 64, 246, 63, 246, a=bright)
                    d.oval(['FF3E64', '22D76F', '386BFB'][j], x - 29, 376, 123, 242, k=3, a=bright * 0.63)
            if u > 6.23:
                with d.group(540, 854, s=0.69):
                    ox = 0
                    oy = 0
                    shift = 0
                    allon = 1
                    power = 0.62 + 0.11 * sin(5 * u)
                    for j in range(47):
                        row = j // 8
                        xx = (j % 8 - 3.5) * 103 + 47 * (row % 2)
                        yy = (row - 2.5) * 94
                        ch = 0 if j % 13 == 0 else 1 if j * 7 % 15 < 6 else 2
                        col = ['7BA0FF', '5ADCB2', 'FF977D'][ch]
                        with d.group(ox + xx, oy + yy):
                            d.oval('100E20', 0, 4, 52)
                            d.oval(col, 0, 0, 46, a=0.76)
                            d.oval('111432', 0, 0, 35)
                            if ch == 1:
                                d.line('80F7D0', 6, (-16, 14), (-16, -13), (0, 6), (16, -13), (16, 14))
                            elif ch == 2:
                                d.line('FFB396', 6, (-9, -14), (-9, 14), (13, 14))
                            else:
                                d.line('92C4FF', 6, (13, -12), (-21, -21, -14, -1, 0, 0), (21, 1, 13, 24, -12, 12))
                        if ch == 1 or allon:
                            light = 1 if ch == 1 or allon == 2 else 0.51
                            nx = ox + xx + shift * 103 * (1 - 2 * (j % 2))
                            ny = oy + yy
                            if j % 8 == 0 or j % 8 == 7:
                                nx = ox + xx + shift * (1 - 2 * (j % 2)) * 103
                            d.oval('A2FFC1', nx, ny, 61, k=3, a=light * power)
                            d.oval('FFFFFF', nx, ny, 12, a=power * light)
                d.shape('D8F7F5', (161, 495), (951, 495), (971, 1011), (119, 1011), a=0.09)
