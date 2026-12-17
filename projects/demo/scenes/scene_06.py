from .common import setup, translation
import math
from geometry.hinh_hoc import sphere_mesh, box_mesh, helix_tube

def khung6(img,add,u,D):
    m=setup(img,u,'MAGNETIC INDUCTION')
    z=math.cos(2*u)*1.2
    m.draw(box_mesh((.6,.9,.6),.04),xform=translation((0,z,0)),color=(.9,.27,.3))
    m.draw(helix_tube(1.15,.035,9,3.,12),color=(.85,.58,.27),metal=.6)
    m.draw(sphere_mesh(.17),xform=translation((2,0,0)),color=(.92,.9,.65),glow=.2+.2*abs(math.sin(2*u)))
    m.flush(img);return (0,0)
