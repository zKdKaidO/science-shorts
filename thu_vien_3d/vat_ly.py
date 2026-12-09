"""Công thức và mô phỏng vật lý THPT. Các đại lượng đầu vào dùng SI, góc nêu rõ độ/radian.

Ví dụ: nem_xien(10,45,t=1) -> (vị trí [x,y], vận tốc [vx,vy]).
"""
from functools import lru_cache
import math
import numpy as np

G=9.8
R_GAS=8.314462618
K_COULOMB=8.9875517923e9


def nem_xien(v0,goc_do,g=G,h0=0,t=0):
    angle=math.radians(goc_do)
    vx=v0*math.cos(angle);vy=v0*math.sin(angle)
    T=np.asarray(t,dtype=float)
    pos=np.stack(np.broadcast_arrays(vx*T,h0+vy*T-.5*g*T*T),axis=-1)
    vel=np.stack(np.broadcast_arrays(np.ones_like(T)*vx,vy-g*T),axis=-1)
    return pos,vel


def thoi_gian_bay(v0,goc_do,g=G,h0=0):
    vy=v0*math.sin(math.radians(goc_do))
    return (vy+math.sqrt(vy*vy+2*g*h0))/g


def tam_xa(v0,goc_do,g=G,h0=0):
    return float(nem_xien(v0,goc_do,g,h0,thoi_gian_bay(v0,goc_do,g,h0))[0][0])


def do_cao_cuc_dai(v0,goc_do,g=G,h0=0):
    vy=v0*math.sin(math.radians(goc_do))
    return h0+max(0.,vy)**2/(2*g)


def roi_tu_do(h0,t,g=G,v0=0):
    t=np.asarray(t,dtype=float)
    return h0-v0*t-.5*g*t*t, -v0-g*t


def chuyen_dong_bien_doi_deu(x0,v0,a,t):
    t=np.asarray(t,dtype=float)
    return x0+v0*t+.5*a*t*t, v0+a*t


def con_lac_don(L,theta0,t,g=G,nho=True):
    """Góc theta0 theo radian. Chế độ lớn giải bằng bảng RK4 có cache, nội suy."""
    if L<=0:raise ValueError('L phải dương')
    t=np.asarray(t,dtype=float)
    if nho:
        w=math.sqrt(g/L);theta=theta0*np.cos(w*t);omega=-theta0*w*np.sin(w*t)
        return theta,omega
    flat=np.maximum(np.ravel(t),0.)
    dt=min(.004, .025*math.sqrt(L/g));steps=max(1,int(math.ceil(float(flat.max(initial=0.))/dt)))
    T,TH,OM=_pendulum_rk4(float(L),float(theta0),float(g),steps,dt)
    return np.interp(t,T,TH),np.interp(t,T,OM)


@lru_cache(maxsize=20)
def _pendulum_rk4(L,theta0,g,steps,dt):
    T=np.arange(steps+1)*dt;theta=np.empty(steps+1);omega=np.empty(steps+1)
    theta[0]=theta0;omega[0]=0
    def fn(th,om):return om,-g/L*math.sin(th)
    for i in range(steps):
        a1,b1=fn(theta[i],omega[i]);a2,b2=fn(theta[i]+dt*a1/2,omega[i]+dt*b1/2)
        a3,b3=fn(theta[i]+dt*a2/2,omega[i]+dt*b2/2);a4,b4=fn(theta[i]+dt*a3,omega[i]+dt*b3)
        theta[i+1]=theta[i]+dt*(a1+2*a2+2*a3+a4)/6
        omega[i+1]=omega[i]+dt*(b1+2*b2+2*b3+b4)/6
    return T,theta,omega


def con_lac_lo_xo(k,m,A,phi,t):
    """phi radian; (x,v,a,W_kin,W_pot,W_total)."""
    w=math.sqrt(k/m);theta=w*np.asarray(t)+phi
    x=A*np.cos(theta);v=-A*w*np.sin(theta);a=-w*w*x
    Wd=.5*m*v*v;Wt=.5*k*x*x
    return x,v,a,Wd,Wt,Wd+Wt


