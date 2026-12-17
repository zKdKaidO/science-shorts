"""General geometry adapted from Visual Labs 02 and 03."""
from functools import lru_cache
import numpy as np
from .ve_tay.phac import _catmull


def spline(points,n=8):
    p=np.asarray(points,float)
    if p.ndim!=2 or p.shape[1]!=2 or len(p)<2 or type(n)!=int or n<2 or not np.isfinite(p).all():
        raise ValueError("Invalid spline")
    return _catmull(np.vstack([p[0],p,p[-1]]),n)

def bezier(controls,t):
    controls=np.asarray(controls,float)
    t=np.asarray(t,float)
    if controls.ndim!=2 or len(controls)<2 or not np.isfinite(controls).all() or not np.isfinite(t).all():
        raise ValueError("Expected finite controls and parameter")
    pts=list(controls)
    while len(pts)>1:
        pts=[a+(b-a)*t[...,None] for a,b in zip(pts,pts[1:])]
    return pts[0]

def grid(nx,ny):
    if any(type(i)!=int or i<1 for i in (nx,ny)) or nx*ny>2000000:
        raise ValueError("Invalid grid dimensions")
    u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1))
    i=np.arange(u.size).reshape(u.shape)[:-1,:-1].flatten()[:,None]
    return u,v,(i+[0,1,nx+1,1,nx+2,nx+1]).astype('u4')

def ribbon(left,right,bend=0,size=(96,48)):
    u,v,idx=grid(*size)
    a,b=bezier(left,u),bezier(right,u)
    if a.shape!=b.shape or a.shape[-1]!=3 or not np.isfinite(bend):
        raise ValueError("Expected xyz rails and finite bend")
    pts=a+(b-a)*v[...,None]
    pts[...,0]+=bend*u**2*np.sin(v*np.pi)
    return np.dstack([pts,u,v]),idx

def loft(profile,solid):
    u,v,idx=grid(192,112)
    upper,lower,width=profile(u)
    if any(np.shape(x)!=u.shape or not np.isfinite(x).all() for x in (upper,lower,width)):
        raise ValueError("Expected three finite profile grids")
    angle=(v-.5)*np.pi*(2 if solid else 1)
    y=(upper+lower)/2+(upper-lower)*.5*np.sin(angle)
    z=width*np.cos(angle) if solid else u*0
    return np.dstack([u,y,z,u,np.sin(angle)]),idx

def path(nodes):
    return _path(tuple(map(tuple,nodes))).copy()

@lru_cache(512)
def _path(nodes):
    if not nodes or len(nodes[0])!=2 or any(len(q) not in (2,4,6) or not np.isfinite(q).all() for q in nodes):
        raise ValueError("Expected xy, then xy or quadratic/cubic controls")
    pts=[nodes[0]]
    for q in nodes[1:]:
        if len(q)==2: pts.append(q)
        else: pts.extend(bezier([pts[-1],*np.reshape(q,(-1,2))],np.linspace(0,1,23)[1:]))
    return np.array(pts,float)

def fill(nodes):
    return _fill(tuple(map(tuple,nodes))).copy()

@lru_cache(256)
def _fill(nodes):
    # Even-odd scan conversion to trapezoids at vertex heights, cached per outline.
    p=path(nodes)
    if len(p)<3: raise ValueError("Need three points")
    a,b=p,np.roll(p,-1,axis=0)
    h=np.unique(a[:,1])
    ys=(h[1:]+h[:-1])*.5
    rows,edges=np.where((a[:,1]>ys[:,None])!=(b[:,1]>ys[:,None]))
    x,y=a[edges].T
    m=(b[edges,0]-x)/(b[edges,1]-y)
    order=np.lexsort((x+(ys[rows]-y)*m,rows))
    def at(d):
        yy=h[rows+d]
        return np.stack([x+(yy-y)*m,yy],1)[order].reshape(-1,2,2)
    return np.concatenate([at(0),at(1)],1)[:,[0,1,2,1,3,2]].reshape(-1,2)

def strip(p,width):
    p=np.asarray(p,float)
    w=np.asarray(width,float)
    if p.ndim!=2 or p.shape[1]!=2 or len(p)<2 or w.size not in (1,len(p)) or not np.isfinite(p).all() or not np.isfinite(w).all() or np.any(w<0):
        raise ValueError("Need finite xy points and nonnegative widths")
    v=np.diff(p,axis=0)
    u=np.vstack([v[0],v])+np.vstack([v,v[-1]])
    w=np.array(width).reshape(-1,1)
    n=u[:,::-1]*[-1,1]*w*.5/np.maximum(1e-7,np.linalg.norm(u,axis=1)[:,None])
    s=np.stack([p-n,p+n],1)
    return np.concatenate([s[:-1],s[1:]],1)[:,[0,1,2,1,3,2]].reshape(-1,2)

