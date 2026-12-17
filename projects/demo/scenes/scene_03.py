from .common import setup, translation
import numpy as np
from geometry.hinh_hoc import sphere_mesh, field_lines_mesh
from geometry import vat_ly as phys

def khung3(img,add,u,D):
    m=setup(img,u,'ELECTRIC FIELD')
    a=np.array([[-1.1,0],[1.1,0]])
    for x,c in [(-1.1,(.95,.4,.23)),(1.1,(.25,.6,.96))]:
        m.draw(sphere_mesh(.28),xform=translation((x,0,0)),color=c)
    lines=phys.duong_suc_dien([1e-9,-1e-9],a,so_duong=10,buoc=.04,bounds=4.,steps=190)
    m.draw(field_lines_mesh([np.column_stack((ln[:,0],ln[:,1],np.zeros(len(ln)))) for ln in lines],.009),
           color=(.4,.78,1.),glow=.14)
    m.flush(img);return (0,0)