def va_cham(m1,v1,m2,v2,kieu='dan_hoi'):
    """Va chạm 1D, đàn hồi / mềm hoàn toàn. Vận tốc theo m/s."""
    if min(m1,m2)<=0:raise ValueError('Khối lượng phải dương')
    if kieu=='dan_hoi':
        return ((m1-m2)*v1+2*m2*v2)/(m1+m2),(2*m1*v1+(m2-m1)*v2)/(m1+m2)
    if kieu=='mem':
        v=(m1*v1+m2*v2)/(m1+m2)
        return v,v
    raise ValueError('kieu phải là dan_hoi hoặc mem')


def nang_luong(m,v,h,g=G):
    wd=.5*m*np.asarray(v)**2;wt=m*g*np.asarray(h)
    return wd,wt,wd+wt


def dien_truong(q_list,pos_list,P):
    """E = tổng k*q*r/|r|^3, q Coulomb, vị trí m."""
    q=np.asarray(q_list,float);pos=np.asarray(pos_list,float)
    p=np.asarray(P,float)
    delta=np.expand_dims(p,-2)-pos
    r2=np.sum(delta**2,axis=-1)
    factor=K_COULOMB*q/np.maximum(r2,1e-14)**1.5
    return np.sum(delta*factor[...,None],axis=-2)


def duong_suc_dien(q_list,pos_list,so_duong=12,buoc=.02,bounds=5.0,steps=500):
    """Đường sức 2D từ các điện tích dương, tích phân hướng E bằng RK4, dừng gần điện tích âm."""
    q=np.asarray(q_list,float);pos=np.asarray(pos_list,float).reshape(-1,2)
    if not np.any(q>0):return []
    lines=[]
    for start_q,start in zip(q,pos):
        if start_q<=0:continue
        for th in np.linspace(0,2*math.pi,max(1,so_duong),endpoint=False):
            p=start+np.array([math.cos(th),math.sin(th)])*buoc
            points=[p.copy()]
            def f(x):
                e=dien_truong(q,pos,x);e=np.asarray(e,float)
                return e/max(1e-10,float(np.linalg.norm(e)))
            for _ in range(steps):
                k1=f(p);k2=f(p+buoc*k1/2);k3=f(p+buoc*k2/2);k4=f(p+buoc*k3)
                p=p+buoc*(k1+2*k2+2*k3+k4)/6
                points.append(p.copy())
                if np.max(abs(p))>bounds:break
                if np.any(np.linalg.norm(pos[q<0]-p,axis=1)<buoc*2):break
            lines.append(np.array(points))
    return lines


def tu_truong_day_thang(I,P,a=(0,0,0),direction=(0,0,1)):
    """B vector Tesla của dây dài; P,a vị trí m."""
    mu=4*math.pi*1e-7;axis=np.asarray(direction,float);axis/=np.linalg.norm(axis)
    d=np.asarray(P,float)-np.asarray(a,float)
    radial=d-np.sum(d*axis,axis=-1,keepdims=True)*axis
    r2=np.sum(radial**2,axis=-1,keepdims=True)
    return mu*I/(2*math.pi)*np.cross(axis,radial)/np.maximum(r2,1e-20)


def tu_truong_ong_day(n,I,axis=(0,0,1)):
    """Ống dây dài, n số vòng/m: B=mu0*n*I."""
    v=np.asarray(axis,float);v/=np.linalg.norm(v)
    return 4*math.pi*1e-7*n*I*v


def tu_truong_nam_cham_luong_cuc(m,P):
    """Trường lưỡng cực từ, m A.m²; P m, tránh gốc kỳ dị."""
    m=np.asarray(m,float);r=np.asarray(P,float);rad=np.maximum(np.linalg.norm(r,axis=-1),1e-9)
    return 1e-7*(3*r*np.sum(m*r,axis=-1)[...,None]/rad[...,None]**5 - m/rad[...,None]**3)


def duong_suc_tu(field_fn,starts,buoc=.03,steps=400):
    out=[]
    for start in starts:
        p=np.asarray(start,float).copy();line=[p.copy()]
        for _ in range(steps):
            b=np.asarray(field_fn(p),float);q=np.linalg.norm(b)
            if q<1e-18:break
            p=p+buoc*b/q;line.append(p.copy())
        out.append(np.asarray(line))
    return out


def mach_rlc(R,L,C,U0,f,t):
    """Mạch RLC nối tiếp xác lập AC; điện áp nguồn U0 cos(wt) V (giá trị đỉnh)."""
    if min(R,L,C)<=0 or f<=0:raise ValueError('R,L,C,f phải dương')
    w=2*math.pi*f;xl=w*L;xc=1/(w*C);Z=math.hypot(R,xl-xc)
    phi=math.atan2(xl-xc,R)
    phase=w*np.asarray(t)-phi;im=U0/Z
    i=im*np.cos(phase)
    return i,R*i,-im*xl*np.sin(phase),im*xc*np.sin(phase),Z,phi


