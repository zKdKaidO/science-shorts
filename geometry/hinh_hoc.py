"""Lưới tam giác cho đồ vật khoa học (gốc từ Vật lý THPT). Đơn vị: mét; tọa độ y hướng lên.

Ví dụ: m=sphere_mesh(1.0,24); Mesh3D(cam).draw(m,color=(.9,.5,.2)).
"""
from dataclasses import dataclass
from functools import lru_cache
import math
import numpy as np


@dataclass
class Mesh:
    vertices: np.ndarray
    normals: np.ndarray
    indices: np.ndarray

    def __post_init__(self):
        self.vertices=np.asarray(self.vertices,dtype=np.float32).reshape(-1,3)
        self.normals=np.asarray(self.normals,dtype=np.float32).reshape(-1,3)
        self.indices=np.asarray(self.indices,dtype=np.uint32).reshape(-1,3)
        if self.vertices.shape!=self.normals.shape:raise ValueError('Vertices/normals không đồng cỡ')
        if self.indices.size and self.indices.max()>=len(self.vertices):raise ValueError('Index ngoài mảng')


def _from_faces(vertices, triangles):
    v=np.asarray(vertices,float).reshape(-1,3);f=np.asarray(triangles,np.uint32).reshape(-1,3)
    n=np.zeros_like(v)
    if len(f):
        norms=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
        for j in range(3):np.add.at(n,f[:,j],norms)
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    return Mesh(v,n,f)


def _merge(items):
    vertices=[];normals=[];tri=[];n=0
    for mesh in items:
        vertices.append(mesh.vertices);normals.append(mesh.normals);tri.append(mesh.indices+n)
        n+=len(mesh.vertices)
    return Mesh(np.concatenate(vertices),np.concatenate(normals),np.concatenate(tri))


