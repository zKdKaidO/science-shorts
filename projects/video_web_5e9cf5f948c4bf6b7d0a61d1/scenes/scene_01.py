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
        d.rect('142434/1B1922', 0, 0, 1080, 1920)
        d.oval('F53E28', 496 + 170 * sin(u * 3), 834 + 84 * cos(u * 2), 19, k=3)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/production/local/clip_taters_review', u, 0.0, 7.883333333333334, credit='Nguồn · NASA/JPL-Caltech', fade=0.)
