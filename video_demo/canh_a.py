"""Video demo: sáu thí nghiệm minh hoạ để kiểm tra renderer GPU."""
import math
import numpy as np
from core.engine import circle,line,add_glow
from core.the_chu import ribbon,pop_in
from core.khong_gian import Cam3
from core.luoi_3d import Mesh3D
from thu_vien_3d.hinh_hoc import (sphere_mesh,box_mesh,helix_tube,arrow3d,tube_along,
                                  lathe,field_lines_mesh)
from thu_vien_3d import vat_ly as phys


def setup(img,u,label,target=(0,0,0),dist=9.):
    cam=Cam3(target=target,yaw=.30+.018*u,pitch=.22,dist=dist,fov=43)
    mesh=Mesh3D(cam)
    pop_in(img,ribbon(label,43),540,308,u,.25,5.75)
    return mesh


def khung1(img,add,u,D):
    m=setup(img,u,'SPRING OSCILLATOR',target=(-1.0,0,0),dist=12.)
    x,v,a,*_=phys.con_lac_lo_xo(10,1,1,0,u)
    m.draw(box_mesh((.9,.9,.9),.08),xform=translation((x,.1,0)),color=(.82,.52,.25),metal=.2)
    m.draw(helix_tube(.3,.035,8,float(x+2.9),10),xform=translation(((x-2.9)/2,0,0))@rotate_z(math.pi/2),
           color=(.48,.76,.92),metal=.5)
    m.draw(arrow3d((x,1.,0),(x-a*.07,1.,0)),color=(1,.35,.23))
    m.flush(img)
    return (0,0)


def khung2(img,add,u,D):
    m=setup(img,u,'PROJECTILE')
    t=u*.46;pos,vel=phys.nem_xien(8,48,t=t)
    x=float(pos[0])*.2-2.;y=float(pos[1])*.2-1.5
    m.draw(sphere_mesh(.23),xform=translation((x,y,0)),color=(.95,.58,.33),metal=.25)
    m.draw(arrow3d((x,y,0),(x+.10*vel[0],y+.10*vel[1],0)),color=(.28,.77,1))
    points=np.array([phys.nem_xien(8,48,t=ti)[0] for ti in np.linspace(0,1.25,50)])
    m.draw(tube_along(np.column_stack((points[:,0]*.2-2,points[:,1]*.2-1.5,np.zeros(50))),.015),color=(.45,.5,.7))
    m.flush(img);return (0,0)


def khung3(img,add,u,D):
    m=setup(img,u,'ELECTRIC FIELD')
    a=np.array([[-1.1,0],[1.1,0]])
    for x,c in [(-1.1,(.95,.4,.23)),(1.1,(.25,.6,.96))]:
        m.draw(sphere_mesh(.28),xform=translation((x,0,0)),color=c)
    lines=phys.duong_suc_dien([1e-9,-1e-9],a,so_duong=10,buoc=.04,bounds=4.,steps=190)
    m.draw(field_lines_mesh([np.column_stack((ln[:,0],ln[:,1],np.zeros(len(ln)))) for ln in lines],.009),
           color=(.4,.78,1.),glow=.14)
    m.flush(img);return (0,0)


def khung4(img,add,u,D):
    m=setup(img,u,'CONVERGING LENS')
    profile=((0.,-.9),(.13,-.75),(.22,-.25),(.25,0),(.22,.25),(.13,.75),(0.,.9))
    m.draw(lathe(profile,32),color=(.36,.74,.95),alpha=.39,metal=.4)
    m.draw(arrow3d((-2.6,-.5,0),(-2.6,.6,0)),color=(.9,.63,.34))
    for yy in (-.25,0,.25):
        pts=[(-3,yy,0),(0,yy,0),(2.,0,0)]
        m.draw(tube_along(pts,.024),color=(.96,.82,.4),glow=.5)
    m.flush(img);return (0,0)


def khung5(img,add,u,D):
    m=setup(img,u,'IDEAL GAS')
    m.draw(box_mesh((4,2.8,2.6)),color=(.35,.6,.8),alpha=.16)
    p,v=phys.mo_phong_phan_tu(120,300+200*u/6.,(3.8,2.5,2.3),u*.3,seed=55)
    for particle in p:
        m.draw(sphere_mesh(.055,8),xform=translation((particle[0]-1.9,particle[1]-1.25,particle[2]-1.15)),
               color=(.95,.58,.3))
    m.flush(img);return (0,0)


def khung6(img,add,u,D):
    m=setup(img,u,'MAGNETIC INDUCTION')
    z=math.cos(2*u)*1.2
    m.draw(box_mesh((.6,.9,.6),.04),xform=translation((0,z,0)),color=(.9,.27,.3))
    m.draw(helix_tube(1.15,.035,9,3.,12),color=(.85,.58,.27),metal=.6)
    m.draw(sphere_mesh(.17),xform=translation((2,0,0)),color=(.92,.9,.65),glow=.2+.2*abs(math.sin(2*u)))
    m.flush(img);return (0,0)


def translation(v):
    m=np.eye(4,dtype=np.float32)
    m[:3,3]=v
    return m


def rotate_z(theta):
    c,s=math.cos(theta),math.sin(theta)
    m=np.eye(4,dtype=np.float32)
    m[:2,:2]=((c,-s),(s,c))
    return m
