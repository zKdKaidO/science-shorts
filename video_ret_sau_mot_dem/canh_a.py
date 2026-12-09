"""Hai khung thử 2D và GPU Mesh3D; tất cả hình được vẽ bởi GPU."""
import math
import numpy as np
from core.engine import seg, circle, add_glow, blit
from core.the_chu import ribbon,pop_in
from core.khong_gian import Cam3
from core.luoi_3d import Mesh3D
from thu_vien_3d.hinh_hoc import sphere_mesh,arrow3d


def khung1(img,add,u,D):
    title=ribbon('PHYSICS',58)
    pop_in(img,title,540,430,u,.5,D-.5)
    circle(img,(540,950),250,(.28,.62,.9),3)
    for i in range(6):
        angle=u*.6+i*math.pi/3
        x=540+200*math.cos(angle);y=940+180*math.sin(angle)
        circle(img,(x,y),22,(.96,.65,.33),a=.8)
        add_glow(add,x,y,40,(.1,.24,.4))
    return (0,0)


def khung2(img,add,u,D):
    cam=Cam3(target=(0,0,0),yaw=.5+.12*u,pitch=.3,dist=6,fov=42)
    m=Mesh3D(cam)
    m.draw(sphere_mesh(.8,24),color=(.9,.37,.21),metal=.35)
    m.draw(arrow3d((0,0,0),(0,1.5,0)),color=(.2,.8,.9),glow=.1)
    m.flush(img)
    title=ribbon('3D MODEL',48)
    pop_in(img,title,540,330,u,.3,D-.3)
    return (0,0)
