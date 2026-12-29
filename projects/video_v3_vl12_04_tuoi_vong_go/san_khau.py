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

def grain(d):
    d.oval('1d1520',10,21,261)
    d.oval('825133/57311f/301722',0,0,261)
    t=np.linspace(0,tau,81)
    X=np.cos(t);Y=np.sin(t)
    for j in range(38):
        with d.group(r=j*tau/38):
            d.line('26141e',7,(220,-4),(261,0),a=.66)
            d.line('be8558',4,(234,-12),(253,-9),a=.7)
    d.oval('d99b57/f7c37b/b26e39',0,0,240,k=2)
    for j in range(24):
        r=9.55*(j+1)+(1.1+j*.08)*np.sin(t*6+j*.6)+2*np.sin(t*3)
        x=-18+j*.7
        d.line('9d542f',4.2,*zip(x+r*X,r*Y),a=.7)
        d.line('ffe2a5',2.5,*zip(x+(r+4)*X,(r+4)*Y),a=.68)
    for z in (.31,2.36,4.2):
        with d.group(r=z):d.line('5b321f',6,(248,-15),(201,1),(186,-5),(126,0))
    d.oval('713527',-17,-2,9)
def shard(d,m,raw):
    c='ffcc84/b4673a/5b2d24' if raw else '63656a/302d39/141523'
    if m==0:
        d.shape(c,(-67,33),(-46,-68),(-9,-63),(56,6),(44,43),(-21,62))
        d.shape('fde0ac' if raw else '8f9191',(-67,33),(-46,-68),(-15,-13),a=.49)
    else:
        d.shape(c,(-38,-73),(32,-68,56,8,26,64),(-23,61),(-1,-4,-38,-73))
    for j in range(3):
        d.line('542822' if raw else '0c101a',5,(-22+j*8,-38),(9+j*9,-15,8+j*9,16,-2+j*7,38))
def pouch(d):
    d.oval('170e1b',4,165,162,36,k=3,a=.81)
    d.shape('e0aa72/a56940/6c382b',(-128,-108),(-95,-163),(104,-163),(128,-108),(115,146),(-108,146))
    d.oval('3b1e1b',0,-128,125,27)
    d.rect('ffe1a1/d6a269/956039',-126,-111,252,256)
    d.rect('ecbe83',-126,-120,252,37)
    d.rect('8a4528',-126,-86,252,5)
    d.rect('fff0c2',-102,-39,204,127)
    for j in (-1,1):d.line('d1a36c',4,(116*j,-80),(103*j,119),(118*j,141))
def rice(d,x,y,s):
    with d.group(x,y,s=s,r=-.42):
        d.shape('875431/30202a/140e1b',(-55,0),(-34,-32,24,-36,55,0),(33,34,-30,31,-55,0))
        d.line('dba567',5,(-42,1),(-8,-13,16,-6,43,-3))
def leaf(d):
    d.shape('a9da62/58a842/326648',(-149,107),(-139,-71,-38,-156,165,-96),(118,96,3,158,-149,107))
    d.line('e6ff99',7,(-191,133),(-111,66,31,-8,146,-86))
    for j in range(5):
        x=-112+47*j;y=-.64*x
        d.line('b3da78',4,(x,y),(x+3,y-69))
        d.line('afda66',3,(x,y),(x+72,y+29))
