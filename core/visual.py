"""Opt-in scene primitives. No GL initialization during import or recording."""
from contextlib import contextmanager
from dataclasses import dataclass
from functools import lru_cache
from math import sin,cos,tau
import numpy as np
from .engine import W,H
from .visual_geometry import bezier,path,fill,strip,spline,grid,ribbon,loft,_segment
from .hoat_hinh import seg,smoothstep,tween,lerp
from .timeline import scene_time
from .khong_gian import look_at
from .luoi_3d import Mesh3D
from .anh_sang import BoDen,Den
from .vat_lieu import VatLieu,vat_lieu


def ease(t,a,b):
    return smoothstep(seg(t,a,b))


def cycle(t,period,phase=0):
    if period<=0 or not np.isfinite([t,period,phase]).all():
        raise ValueError("Expected a positive period and finite time")
    return (t/period+phase)%1


def deform(points,t,field):
    p=np.asarray(points,float)
    if p.ndim!=2 or p.shape[1] not in (2,3) or not np.isfinite(t) or not np.isfinite(p).all():
        raise ValueError("Invalid positions or time")
    q=np.asarray(field(p.copy(),t),float)
    if q.shape!=p.shape or not np.isfinite(q).all():
        raise ValueError("Deformation must preserve shape and finite positions")
    return q


@contextmanager
def lighting(mesh,rig,**options):
    old=mesh.den
    try:
        yield mesh.anh_sang(rig,**options)
    finally:
        mesh.den=old


@dataclass(frozen=True,eq=False)
class Surface:
    fragment: str
    vertex: str = ""
    mesh: tuple = None

    def __post_init__(self):
        if bool(self.vertex)!=(self.mesh is not None):
            raise ValueError("Supply both vertex and mesh, or neither")
        if self.mesh is not None:
            p,i=map(np.asarray,self.mesh)
            if (p.ndim<2 or p.shape[-1]!=5 or not np.isfinite(p).all()
                    or i.dtype.kind not in "iu" or not i.size or i.size%3
                    or i.min()<0 or i.max()>=p.size//5):
                raise ValueError("Invalid xyzuv mesh or triangle indices")
            object.__setattr__(self,"mesh",(p.astype("f4").tobytes(),i.astype("u4").tobytes()))


@dataclass(frozen=True)
class _Draw:
    surface: Surface
    uniforms: dict
    _visual_batch=True


def display_space(img):
    """Select Lab sRGB compositing for a full, opaque visual-only scene."""
    img.visual_neutral=True


def _record(layer,command,data):
    # Layer.put appends solid primitives to the last group. Leave a plain group.
    layer.groups.extend([(command,data),(None,[])])


def surface(layer,resource,**uniforms):
    if not isinstance(resource,Surface) or any(not np.isfinite(v).all() for v in uniforms.values()):
        raise ValueError("Invalid surface or uniforms")
    _record(layer,_Draw(resource,uniforms),np.ones((1,1),"f4"))


@contextmanager
def vector_layer(layer,viewbox=(W,H)):
    pen=Pen(viewbox)
    yield pen
    if pen.batch:
        data=np.concatenate(pen.batch)
        if not np.isfinite(data).all():
            raise ValueError("Non-finite vector geometry")
        _record(layer,_Draw(None,{}),data)

@lru_cache(512)
def color(c):
    return np.array([list(bytes.fromhex(k)) for k in c.split('/')],float)/255

@lru_cache(512)
def _stops(c):
    rgb = color(c)
    if rgb.shape not in ((1,3),(2,3),(3,3)):
        raise ValueError("Expected one to three RRGGBB stops")
    mid = rgb[1] if len(rgb)==3 else (rgb[0]+rgb[-1])*.5
    return np.concatenate((rgb[0], mid, rgb[-1])).astype('f4')

angles=np.linspace(0,tau,81)
disk=np.stack([np.cos(angles),np.sin(angles)],1)
circle=np.stack([disk[:-1]*0,disk[:-1],disk[1:]],1).reshape(-1,2)
box=np.array([[0,0],[1,0],[0,1],[1,0],[0,1],[1,1]])

class Pen:
    def __init__(self,viewbox):
        x,y=viewbox
        if min(x,y)<=0 or not np.isfinite(viewbox).all():
            raise ValueError("Invalid viewbox")
        self.mat=np.diag([W/x,H/y,1.])
        self.batch=[]

    @contextmanager
    def group(self,x=0,y=0,r=0,s=1,sy=None,anchor=(0,0)):
        sy=s if sy is None else sy
        if np.shape(anchor)!=(2,) or not np.isfinite([x,y,r,s,sy,*anchor]).all():
            raise ValueError("Invalid group transform")
        old=self.mat
        self.mat=old@np.array([[s*cos(r),-sy*sin(r),x],[s*sin(r),sy*cos(r),y],[0,0,1]])
        self.mat[:2,2]-=self.mat[:2,:2]@anchor
        try: yield self
        finally: self.mat=old

    def paint(self,p,c,a=1,k=0):
        if not np.isfinite(a) or k not in range(5):
            raise ValueError("Invalid opacity or paint mode")
        p=np.asarray(p,float)
        if a<=0 or len(p)==0:return
        if p.ndim!=2 or p.shape[1]!=2 or len(p)%3:
            raise ValueError("Expected xy triangles")
        data=np.empty((len(p),15),'f4')
        data[:,:2]=p@self.mat[:2,:2].T+self.mat[:2,2]
        data[:,4:13]=_stops(c)
        if '/' in c or k==3:
            data[:,2:4]=(p-p.min(0))/np.maximum(np.ptp(p,axis=0),1e-6)
        else:data[:,2:4]=0
        data[:,13:]=min(a,1),k
        self.batch.append(data)
    def shape(self,c,*pts,a=1,k=0): self.paint(fill(pts),c,a,k)
    def line(self,c,w,*pts,a=1):
        if len(pts)==2 and len(pts[0])==len(pts[1])==2 and np.isscalar(w):
            self.paint(_segment(pts[0],pts[1],w),c,a)
        else:
            self.paint(strip(path(pts),w),c,a)
    def oval(self,c,x,y,rx,ry=None,a=1,k=0):
        self.paint(circle*[rx,rx if ry is None else ry]+[x,y],c,a,k)
    def rect(self,c,x,y,w,h,a=1,k=0): self.paint(box*[w,h]+[x,y],c,a,k)


@lru_cache(96)
def _cached_drawing(fn,args):
    p=Pen((W,H))
    fn(p,*args)
    return np.concatenate(p.batch)

def stamp(d,fn,x,y,s=1,r=0,sy=None,a=1,args=()):
    if a<=0 or s==0:return
    with d.group(x,y,r,s,sy):
        q=_cached_drawing(fn,args).copy()
        m=d.mat.astype('f4')
        x0,y0=q[:,0].copy(),q[:,1].copy()
        for j in range(2):
            q[:,j]=m[j,0]*x0+m[j,1]*y0+m[j,2]
        if a<1:q[:,13]*=a
        d.batch.append(q)

_ring=np.linspace(0,tau,13)
_ring=np.stack([np.cos(_ring),np.sin(_ring)],1)
_dot=np.stack([_ring[1:]*0,_ring[1:],_ring[:-1]],1).reshape(-1,2)
def dots(d,c,x,y,r,a=1,ry=None):
    circles=np.stack(np.broadcast_arrays(x,y),-1).reshape(-1,1,2)
    radii=np.stack(np.broadcast_arrays(r,r if ry is None else ry),-1).reshape(-1,1,2)
    d.paint((circles+_dot*radii).reshape(-1,2),c,a)
