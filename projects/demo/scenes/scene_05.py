from .common import setup, translation
from geometry.hinh_hoc import sphere_mesh, box_mesh
from geometry import vat_ly as phys

def khung5(img,add,u,D):
    m=setup(img,u,'IDEAL GAS')
    m.draw(box_mesh((4,2.8,2.6)),color=(.35,.6,.8),alpha=.16)
    p,v=phys.mo_phong_phan_tu(120,300+200*u/6.,(3.8,2.5,2.3),u*.3,seed=55)
    for particle in p:
        m.draw(sphere_mesh(.055,8),xform=translation((particle[0]-1.9,particle[1]-1.25,particle[2]-1.15)),
               color=(.95,.58,.3))
    m.flush(img);return (0,0)
