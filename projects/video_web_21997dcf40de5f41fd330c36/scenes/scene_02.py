from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    e = ease(u, 1.92, 2.85)
    off = -1300.0 * (1.0 - e)
    ra = ease(u, 1.92, 2.25)
    ha = ease(u, 2.8, 3.3)
    rp = ease(u, 2.8, 3.9)
    s = 1.0 + 0.07 * ease(u, 3.0, 7.5)
    nums = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15']
    sh = 0.5 + 0.5 * sin(tau * cycle(u, 3.4))
    with vector_layer(img) as d:
        d.rect('101a20/0b1115/05080b', 0, 0, 1080, 1920)
        with d.group(680, 740, s=s, anchor=(680, 740)):
            d.oval('3f6475/16242c', -60, 820, 480, 360, a=0.55, k=3)
            d.rect('16232b/0e171d/0a1115', 70, 470, 940, 540, a=0.65)
            d.rect('2a3c46/0d151a', 70, 470, 940, 540, a=0.12, k=4)
            d.line('6f8f9c', 4, (70, 470), (70, 1004), a=0.35)
            d.line('6f8f9c', 4, (1010, 470), (1010, 1004), a=0.3)
            d.line('8fb3c1', 3, (70, 470), (1010, 470), a=0.25)
            d.line('c9e6ef', 2, (96, 520), (96, 990), a=0.12)
            d.oval('000000', 480, 1002, 190, 16, a=0.35, k=3)
            d.rect('f4f8fa/dde6eb/a9b7c0', 330, 740, 290, 270, k=1)
            d.rect('ffffff/c3cfd7', 330, 740, 290, 270, a=0.16, k=4)
            d.shape('b4c1c9/8e9da7', (620, 740), (634, 724), (634, 1008), (620, 1008))
            d.shape('ffffff/e3ecf1', (344, 724), (634, 724), (620, 740), (330, 740))
            d.line('ffffff', 3, (333, 742), (333, 998), a=0.75)
            d.line('ffffff', 2, (345, 726), (630, 726), a=0.6)
            d.oval('dff6ff', 475, 998, 150, 5, a=0.18 + 0.1 * sh, k=3)
            d.oval('bff4ff', 689, 1000, 12 + 70 * rp, 3 + 5 * rp, a=0.55 * (1 - rp) * min(1.0, ha * 4))
            d.oval('000000', 700, 760 + off * 0.2, 60, 340, a=0.12 * ra, k=3)
            d.rect('ecce90/d8b06c/b4874a', 648, 1000 - 26 * 16.2 + off, 82, 26 * 16.2 + 14, a=ra, k=1)
            d.rect('f3dcab/a77d42', 648, 1000 - 26 * 16.2 + off, 82, 26 * 16.2 + 14, a=0.22 * ra, k=4)
            d.line('fff1cf', 2, (650, 1000 - 26 * 16.2 + off), (650, 1012 + off), a=0.8 * ra)
            d.line('7a5226', 2, (729, 1000 - 26 * 16.2 + off), (729, 1012 + off), a=0.8 * ra)
            for i in range(156):
                y = 1000 - 2.6 * i + off
                if y > -40:
                    L = 30 if i % 10 == 0 else 19 if i % 5 == 0 else 10
                    d.line('3b2410', 2.4 if i % 10 == 0 else 1.3, (650, y), (650 + L, y), a=ra)
            d.rect('5a5d60/46494c/2f3235', -120, 1001, 1320, 1100)
            d.rect('77797c/2a2d30', -120, 1001, 1320, 1100, a=0.28, k=4)
            d.oval('6c7378/2f3235', 40, 1180, 520, 260, a=0.25, k=3)
            d.line('8f9396', 3, (-120, 1003), (1200, 1003), a=0.8)
            d.line('8fe6ff', 2, (-120, 1000), (1200, 1000), a=0.85)
            d.line('dffaff', 4, (630, 1000), (745, 1000), a=ha)
            d.line('FFE186', 4, (600, 740), (692, 740), a=ha)
            d.oval('FFE186', 646, 740, 46, 14, a=0.3 * ha, k=3)
    if u > 2.1:
        for n in range(16):
            y = 1000 - 26 * n + off - (13 if n == 0 else 0)
            Y = 740 + (y - 740) * s
            if Y > -30:
                blit(img, text(nums[n], BV_XBOLD, 32 if n == 10 else 25, (59, 36, 16)), int(round(680 + (706 - 680) * s)), int(round(Y)))
        Yc = 740 + (1000 - 26 * 15.82 + off - 740) * s
        if Yc > -30:
            blit(img, text('cm', BV_XBOLD, 18, (59, 36, 16)), int(round(680 + (706 - 680) * s)), int(round(Yc)))
