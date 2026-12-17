from .common import setup, translation, rotate_z
import math
from geometry.hinh_hoc import box_mesh, helix_tube, arrow3d
from geometry import vat_ly as phys

def khung1(img,add,u,D):
    m=setup(img,u,'SPRING OSCILLATOR',target=(-1.0,0,0),dist=12.)
    x,v,a,*_=phys.con_lac_lo_xo(10,1,1,0,u)
    m.draw(box_mesh((.9,.9,.9),.08),xform=translation((x,.1,0)),color=(.82,.52,.25),metal=.2)
    m.draw(helix_tube(.3,.035,8,float(x+2.9),10),xform=translation(((x-2.9)/2,0,0))@rotate_z(math.pi/2),
           color=(.48,.76,.92),metal=.5)
    m.draw(arrow3d((x,1.,0),(x-a*.07,1.,0)),color=(1,.35,.23))
    m.flush(img)
    return (0,0)
