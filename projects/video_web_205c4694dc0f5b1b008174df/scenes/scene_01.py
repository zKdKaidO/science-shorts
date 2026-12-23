from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('091524/122f44/081725', 0, 0, 1080, 1920)
        d.oval('186077', 540, 920, 830, 827, k=3, a=0.73)
        for b in range(6):
            d.line('a1e9ed', 2, (0, 750 + 180 * b), (1080, 620 + 180 * b), a=0.055)
        d.shape('b5ffff', (0, 70), (0, 550), (910, 0), (285, 0), a=0.026)
        d.shape('b5ffff', (810, 1920), (1080, 1920), (1080, 1350), a=0.038)
        move = ease(t, 0.48, 0.943)
        q = ease(t, 0.16, 0.32) - ease(t, 0.32, 0.43)
        with d.group(0, 1240):
            d.rect('2c708b/0c243a', 56, 0, 894, 53)
            d.shape('75b7ca/3185a2', (56, 0), (102, -25), (998, -25), (950, 0))
            d.shape('103f56', (950, 0), (998, -25), (998, 24), (950, 53))
            d.line('c8fbff', 5, (56, 0), (951, 0))
            for j in range(3):
                d.shape('bffaff', (169 + j * 236, 4), (227 + j * 236, 4), (194 + j * 236, 50), (136 + j * 236, 50), a=0.18)
        for b in range(2):
            x = 244 + 403 * b + 140 * move
            with d.group(x, 1057, s=1.2):
                c = 'ffaf61' if b else '70f2fa'
                d.oval('041529', 0, 149, 198, 27, k=3, a=0.95)
                d.oval('ffbc7b' if b else 'adffff', 0, 0, 152)
                d.oval('bd5724/cb6926/652033' if b else '1e536e/12658a/061e47', 0, 0, 147, k=2)
                d.oval('ff942c' if b else '0dd5e8', 12, 71, 135, 76, k=3, a=0.88)
                d.shape('ffdfa5/da8f56/993e26' if b else '9ff3ff/268fb3/2e6a95', (-137, -20), (-114, -185, 84, -168, 138, -24), (58, -85, -80, 66, -137, -20), a=0.77)
                d.line('ffd395' if b else '8bfffa', 7, (-119, 67), (-56, 162, 32, 137, 91, 104), a=0.84)
                if b:
                    for j in range(27):
                        a = j * 2.4
                        rad = 132 * sqrt((j + 1) / 28)
                        d.oval('fff2cd', rad * cos(a), rad * sin(a), 3 + j % 3, a=0.55)
                else:
                    d.oval('b3ffff', 77, 49, 38, 22, k=3)
                d.oval('ffffff', -67, -79, 32, 16, a=0.83 if b == 0 else 0.47)
                d.oval('ffffff', -38, -103, 10, 8, a=0.9)
                for j in range(2):
                    if j <= b:
                        at = 22 * j - 11 * b
                        d.line('ffffff', 9, (at, -64), (at, 45))
                        d.oval('ffffff', at, 57, 6)
                d.oval(c, 21, 156, 86, 9, k=3, a=0.88)
                if b == 0:
                    d.oval('ffffff', -115 + 213 * ease(t, 0.145, 0.328), -50, 19, 58, k=3, a=q)
                else:
                    d.oval('ffd698', 0, 0, 180, k=3, a=0.41 * (ease(t, 0.25, 0.35) - ease(t, 0.38, 0.56)))
            p = ease(t, 0.601, 0.69)
            d.line('fff4cd', 7, (x - 89, 819), (x + 73, 819), a=p)
            d.shape('fff4cd', (x + 68, 799), (x + 94, 819), (x + 68, 839), a=p)
    if 0.36 < t < 0.6:
        blit(img, text('Nhẵn', BV_XBOLD, 48, (131, 251, 255)), 264, 751)
        blit(img, text('Nhám', BV_XBOLD, 48, (255, 186, 112)), 669, 751)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_01', u, 0.0, 2.1, credit='Nguồn · Saral Shots', fade=0.)
