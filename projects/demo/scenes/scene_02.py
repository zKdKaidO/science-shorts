from .common import setup, translation
import numpy as np
from geometry.hinh_hoc import sphere_mesh, arrow3d, tube_along
from geometry import vat_ly as phys

def khung2(img,add,u,D):
    m=setup(img,u,'PROJECTILE')
    t=u*.46;pos,vel=phys.nem_xien(8,48,t=t)
    x=float(pos[0])*.2-2.;y=float(pos[1])*.2-1.5
    m.draw(sphere_mesh(.23),xform=translation((x,y,0)),color=(.95,.58,.33),metal=.25)
    m.draw(arrow3d((x,y,0),(x+.10*vel[0],y+.10*vel[1],0)),color=(.28,.77,1))
    points=np.array([phys.nem_xien(8,48,t=ti)[0] for ti in np.linspace(0,1.25,50)])
    m.draw(tube_along(np.column_stack((points[:,0]*.2-2,points[:,1]*.2-1.5,np.zeros(50))),.015),color=(.45,.5,.7))
    m.flush(img);return (0,0)
