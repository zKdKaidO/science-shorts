from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 6.06:
            amount = ease(u, 0.6, 4.41) * 0.84
            with d.group(540, 985):
                d.oval('142536', 0, 281, 251, 49)
                d.rect('5E7F84/DCF6EF/446D78', -216, -227, 432, 479, k=1)
                d.oval('5F8799', 0, 245, 216, 45)
                d.rect('287092/6FC9D1/145C73', -211, 244 - 475 * amount, 422, 1 + amount * 475, k=1)
                d.oval('72D8E2/207997', 0, 244 - 475 * amount, 211, 43)
                d.oval('EDF9F0/6A9196', 0, -228, 216, 52)
                d.oval('133D50', 0, -231, 89, 27)
                for j in range(8):
                    d.line('DAF1DB', 6, (73, 199 - 53 * j), (162 if j % 2 else 128, 199 - 53 * j))
        elif u < 14.01:
            d.oval('061629', 540, 1001, 261)
            for j in range(100):
                a = j * tau / 100 - pi / 2
                d.line('FFCE70' if j < 94 * ease(u, 5.82, 7.63) else '4F6975', 10, (540 + 263 * cos(a), 1001 + 263 * sin(a)), (540 + 309 * cos(a), 1001 + 309 * sin(a)))
            d.shape('FFD078', (552, 855), (462, 995), (524, 995), (513, 1052), (621, 943), (548, 943))
        else:
            for b in range(2):
                x = 301 + 480 * b
                d.rect('135275/249399', x - 171, 876, 342, 368)
                d.line('D7EBE6', 12, (x - 176, 706), (x - 176, 1253), (x + 176, 1253), (x + 176, 706))
                for i in range(26):
                    if not b or i < 4:
                        sgn = 1 - 2 * (i % 2)
                        with d.group(x - 126 + i % 6 * 49, 909 + i // 6 * 67 + 11 * cos(u + i)):
                            sz = 17
                            d.oval('11213C', 0, 5, sz + 4)
                            d.oval('FFD780/D77443' if sgn > 0 else 'A1F8FE/2799C6', 0, 0, sz)
                            d.line('0B2543', 6, (-sz * 0.6, 0), (sz * 0.6, 0))
                            if sgn > 0:
                                d.line('0B2543', 6, (0, -sz * 0.6), (0, sz * 0.6))
    if u < 6.06:
        blit(img, text('New Mexico', BV_XBOLD, 43, (225, 250, 244)), 540, 665)
        if u > 3.26:
            blit(img, text('Tới 5 000 lít/ngày', BV_XBOLD, 60, (255, 230, 172)), 540, 1407)
    elif u < 14.01:
        if u > 6.92:
            blit(img, text('> 94%', BV_XBOLD, 78, (255, 241, 193)), 540, 1132)
            blit(img, text('Điện mặt trời tận dụng được', BV_XBOLD, 44, (234, 246, 253)), 540, 1391)
    else:
        for j in range(2):
            blit(img, text(['Đầu vào', 'Đầu ra'][j], BV_XBOLD, 48, (233, 241, 242)), 301 + j * 480, 1346)