def qua_do_rc(R,C,E,t):
    """Nạp tụ RC, trả (u_C,i)."""
    tau=R*C;exp=np.exp(-np.asarray(t)/tau)
    return E*(1-exp), E/R*exp


def khuc_xa(n1,n2,i):
    """i góc tới radian; trả góc khúc xạ (None nếu phản xạ toàn phần)."""
    sin_t=n1/n2*math.sin(i)
    return None if abs(sin_t)>1 else math.asin(sin_t)


def tia_qua_lang_kinh(A,n,i):
    """Lăng kính góc A (rad), góc tới i (rad), n là số/ hàm n(wavelength). Trả góc lệch."""
    def single(index):
        r1=khuc_xa(1,index,i)
        if r1 is None:return None
        r2=A-r1;out=khuc_xa(index,1,r2)
        return None if out is None else i+out-A
    if callable(n):return lambda wavelength: single(n(wavelength))
    return single(n)


def tia_qua_thau_kinh_mong(f,vat,tia):
    """Tia vào quang tâm / song song trục / qua tiêu điểm: f,m, vat=(x,y), tia='song_song'/'quang_tam'."""
    x,y=vat
    if tia=='quang_tam':return ((x,y),(0,0))
    if tia=='song_song':return ((x,y),(0,y),(f,0))
    if tia=='qua_tieu_diem':return ((x,y),(0,0),(f,0))
    raise ValueError('tia không hợp lệ')


def anh_qua_thau_kinh(f,d):
    """Công thức thấu kính 1/f=1/d+1/d_prime, d và f có dấu theo quy ước."""
    inv=1/f-1/d
    d_prime=math.inf if abs(inv)<1e-12 else 1/inv
    return d_prime,-d_prime/d


def khi_li_tuong(n,T,V):
    """Định luật khí lí tưởng p=nRT/V; T Kelvin."""
    return n*R_GAS*T/V


@lru_cache(maxsize=8)
def _particle_seed(N,T,box,seed):
    rng=np.random.default_rng(seed)
    box=np.asarray(box,float)
    pos=rng.uniform(0,box,(N,3))
    # Đơn vị mô phỏng: tốc độ tỉ lệ căn T, mass là 1 đơn vị quy ước.
    vel=rng.normal(size=(N,3))*math.sqrt(T/300)
    return pos,vel


def mo_phong_phan_tu(N,T,hop,t,seed=42):
    """Mô phỏng đàn hồi trong hộp (m): nghiệm phản xạ từ vị trí/vận tốc ban đầu, tất định."""
    box=np.asarray(hop,float);pos0,vel0=_particle_seed(int(N),float(T),tuple(box),int(seed))
    raw=pos0+vel0*np.asarray(t)[...,None,None]
    z=np.mod(raw,2*box)
    position=np.where(z<=box,z,2*box-z)
    velocity=vel0*np.where(z<=box,1,-1)
    return position,velocity


def phan_ra(N0,T_ban_ra,t):
    """Số hạt nhân chưa phân rã N=N0*2^(-t/T)."""
    return np.asarray(N0)*2.0**(-np.asarray(t)/T_ban_ra)


def chuoi_phan_ra(N0,half_lives,t):
    """Giải chuỗi phân rã bằng phương pháp Euler ổn định thông qua ma trận mũ (số bậc ít)."""
    rates=np.log(2)/np.asarray(half_lives,float)
    n=len(rates);A=np.zeros((n+1,n+1))
    for i,rate in enumerate(rates):
        A[i,i]-=rate;A[i+1,i]+=rate
    eig,vec=np.linalg.eig(A)
    initial=np.zeros(n+1);initial[0]=N0
    coef=np.linalg.solve(vec,initial)
    val=np.real(vec@(coef*np.exp(eig*np.asarray(t)[...,None]))) if np.asarray(t).ndim==0 else None
    if val is not None:return val
    out=[]
    for ti in np.asarray(t).ravel():out.append(np.real(vec@(coef*np.exp(eig*ti))))
    return np.asarray(out).reshape(np.asarray(t).shape+(n+1,))
