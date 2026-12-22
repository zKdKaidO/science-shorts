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
    with vector_layer(img) as d:
        d.rect('0B111D/19252F/101521', 0, 0, 1080, 1920)
        d.oval('ECE1BF', 540, 960, 484, 508, k=3, a=0.24)
        d.oval('060912', 777, 927, 14)
        d.line('FAD472', 3, *[(777 + 33 * cos(tau * n / 48), 927 + 33 * sin(tau * n / 48)) for n in range(49)])
        if u > 7.34:
            d.oval('DDDAD8', 540, 960, 173, k=3)
            d.oval('232731', 540, 960, 46)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_01', u, 0.0, 10.366666666666667, credit='Nguồn · NASA/GSFC/Intuitive Machines', fade=0.)
