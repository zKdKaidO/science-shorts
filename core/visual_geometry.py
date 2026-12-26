"""General geometry adapted from Visual Labs 02 and 03."""
from functools import lru_cache
from math import isfinite, sqrt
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

# Every curved segment has the same 22 sample positions. Keep de Casteljau's
# operation order so animated edges land on exactly the same subpixels.
_T = np.linspace(0, 1, 23)[1:, None]

@lru_cache(512)
def _path(nodes):
    if not nodes or len(nodes[0])!=2 or any(len(q) not in (2,4,6) or not all(map(isfinite, q)) for q in nodes):
        raise ValueError("Expected xy, then xy or quadratic/cubic controls")
    curves = sum(len(q) > 2 for q in nodes)
    if not curves:
        return np.array(nodes, float)
    pts = np.empty((len(nodes) + 21 * curves, 2), float)
    pts[0] = nodes[0]
    pos = 1
    for q in nodes[1:]:
        if len(q) == 2:
            pts[pos] = q
            pos += 1
            continue
        controls = np.asarray(q, float).reshape(-1, 2)
        a = pts[pos-1] + (controls[0] - pts[pos-1]) * _T
        b = controls[0] + (controls[1] - controls[0]) * _T
        if len(q) == 6:
            c = controls[1] + (controls[2] - controls[1]) * _T
            a, b = a + (b-a)*_T, b + (c-b)*_T
        pts[pos:pos+22] = a + (b-a)*_T
        pos += 22
    return pts

def fill(nodes):
    return _fill(tuple(map(tuple,nodes))).copy()

@lru_cache(256)
def _fill(nodes):
    # Even-odd scan conversion to trapezoids at vertex heights, cached per outline.
    p=_path(nodes)
    if len(p)<3: raise ValueError("Need three points")
    a,b=p,np.roll(p,-1,axis=0)
    h=np.unique(a[:,1])
    ys=(h[1:]+h[:-1])*.5
    rows,edges=np.where((a[:,1]>ys[:,None])!=(b[:,1]>ys[:,None]))
    x,y=a[edges].T
    m=(b[edges,0]-x)/(b[edges,1]-y)
    order=np.lexsort((x+(ys[rows]-y)*m,rows))
    # Write both edge endpoints into the final two triangles per trapezoid.
    lo, hi = h[rows], h[rows+1]
    corners = np.empty((len(rows), 2, 2))
    corners[:,0,0] = x+(lo-y)*m
    corners[:,0,1] = lo
    corners[:,1,0] = x+(hi-y)*m
    corners[:,1,1] = hi
    return corners[order].reshape(-1,4,2)[:,[0,2,1,2,3,1]].reshape(-1,2)


def _segment(start, end, width):
    """Two-point scalar-width case of strip(), including its zero-length rule."""
    x, y = map(float, start)
    u, v = map(float, end)
    w = float(width)
    if w < 0 or not all(map(isfinite, (x, y, u, v, w))):
        raise ValueError("Need finite xy points and nonnegative widths")
    dx, dy = 2*(u-x), 2*(v-y)
    norm = max(1e-7, sqrt(dx*dx + dy*dy))
    nx, ny = -dy*w*.5/norm, dx*w*.5/norm
    a, b = (x-nx,y-ny), (x+nx,y+ny)
    c, d = (u-nx,v-ny), (u+nx,v+ny)
    return np.array((a,b,c,b,d,c))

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