@lru_cache(maxsize=128)
def sphere_mesh(r=1.0,n=24):
    """Quả cầu UV radius r; tam giác đúng chiều pháp tuyến."""
    n=max(6,int(n));m=max(4,n//2)
    vertices=[(0.,r,0.)]
    for i in range(1,m):
        th=math.pi*i/m
        for j in range(n):
            p=2*math.pi*j/n
            vertices.append((r*math.sin(th)*math.cos(p),r*math.cos(th),r*math.sin(th)*math.sin(p)))
    vertices.append((0.,-r,0.))
    tris=[]
    for j in range(n):tris.append((0,1+j,1+(j+1)%n))
    for i in range(m-2):
        for j in range(n):
            a=1+i*n+j;b=1+i*n+(j+1)%n;c=a+n;d=b+n
            tris.extend(((a,c,b),(b,c,d)))
    bottom=len(vertices)-1
    for j in range(n):tris.append((bottom,1+(m-2)*n+(j+1)%n,1+(m-2)*n+j))
    # Kiểm pháp tuyến sau khi tạo, đảo toàn bộ nếu đa số hướng vào.
    mesh=_from_faces(vertices,tris)
    tri=mesh.indices
    cent=mesh.vertices[tri].mean(axis=1)
    vec=np.cross(mesh.vertices[tri[:,1]]-mesh.vertices[tri[:,0]],mesh.vertices[tri[:,2]]-mesh.vertices[tri[:,0]])
    if np.sum(vec*cent)<0:tri=tri[:,[0,2,1]];mesh=_from_faces(vertices,tri)
    return mesh


@lru_cache(maxsize=128)
def box_mesh(size=(1.,1.,1.),bevel=0.0):
    """Hộp; bevel>0 nội suy góc tròn bằng lưới bề mặt có nhiều điểm."""
    sx,sy,sz=[float(x) for x in size];b=max(0.,min(float(bevel), min(sx,sy,sz)*.45))
    h=np.array([sx,sy,sz])/2
    resolution=2 if b==0 else 8
    points=[];normals=[];tris=[]
    for axis in range(3):
        other=[i for i in range(3) if i!=axis]
        for sign in (-1.,1.):
            base=len(points)
            for j in range(resolution+1):
                for i in range(resolution+1):
                    p=np.zeros(3);p[axis]=h[axis]*sign
                    p[other[0]]=-h[other[0]]+2*h[other[0]]*i/resolution
                    p[other[1]]=-h[other[1]]+2*h[other[1]]*j/resolution
                    if b:
                        q=np.clip(p,-h+b,h-b)
                        o=p-q;length=np.linalg.norm(o)
                        p=q+o/max(1e-12,length)*b
                        normal=o/max(length,1e-12)
                    else:
                        normal=np.zeros(3);normal[axis]=sign
                    points.append(p);normals.append(normal)
            for j in range(resolution):
                for i in range(resolution):
                    a=base+j*(resolution+1)+i;c=a+(resolution+1)
                    tri=((a,a+1,c),(a+1,c+1,c))
                    # điều chỉnh winding bằng mặt ngoài
                    for t in tri:
                        normal=np.cross(np.asarray(points[t[1]])-points[t[0]],np.asarray(points[t[2]])-points[t[0]])
                        if normal[axis]*sign<0:t=(t[0],t[2],t[1])
                        tris.append(t)
    return Mesh(points,normals,tris)


@lru_cache(maxsize=128)
def cylinder_mesh(r=1.,h=1.,n=32,caps=True):
    """Trụ dọc y, có/không hai nắp."""
    n=max(8,int(n));angles=np.arange(n)*2*math.pi/n
    pts=[];norm=[];tri=[]
    for yy in (-h/2,h/2):
        for th in angles:
            c,s=math.cos(th),math.sin(th)
            pts.append((r*c,yy,r*s));norm.append((c,0.,s))
    for i in range(n):
        j=(i+1)%n
        tri.extend(((i,j,n+i),(j,n+j,n+i)))
    if caps:
        for yy,nr,rev in ((-h/2,-1.,True),(h/2,1.,False)):
            center=len(pts);pts.append((0,yy,0));norm.append((0,nr,0))
            base=len(pts)
            for th in angles:
                pts.append((r*math.cos(th),yy,r*math.sin(th)));norm.append((0,nr,0))
            for i in range(n):
                j=(i+1)%n
                tri.append((center,base+i,base+j) if rev else (center,base+j,base+i))
    mesh=Mesh(pts,norm,tri)
    return mesh


@lru_cache(maxsize=64)
def loft(stations,n=24,fine=1,p=2.0):
    """Nối mặt cắt elip/siêu elip theo x. stations: (x,cy,cz,ry,rz)."""
    s=np.asarray(stations,float).reshape(-1,5)
    if len(s)<2:raise ValueError('loft cần >= 2 tiết diện')
    n=max(8,int(n));fine=max(1,int(fine))
    # nội suy thêm tiết diện dọc trục, tránh chi tiết cắt xấu
    axes=np.linspace(0,len(s)-1,(len(s)-1)*fine+1)
    st=np.column_stack([np.interp(axes,np.arange(len(s)),s[:,j]) for j in range(5)])
    theta=np.arange(n)*2*math.pi/n
    c=np.sign(np.cos(theta))*np.abs(np.cos(theta))**(2.0/max(0.5,p))
    z=np.sign(np.sin(theta))*np.abs(np.sin(theta))**(2.0/max(0.5,p))
    vertices=np.stack((np.broadcast_to(st[:,0,None],(len(st),n)),
             st[:,1,None]+st[:,3,None]*c,st[:,2,None]+st[:,4,None]*z),axis=-1).reshape(-1,3)
    faces=[]
    for i in range(len(st)-1):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n;d=a+n;e=b+n
            faces.extend(((a,b,d),(b,e,d)))
    # Pháp tuyến ngoài theo vector từ trục x của mỗi mặt cắt.
    m=_from_faces(vertices,faces)
    centers=np.repeat(st[:,1:3],n,axis=0)
    radial=np.column_stack((np.zeros(len(vertices)),vertices[:,1]-centers[:,0],vertices[:,2]-centers[:,1]))
    if np.sum(m.normals*radial)<0:
        faces=np.asarray(faces)[:,[0,2,1]]
        m=_from_faces(vertices,faces)
    return m


@lru_cache(maxsize=128)
def lathe(profile_pts,n=32):
    """Quay các điểm (radius,y) xung quanh trục y; thích hợp kính, ống, trục máy."""
    profile=np.asarray(profile_pts,float).reshape(-1,2)
    if len(profile)<2:raise ValueError('lathe cần ít nhất 2 điểm')
    theta=np.arange(n)*2*math.pi/n
    vertices=[];faces=[]
    for rad,y in profile:
        for t in theta:vertices.append((rad*math.cos(t),y,rad*math.sin(t)))
    for k in range(len(profile)-1):
        for j in range(n):
            a=k*n+j;b=k*n+(j+1)%n;c=a+n;d=b+n
            faces.extend(((a,b,c),(b,d,c)))
    m=_from_faces(vertices,faces)
    centers=np.asarray(vertices)
    if np.sum(m.normals[:,[0,2]]*centers[:,[0,2]])<0:
        m=_from_faces(vertices,np.asarray(faces)[:,[0,2,1]])
    return m


def _safe_normal(t):
    ref=np.array([0.,1.,0.]) if abs(t[1])<.95 else np.array([1.,0.,0.])
    v=np.cross(t,ref)
    return v/max(1e-10,np.linalg.norm(v))


def tube_along(points,r=.04,n=10,closed=False):
    """Ống tròn chạy theo đường cong, dùng khung song song để hạn chế xoắn."""
    pts=np.asarray(points,float).reshape(-1,3)
    if len(pts)<2:raise ValueError('tube_along cần >=2 điểm')
    n=max(6,int(n));M=len(pts)
    if closed:pts=np.vstack([pts,pts[0]]);M=len(pts)
    t=np.zeros_like(pts);t[1:-1]=pts[2:]-pts[:-2];t[0]=pts[1]-pts[0];t[-1]=pts[-1]-pts[-2]
    t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-10)
    N=np.zeros_like(pts);N[0]=_safe_normal(t[0])
    for i in range(1,M):
        temp=N[i-1]-t[i]*np.dot(N[i-1],t[i])
        norm=np.linalg.norm(temp)
        N[i]=temp/norm if norm>1e-6 else _safe_normal(t[i])
    B=np.cross(t,N)
    theta=np.arange(n)*2*math.pi/n
    rad=np.asarray(r)
    if rad.ndim==0:rad=np.full(M,float(rad))
    verts=pts[:,None,:]+rad[:,None,None]*(np.cos(theta)[None,:,None]*N[:,None,:]+
               np.sin(theta)[None,:,None]*B[:,None,:])
    normals=(verts-pts[:,None,:]) / np.maximum(rad[:,None,None],1e-10)
    faces=[]
    for i in range(M-1):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n;c=a+n;d=b+n
            faces.extend(((a,b,c),(b,d,c)))
    return Mesh(verts.reshape(-1,3),normals.reshape(-1,3),faces)


