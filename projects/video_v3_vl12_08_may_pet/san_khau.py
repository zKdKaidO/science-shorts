"""Đồ họa theo thời gian cục bộ của bản giọng. Không thay đổi trạng thái khi tua."""
from pathlib import Path
from math import cos,sin,tau,pi,atan2,sqrt,hypot,exp,floor
from functools import lru_cache
import numpy as np
from core.engine import blit,text,F_B
from core.visual import vector_layer,stamp,ease,Surface,surface,dots
from tools.loi_doc import nhip_chu
from tools.visual_direction import phrase_start

GO=Path(__file__).parent
W=nhip_chu(GO/'voice')
@lru_cache(None)
def anchor(k,phrase):
    return phrase_start(W.get('%02d'%k,()),phrase)
def limit(x):return max(0.,min(1.,x))
def interp(x,a,b):return a+(b-a)*x
class Beat:
    def __init__(self,k,u,D):
        self.k,self.u,self.D=k,u,D
    def at(self,s,r):
        a=anchor(self.k,s)
        return float(a) if a is not None else r*self.D
    def __call__(self,s,r,w=.7,offset=0):
        a=self.at(s,r)+offset
        return ease(self.u,a,a+w)
    def walk(self,s,r,w=1,offset=0):
        return limit((self.u-self.at(s,r)-offset)/w)
AM='ffd669'
G='7ff6df'
ICE='e8faff'
IN='09182a'
R='ff674b'
STEEL='335166/e8f7fa/51778c'
COPPER='ffe2a1/c9803e/713b29'
WOOD='e2ae6a/a15d34/512827'
@lru_cache(None)
def material():
    return Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float t;
