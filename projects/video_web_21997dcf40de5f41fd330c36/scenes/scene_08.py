from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    r = ease(u, 10.3, 11.73)
    zoom = ease(u, 13, 17.86)
    busy = ease(u, 8.47, 10.2)
    y = 881 - 221 * r
    with vector_layer(img) as d:
        d.rect('081827/101F33/081422', 0, 0, 1080, 1920)
        d.oval('177391', 645, 770, 780, 940, a=0.23, k=3)
        for j in range(17):
            d.line('5893BA', 1, (0, 80 + j * 110), (1080, 80 + j * 110), a=0.09)
            d.line('5893BA', 1, (j * 110 - 10, 0), (j * 110 - 10, 1920), a=0.08)
        d.oval('338DB9', 620, 830, 794, 540, k=3, a=0.29)
        with d.group(585, 690, s=1 + 0.31 * zoom, anchor=(585, 690)):
            d.rect('183854/0C2441', 135, y - 273, 810, 865)
            d.rect('0879A4/135877/13324A', 135, y, 810, 592)
            d.oval('8DE8EA', 519, y + 526, 369, 60, k=3, a=0.24)
            d.oval('031A2E', 446, y + 536, 233, 18, k=3, a=0.57)
            d.shape('E2E8E9/F9FBFF', (291, y - 56), (352, y - 89), (682, y - 89), (621, y - 56))
            d.shape('B4CBD5/81ADC5', (621, y - 56), (682, y - 89), (682, y + 472), (621, y + 504))
            d.rect('FDFFFA/EBF0F2/B8D0DA', 291, y - 56, 330, 560, k=1)
            d.rect('1D91B9/075075', 291, y, 390, 505, a=0.48)
            for a in range(9):
                d.line('E1F6FA', 2, (291, y + 56 * a), (621, y + 56 * a), a=0.4 * (1 - busy))
            d.line('9FEAF7', 6, (135, y), (945, y))
            for n in range(7):
                xx = 714 + n * 33 % 136
                d.line('C0FAFD', 2, (xx, y + n * 13 + 9), (xx + 55, y + n * 13 + 5 * sin(n + u * 2)), a=0.51)
            d.line('B6E5F4', 8, (134, y - 283), (134, y + 592), (947, y + 592), (947, y - 283))
            d.rect('8593A3/697784/505F72', 248, y + 528 * (1 - busy), 449, 631, k=1)
            d.line('C9D0D8', 4, (248, y + 528 * (1 - busy)), (697, y + 528 * (1 - busy)))
            d.line('172736', 3, (248, y + 528 * (1 - busy) + 5), (697, y + 528 * (1 - busy) + 5))
            d.shape('E8F8FF', (157, y - 250), (192, y - 250), (170, y + 586), (151, y + 586), a=0.1)
            d.shape('E8F8FF', (880, y - 250), (915, y - 250), (913, y + 579), (876, y + 583), a=0.06)
            if u > 14.8:
                v = ease(u, 14.8, 16.4)
                d.line('FFD985', 6, (291, y - 56), (291 + 332 * v, y - 56))
            if u > 17.18:
                w = ease(u, 17.18, 19.21)
                d.line('A1FFED', 7, (701, y), (701 + 161 * w, y))
                d.oval('70FFF6', 787, y, 104, 38, k=3, a=0.47 * w)
                d.line('F9D88B', 4, (620, y - 56), (741, y - 56), a=w)
                d.line('F9D88B', 4, (721, y - 56), (721, y), a=w)
                d.line('FFCA70', 4, (713, y - 48), (721, y - 56), (729, y - 48), a=w)
                d.line('FFCA70', 4, (713, y - 9), (721, y), (729, y - 9), a=w)
                d.line('A0F4FB', 3, (786, y - 8), (811, y - 102), (787, y - 139), a=w)
    if u > 15.58:
        blit(img, text('Mặt trên', BV_XBOLD, 42, (255, 224, 152)), 401, 466)
    if u > 18.73:
        blit(img, text('Mặt nước', BV_XBOLD, 44, (172, 249, 255)), 794, 422)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_08', u, 0.0, 8.366666666666667, credit='Nguồn · NASA SVS / Kel Elkins', fade=0.)