@lru_cache(maxsize=128)
def helix_tube(R=.5,r=.035,turns=8,length=3.0,n=10):
    """Lò xo co giãn đều theo chiều dài trục y."""
    pts_num=max(24,int(turns*24))
    theta=np.linspace(0,2*math.pi*turns,pts_num)
    pts=np.column_stack((R*np.cos(theta),np.linspace(-length/2,length/2,pts_num),R*np.sin(theta)))
    return tube_along(pts,r,n)


def arrow3d(p0,p1,r_shaft=.04,head_len=.25,head_r=.12):
    """Mũi tên 3D gồm ống và chóp; chỉ tạo dữ liệu hình học, GPU tô màu."""
    a=np.asarray(p0,float);b=np.asarray(p1,float);v=b-a
    length=np.linalg.norm(v)
    if length<1e-8:return sphere_mesh(0.0001,8)
    head=min(head_len,length*.35)
    p=b-v/length*head
    shaft=tube_along((a,p),r_shaft,12)
    tangent=v/length;N=_safe_normal(tangent);B=np.cross(tangent,N)
    ring=np.array([p+head_r*(N*math.cos(t)+B*math.sin(t)) for t in np.arange(16)*2*math.pi/16])
    vertices=np.vstack((ring,b))
    tip=len(ring)
    faces=[(i,(i+1)%16,tip) for i in range(16)]
    cone=_from_faces(vertices,faces)
    return _merge((shaft,cone))


def contact_shadow(center,radius,softness=.35):
    """Mặt phẳng elip tối dưới vật, dùng alpha thấp khi vẽ Mesh3D."""
    center=np.asarray(center,float);r=float(radius)
    th=np.arange(48)*2*math.pi/48
    v=np.vstack((center,center+np.column_stack((r*np.cos(th),np.zeros(48),r*softness*np.sin(th)))))
    faces=np.array([(0,i+1,((i+1)%48)+1) for i in range(48)])
    return Mesh(v,np.tile([0,1,0],(len(v),1)),faces)


def field_lines_mesh(lines,r=.012):
    """Gộp nhiều đường sức thành 1 mesh GPU."""
    meshes=[tube_along(line,r,8) for line in lines if len(line)>=2]
    return _merge(meshes) if meshes else Mesh(np.empty((0,3)),np.empty((0,3)),np.empty((0,3),np.uint32))