float halo(vec2 p,vec2 c,vec2 s){vec2 h=(p-c)/s;return exp(-dot(h,h));}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec3 c=mix(vec3(.018,.049,.096),vec3(.09,.302,.34),halo(p,vec2(564,793),vec2(703,566)));
 c+=vec3(.08,.09,.097)*halo(vec2(p.x+.69*p.y,p.y),vec2(725,712),vec2(207,529));
 for(int j=0;j<7;j++){
  float i=float(j);
  c+=vec3(.13,.12,.077)*halo(p,vec2(107.+910.*mod(i*.65,1.),900.+181.*cos(i*2.21)+8.*sin(t*.64+i)),vec2(10.+5.*i));
 }
 if(p.y>1097.){
  vec2 q=vec2((p.x-510.)*800./(p.y-384.),p.y);
  float n=noise(q*vec2(.002,.043));float a=.095*noise(q*vec2(.003,.155))+.065*sin(.62*q.y+16.*n)+n*.075;
  vec3 b=(vec3(.405,.217,.141)+vec3(1.,.85,.58)*a)*(.74+.4*halo(p,vec2(271,1120),vec2(490,301)));
  b*=1.-.36*exp(-pow(abs(mod(q.y,144.)-5.)/2.,2.));
  c=mix(c,b,smoothstep(1097.,1110.,p.y));
 }
 c*=1.-.77*smoothstep(1160.,1530.,p.y);c*=.57+.43*smoothstep(365.,665.,p.y);
 c+=.017*(hash(gl_FragCoord.xy)-.5); f=vec4(c,1.);
}""")
def arc(d,x,y,r,c=AM,w=4,a=1,h=None,start=0,end=tau):
    if a<=0 or abs(end-start)<.008:return
    if h is None:h=r
    j=np.linspace(start,end,48)
    d.line(c,w,*zip(x+r*np.cos(j),y+h*np.sin(j)),a=a)
def ray(d,x,y,X,Y,c=AM,w=6,a=1):
    L=hypot(Y-y,X-x)
    if L<2 or a<=0:return
    with d.group(x,y,r=atan2(Y-y,X-x)):
        t=min(w*3.2,L*.49)
        d.rect(c,0,-w*.5,L-t*.75,w,a=a)
        d.shape(c,(L-t,-t*.51),(L,0),(L-t,t*.51),a=a)
def hot(d,x,y,r,c=AM,a=1):
    if a<=0:return
    d.oval(c,x,y,4*r,k=3,a=.59*a)
    d.oval(c,x,y,r,a=a)
    d.oval('fffdd7',x-r*.11,y-r*.16,r*.55,a=a)
def _sphere(d,c,sign):
    d.oval(IN,2,4,33,a=.87)
    d.oval(c,0,0,32)
    d.oval('ffffff',-10,-14,20,14,k=3,a=.64)
    if sign:
        d.rect('fff2d1',-15,-3,30,6)
        if sign=='+':d.rect('fff2d1',-3,-15,6,30)
def ball(d,x,y,r,c='ffb568/ff5849/9d2548',sign='',a=1):
    stamp(d,_sphere,x,y,s=r/32,a=a,args=(c,sign))
SIL='f3feff/8db6c7/344861'
BLUE='a5fffc/2ab4c8/145898'
def screw(d,x,y,r=10):
    d.oval(IN,x,y+2,r)
    d.oval(STEEL,x,y,r)
    d.line('33505c',max(2,r*.25),(x-r*.53,y+r*.4),(x+r*.53,y-r*.4))
def draw(img,k,u,D):
    surface(img,material(),t=float(u))
    notes=[]
    def tag(s,x,y,size=43,c=ICE,a=1):
        if a>.02: notes.append((str(s),x,y,size,c,a))
    with vector_layer(img) as d:
        paint(d,tag,k,u,D,Beat(k,u,D))
    for s,x,y,size,c,a in notes:
        blit(img,text(s,F_B,size,(6,18,27)),x+2,y+3,a=a)
        blit(img,text(s,F_B,size,tuple(bytes.fromhex(c))),x,y,a=a)

def detector(d,solid):
    d.oval(IN,0,258,426,85,a=.9,k=3)
    d.rect('1c3346',-248,266,496,62)
    d.rect(STEEL,-262,302,524,26)
    for j in (-1,1):
        d.rect('203a49',j*286-85,-111,170,262)
        d.rect(STEEL,j*295-76,-135,152,270,k=1)
        d.rect(IN,j*305-42,-42,84,99)
        screw(d,342*j,92,8)
    for rad,c in [(329,'162431'),(322,'d5e7e5/8daebb/3b576a' if solid else COPPER),(284,IN),(271,'264558/082036/081121')]:
        d.oval(c,0,0,rad)
    for i in range(32):
        with d.group(r=i*tau/32):
            if solid:
                d.rect('142c43',258,-21,47,42)
                d.rect('447879/1a4046',258,-19,36,38)
                d.rect('6fddd0',256,-17,7,33)
            else:
                d.oval(IN,277,0,20)
                d.oval('3e5860/192c3d',277,0,15)
                d.oval('bcd5d6',275,-5,8,5,a=.5)
def bead(d):
    d.oval('130e1c',0,9,49)
    d.oval('ffe39e/ca6a34/703320',0,0,49)
    d.oval('fff7bd',-12,-18,24,18,k=3,a=.78)
    for i in (-1,1):
        d.oval('411c1d',44*i,0,7,15)
        d.line(AM,7,(i*42,0),(i*54,0))
def pair(d,t,x,solid=False):
    r=268 if solid else 277
    for j in (-1,1):
        gap=r-j*x
        dist=min(t*447,gap)
        a=1 if dist>=gap else 0
        X=x+j*dist
        d.line(AM,6,(x,0),(X,0),a=.7 if dist>1 else 0)
        if a:
            hot(d,r*j,0,25,G)
            arc(d,r*j,0,39,G,5,.76)
        else:hot(d,X,0,15)
def slice_(d):
    d.oval('e6ba9f/cc8a76/713c60',0,0,223,161)
    d.oval('622c48/954155',0,1,196,139)
    for j in (-1,1):
        d.oval('482b45/331834',104*j,-8,70,102)
        d.oval('91605f',103*j,-20,53,54,a=.19)
    d.oval('eed7ad',0,107,34,25)
    d.oval('844058',0,108,18,13)
    d.shape('e26a68/9e3950',(-36,57),(-71,-43,22,-69,59,-38),(93,0,69,85,-36,57))
def trace(d,n):
    # Chords through distributed events. Neither intersection nor an isolated line locates a voxel.
    t=np.arange(1,n+1)
    if n<1:return
    rad=t*1.941611
    rad[0]=0.
    x=np.where(t%4==0,101.,-85.)+40*np.cos(12.9*t)*np.sin(.482*t)
    y=np.where(t%4==0,62.,-47.)+31*np.sin(5.19*t)
    y[0]=-16.
    c=np.cos(rad);s=np.sin(rad)
    b=-x*s+y*c
    a=np.sqrt(257*257-b*b)
    X,Y=-s*b,c*b
    z=np.stack((X,Y),1)[:,None,:]
    unit=np.stack((c,s),1)
    half=a[:,None,None]*unit[:,None,:]
    side=unit[:,None,::-1]*[1.5,-1.5]
    d.paint(np.concatenate([z-half-side,z+half-side,z+half+side,z-half-side,z+half+side,z-half+side],1).reshape(-1,2),'9afadd',a=.12)
def recon(d,a):
    if a<=.01:return
    d.oval('13213c',0,0,222,166,a=.96*a)
    for x,y,r in [(-85,-47,76),(101,62,52)]:
        d.oval('214b9c',x,y,r*2.31,k=3,a=a)
        d.oval('40c9d0',x,y,r*1.36,k=3,a=a)
        d.oval('fff284',x,y,r*.76,k=3,a=a)
        d.oval('fff7b4',x,y,r*.27,k=3,a=a)
def paint(d,tag,k,u,D,b):
    with d.group(519,867,s=.957):
        k3=b('chụp PET',.35,1.37,-.6) if k==3 else 1
        if k==4:
            x=-236+113*b('phát ra',.135,1.42)+144*b('Đi một quãng',.46,2.8)
            a=b('hủy nhau',.69,1,-.35)
            for j in range(6):
                ball(d,-269+41*cos(j*2.4),52*sin(j*2.4),30,SIL if j%2 else 'ff8e71/fe4535/822246')
            ball(d,x,0,35,sign='+',a=1-a)
            ball(d,169-75*b('gặp một',.57),0,35,BLUE,'-',a=1-a)
            t=b.walk('hủy nhau',.69,3.1,.51)
            hot(d,58,0,47,ICE,a*(1-min(1,2*t)))
            for j in (-1,1):
                X=58+j*303*t;Y=-j*139*t
                if t>0:d.line(AM,5,(58,0),(X,Y))
                hot(d,X,Y,17,AM,a)
            tag('e⁺',520+x,729,55,AM,b('positron',.22)*(1-a))
            tag('e⁻',639,993,55,G,b('electron về',.31)*(1-a))
            return
        visible=(k not in (1,2)) and (k!=8 or u<b.at('tắt bớt đèn',.44)) and k3>.4
        stamp(d,detector,0,0,args=(visible,))
        if k==1:
            a=b('sợi chỉ',.065,1.2)
            for j in (-1,1):hot(d,277*j,0,20,G,.85+.14*sin(u*5))
            d.rect(AM,-277,-3,554*a,6)
            q=b('xỏ thêm',.3,1.75)
            stamp(d,bead,-259+259*q,0,a=q,r=.3*sin(pi*q))
            if q>.94:pair(d,((u*.31)%1)*1.24,0)
        elif k in (2,6):
            x=-116*(b('lén đẩy',.35,1.4) if k==2 else 1)
            d.rect(AM,-277,-3,554,6)
            stamp(d,bead,x,0)
            if k==2:
                if 2.13<u<4.23:pair(d,(u-2.13)*1.0,x)
                if u>6.82:pair(d,(u-6.82)*.44,x)
            else:pair(d,((u/5.1)%1)*1.6,x,True)
            if k==6:
                t=b('báo trước',.48)
                arc(d,-262,0,53,G,6,t*(1-b('thu hẹp',.74)))
                tag('Tới trước',365,985,37,G,t*(1-b('thu hẹp',.74)))
                a=b('thu hẹp',.74,1.2)
                d.rect(G,-174,-22,116,44,a=.76*a)
                arc(d,-116,0,66,G,5,a,h=48)
        elif k==3:
            stamp(d,slice_,0,0,a=k3)
            a=b('chất đánh dấu',.56,2.9)
            if a>0:
                j=np.arange(42)
                x=np.where(j%4,-85,101)+43*np.cos(j*1.8+u*.1)
                y=np.where(j%4,-47,62)+36*np.sin(j*3.37)
                dots(d,AM,x,y,5+j%3,a=a)
            tag('PET',521,1074,48,ICE,k3)
        elif k==5:
            a=b('Bỏ tay ra',.5,1.19)
            cover=b('che nửa',.03,.68)-a
            for j in range(6):
                v=1.7+j*.61
                d.line(AM,4,(262,0),(247*cos(v),247*sin(v)),a=(1-a)*.54)
            hot(d,261,0,23,G)
            d.rect(AM,-261,-3,522,6,a=a)
            hot(d,-261,0,23,G,a)
            with d.group(-617*(1-cover),0):
                d.shape('bb7650/69383a',(-370,-296),(0,-296),(0,297),(-370,297),a=1-a)
                d.rect('eead79',-17,-296,17,595,a=1-a)
                for i in range(4):screw(d,-39,-262+174*i,8)
        elif k==7:
            t=b.walk('Một sợi ngang',.145,D*.4)
            a=b('ghép ảnh',.93,1.27,-1.28)
            n=min(192,int(1+191*max(0,t-.16)**2/.84**2))
            if t>0:
                trace(d,n)
                d.line('9afadd',6,(-256,-16),(256,-16),a=.83*(1-min(1,t*2.7)))
            recon(d,a)
        elif k==8:
            a=1.-b('tắt bớt đèn',.44,1.1)
            recon(d,a)
            for j in (-1,1):hot(d,277*j,0,22,G,1-a)
            t=b('Mình chỉ',.91,1.06,-.65)
            d.rect(AM,-277,-4,554*t,8)
            d.rect(AM,-277,-20,554*t,40,a=.23)
