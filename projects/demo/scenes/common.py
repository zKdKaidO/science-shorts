import math
import numpy as np
from core.the_chu import ribbon, pop_in
from core.khong_gian import Cam3
from core.luoi_3d import Mesh3D

def setup(img,u,label,target=(0,0,0),dist=9.):
    cam=Cam3(target=target,yaw=.30+.018*u,pitch=.22,dist=dist,fov=43)
    mesh=Mesh3D(cam)
    pop_in(img,ribbon(label,43),540,308,u,.25,5.75)
    return mesh


def translation(v):
    m=np.eye(4,dtype=np.float32)
    m[:3,3]=v
    return m


def rotate_z(theta):
    c,s=math.cos(theta),math.sin(theta)
    m=np.eye(4,dtype=np.float32)
    m[:2,:2]=((c,-s),(s,c))
    return m