def text_billboard(img_pil,pos3d,cam,layer=None,alpha=1.0):
    """Chiếu chữ PIL lên điểm 3D, chữ luôn quay về camera. Trả (x,y) nếu layer=None."""
    x,y,z=cam.p(pos3d)
    if z<=0:return None
    if layer is not None:
        from core.engine import blit
        blit(layer,img_pil,x,y,alpha)
    return (x,y)


def R_axis(axis, t):
    """Quay góc t quanh trục bất kỳ (Rodrigues)."""
    a = np.asarray(axis, float)
    length = np.linalg.norm(a)
    if not np.isfinite(length) or length == 0:
        raise ValueError("Trục phải hữu hạn và khác 0")
    a = a / length
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    R3 = np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
    m = np.eye(4, dtype=np.float32)
    m[:3, :3] = R3
    return m


def align_y(axis):
    """Ma trận quay đưa trục y của lưới về hướng axis."""
    a = np.asarray(axis, float)
    length = np.linalg.norm(a)
    if not np.isfinite(length) or length == 0:
        raise ValueError("Trục phải hữu hạn và khác 0")
    a = a / length
    y = np.array([0.0, 1.0, 0.0])
    v = np.cross(y, a)
    s = np.linalg.norm(v)
    if s < 1e-8:
        return np.eye(4, dtype=np.float32) if a[1] > 0 else R_axis((1, 0, 0), math.pi)
    return R_axis(v, math.atan2(s, float(np.dot(y, a))))


def arc_mesh(R=0.6, a0=0.0, a1=4.4, r=0.035):
    """Cung tròn trong mặt phẳng xz (quanh trục y) có đầu mũi tên ở a1."""
    th = np.linspace(a0, a1, 48)
    P = np.c_[R * np.cos(th), np.zeros_like(th), R * np.sin(th)]
    tube = tube_along(P, r, 10)
    end = P[-1]
    tg = np.array([-math.sin(a1), 0, math.cos(a1)])
    cone = lathe(((r * 3.2, 0.0), (0.0, r * 7)), 18)
    M = align_y(tg)[:3, :3]
    cone = Mesh((cone.vertices @ M.T + end).astype(np.float32), (cone.normals @ M.T).astype(np.float32),
                cone.indices)
    return _merge([tube, cone])


def _star_hash(i, k=0):
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


def stars_mesh(n=420, R=70.0):
    parts = []
    for i in range(n):
        th = 2 * math.pi * _star_hash(i, 1)
        ph = math.acos(2 * _star_hash(i, 2) - 1)
        p = np.array([math.sin(ph) * math.cos(th), math.cos(ph), math.sin(ph) * math.sin(th)]) * R
        r = 0.05 + 0.09 * _star_hash(i, 3) ** 3
        b = sphere_mesh(r, 6)
        parts.append(Mesh((b.vertices + p).astype(np.float32), b.normals, b.indices))
    return _merge(parts)


def thien_ha_xoan(n=1700, tay=2, seed=3, xoan=3.4):
    """Hạt của một thiên hà xoắn bán kính 1 trong mặt phẳng xz. Trả (P, cỡ, màu)."""
    r_ = np.random.RandomState(seed)
    nb = n // 5
    r = np.concatenate([np.abs(r_.normal(0, 0.11, nb)), 0.10 + 0.9 * r_.rand(n - nb) ** 0.85])
    nhanh = r_.randint(0, tay, n) * 2 * math.pi / tay
    th = nhanh + xoan * np.log(r + 0.12) + r_.normal(0, 0.24, n) * (1.1 - 0.5 * r)
    th[:nb] = r_.rand(nb) * 2 * math.pi
    y = r_.normal(0, 0.016, n)
    y[:nb] = r_.normal(0, 0.05, nb)
    P = np.stack([r * np.cos(th), y, r * np.sin(th)], 1)
    k = np.clip(r * 1.6, 0, 1)[:, None]
    mau = (1 - k) * np.array([1.0, 0.78, 0.50]) + k * np.array([0.50, 0.68, 1.0])
    hong = r_.rand(n) < 0.05
    mau[hong] = (1.0, 0.45, 0.55)
    co = 0.020 + 0.030 * r_.rand(n) ** 3
    sang = (0.10 + 0.22 * r_.rand(n) ** 2)[:, None]
    return P, co, mau * sang
