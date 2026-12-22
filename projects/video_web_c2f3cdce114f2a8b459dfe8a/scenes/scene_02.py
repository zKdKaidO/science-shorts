from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('593345/D98258/FAD193', 0, 0, 1080, 963)
        d.oval('FFDFB5', 828, 419, 316, k=3, a=0.5)
        d.oval('FFF2D2', 828, 419, 56, a=0.93)
        for i in range(3):
            y = 786 + 74 * i
            d.shape(('B76851', '9A5647', '783E32')[i], (-10, y), *[(j * 46, y + 51 * sin(i + 3 * j) + 69 * cos(i + j * 0.45) + 14 * sin(j * 11)) for j in range(25)], (1094, 1233), (-10, 1233))
        d.rect('C77848/873F32/371F29', 0, 987, 1080, 935)
        for j in range(57):
            x = (271 * j + 45) % 1099
            y = 1021 + j * 173 % 952
            z = 6 + (y - 1021) * 0.028
            d.oval('4A2425', x + z * 0.77, y + 7, z * 2, z * 0.39, a=0.52)
            d.shape('E29968/813E32', (x - z, y), (x - z * 0.39, y - z * 0.6), (x + z * 0.81, y - 0.43 * z), (x + z, y), (x, y + 4))
        d.rect('BD8968', 0, 0, 1080, 1920, k=4, a=0.18)
        zoom = 1 - ease(u, 0.1, 2.26) + 0.43 * ease(u, 6.04, 9.83)
        with d.group(530 - 653 * zoom, 1050 + 1150 * zoom, s=1.02 + 2.39 * zoom):
            d.oval('331E26', -31, 3, 463, 65, k=3, a=0.86)
            d.line('654F44', 25, (159, -130), (209, -412))
            d.line('CFBE9D', 16, (151, -151), (201, -413))
            d.rect('FFDDA2/BBA485/604335', 87, -511, 220, 123, k=1)
            d.rect('37343A/181922', 141, -498, 178, 98)
            for i in range(2):
                d.oval('C5B8A5', 181 + 99 * i, -451, 33)
                d.oval('254461/090E1D', 181 + 99 * i, -451, 27)
                d.oval('92E4F7', 172 + 99 * i, -464, 8)
            d.rect('F4DDC4/927A63', 9, -491, 120, 92, k=1)
            d.oval('303743', 56, -457, 28)
            d.oval('6A99A5/111529', 56, -457, 22)
            d.oval('201E27', 322, -411, 12, 14)
            d.line('62534E', 12, (194, -391), (249, -327), (130, -232))
            d.oval('DEB888/A76D30', -170, -254, 94, 55)
            d.line('473230', 12, (-227, -216), (-269, -361))
            d.rect('E6CC99/917453', -408, -213, 162, 87)
            for i in range(7):
                d.rect('292531', -419 + 23 * i, -231, 12, 126)
            d.shape('FFEBBD/987A65', (-313, -237), (261, -242), (332, -195), (301, -104), (-291, -92))
            d.rect('735549', -277, -201, 571, 18)
            for i in range(5):
                d.rect('745B4F/AD8F69', i * 81 - 201, -174, 69, 43)
            d.line('312834', 34, (235, -214), (323, -162), (383, -37))
            d.line('C39B67', 18, (235, -214), (323, -162), (383, -37))
            for j in range(3):
                x = -268 + 251 * j
                d.line('4D3C39', 32, (0, -166), (x, -62))
                d.line('E5CEAE', 15, (0, -166), (x, -62))
                d.oval('33363F/14151E', x, -56, 94, 80)
                for i in range(20):
                    a = i * tau / 20
                    d.line('7C6D60', 7, (x + 72 * cos(a), -56 + 70 * sin(a)), (x + 92 * cos(a + 0.11), -56 + 80 * sin(a + 0.11)))
                d.oval('B19777/705246', x, -56, 53, 51)
                d.oval('3D3335', x, -56, 38)
                d.oval('DDCAA7/65504A', x, -56, 24)
            d.oval('ABDFFF', 322, -411, 46 + 13 * sin(6 * u), k=3, a=0.86)
        d.oval('301926', 487, 1407, 872, 410, k=3, a=0.81)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_02_d2a49ad78e6c.png', u, 2.02, 5.470000000000001, credit='Nguồn · NASA/JPL-Caltech/ASU/Kevin M')
