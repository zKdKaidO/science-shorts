from math import cos, sin
from core import design_tokens as tk
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.visual import Mesh3D, lighting, look_at
from geometry.hinh_hoc import sphere_mesh, arrow3d

def khung2(img, add, u, D):
    # Mesh3D xử lý depth. Ảnh và chữ vẽ lên trên bằng blit trong img.
    yaw = .5 + .12*u
    camera = look_at((6*sin(yaw), 1.8, 6*cos(yaw)), (0, -.27, 0), fov=46)
    mesh = Mesh3D(camera)
    with lighting(mesh, "studio"):
        mesh.draw(sphere_mesh(.8, 48), color=tuple(c/255 for c in tk.ACCENT), metal=.35)
        mesh.draw(arrow3d((0, .8, 0), (0, 1.24, 0)), color=tuple(c/255 for c in tk.COOL), glow=.1)
    mesh.flush(img)
    blit(img, text("Mô hình 3D", BV_XBOLD, 72, tk.INK), 540, 318)