def paint(d,tag,k,u,D,b):
    if k in (1,8):
        for j in range(2):
            x=256+497*j
            stamp(d,pouch,x,959,.95)
            a=b(['Mẩu to','mẩu nhỏ'][j],[.2,.33],1.4) if k==1 else 1.
            X=496+j*58+(x-496-j*58)*a
            Y=735+245*a-153*sin(a*pi)
            stamp(d,shard,X,Y,s=.8,r=.38*sin(a*pi),args=(j,False))
        d.oval('220f16',510,863,118,46,a=.6)
        for j in range(9):
            t=j*tau/9
            d.oval('aaa095/69534f/342a29',507+95*cos(t),858+36*sin(t),37,26)
        for j in range(4):
            d.oval('a5422a',475+22*j,853+5*sin(4*j),15,8,a=.4+.21*sin(u*2+j))
        if k==1:rice(d,514,848,.47)
        if k==1:
            a=b('già hơn',.67,1.7)
            d.line(ICE,5,(257,704),(257+494*max(.005,a),704),a=a)
            for j in range(2):d.rect(AM,252+494*a*j,677,9,55,a=a)
            tag('200 năm',500,644,57,AM,a)
        else:
            a=b('hạt lúa',.42,1.3)
            rice(d,513,847-176*a,.47+1.56*a)
            arc(d,513,671,115,AM,6,b('chọn hạt',.7),h=88)
    elif k in (2,3):
        t=b('một khúc củi',.42,1.1,-1.3) if k==2 else 1
        q=0 if k==2 else b('Vòng ngoài',0,5.9)
        with d.group(517,867,s=1+.07*sin(u*.44)):
            stamp(d,grain,0,0,s=1.01-.68*q,a=t)
            for j in range(2):
                x=interp(t,(-1)**(1+j)*264,(-37,212)[j])
                y=interp(t,0,(-17,0)[j])
                a=1-q if j else 1
                stamp(d,shard,x,y,s=.99-t*.45,args=(j,True),a=a)
                arc(d,x,y,56,ICE if j==0 else AM,4,a*t)
            if k==3:
                tag(str(round(20*q)*10)+' năm',518,1069,46,AM,1-b('than',.58))
                t=b('carbon',.88,1.6,-1.1)
                for j in range(12):
                    x=142*cos(j*2.4+u*.2);y=149*sin(j*2.4+u*.2)
                    hot(d,x*t,y*t,13,[G,AM][j%4==0],t)
    elif k==4:
        stamp(d,leaf,301,792,s=.91,r=.07*sin(u*.86))
        stamp(d,grain,731,904,.71)
        a=b('ngừng nhận',.66,1.)
        for j in range(10):
            t=(u*.38+j*.1)%1
            x=192+543*t
            y=680+223*t-93*sin(t*pi)
            hot(d,x,y,11,AM if j%3==1 else G,1-a)
        for j in range(10):
            x=731+96*cos(j*2.4);y=901+96*sin(j*2.4)
            hot(d,x,y,11,G if j%2 else AM,1-a if j in (0,4,6) else 1)
        arc(d,731,901,123,ICE,5,a)
        tag('CO₂',202,600,47,ICE,b('carbon dioxide',.11)*(1-a))
        tag('¹⁴C',726,650,56,AM,b('carbon mười bốn',.31))
    elif k in (5,6):
        t=0 if k==5 else b('một phần tư',.12,1.45,-.5)
        p=b('năm nghìn',.46,2.25) if k==5 else 1
        r=2**(-p-t)
        for j in range(2):
            y=738+j*166
            d.rect('091625',173,y-50,699,101)
            d.rect('46606a',183,y-40,678,82)
            d.rect('6ff8ce/18736f' if j==0 else 'fff688/d9872b',183,y-40,678*(1 if j==0 else r),82)
            for z in range(1,4):d.rect(IN,181+z*169,y-40,5,82)
            tag(['¹²C','¹⁴C'][j],126,y,42,[G,AM][j])
        tag('100 %' if r>.75 else '50 %' if r>.375 else '25 %',523,632,49,AM,1-min(1,5*min(abs(1-r),abs(.5-r),abs(.25-r))))
        if k==5:tag('5.730 năm',535,1053,54,AM,p)
        if k==6:
            a=b('ghi luôn',.45)
            tag('11.460 năm',522,1053-37*a,47,AM,t)
            hold=b('Khoan',.56,.56)
            tag('Bếp?',523,1112,52,ICE,a)
            with d.group(1100-495*a+115*hold,1119-45*hold,r=-.51+.31*hold):
                d.rect('db7834/f8d05c/b45b25',32,-16,199,32)
                d.shape('f3d4ae',(0,0),(32,-16),(32,16))
                d.shape('121725',(0,0),(10,-5),(10,5))
                d.rect('9cb3b0',219,-16,26,32)
                d.rect('f7917a',245,-16,28,32)
            d.line('ff7b5a',8,(431,1130),(435+178*hold,1130-44*hold),a=hold)
            q=b('dài bao nhiêu',.75,.96,-.5)
            d.line(AM,5,(183,845),(183+678*q,845),a=q)
            tag('?',854,850,51,AM,q)
    else:
        a=b('bảng đối chiếu',.41,1.7,-.8)
        stamp(d,grain,298,842,.69,r=u*.07)
        for j in range(9):
            z=18+j*16
            x=290+z*cos(-.83);y=846+z*sin(-.83)
            if j/9<a:d.oval(AM,x,y,6)
        d.rect('e6d3a3/f3dba8/cb9864',497,629,390,440)
        pts=[(519+i*34,702+i*26+sin(i*1.6)*43) for i in range(11)]
        d.line('353034',5,(511,653),(511,1038),(866,1038))
        n=int(a*10)+1
        if n>=2:d.line('77301e',7,*pts[:n])
        for j in range(n):d.oval('134a4f',*pts[j],8)
        t=b('khoảng năm',.71)
        d.rect('a95816',513,807,345,44,a=.38*t)
        d.rect('148591',653,806,23,232,a=.41*t)
        d.rect('148591',723,806,38,232,a=.41*t)
        tag('Năm',779,1115,39,ICE,a)
