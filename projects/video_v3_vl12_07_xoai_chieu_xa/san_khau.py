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

def mango(d):
    d.oval('0e1320',3,141,160,46,k=3,a=.96)
    d.shape('ffe989/ffc323/e87919',(-78,-133),(-222,-43,-124,146,-52,151),(25,148,119,95,137,7),(152,-87,69,-136,-20,-137),(-43,-130,-51,-147,-78,-133))
    d.oval('ff5c3c',69,-62,76,75,a=.76,k=3)
    d.oval('fff5be',-66,-39,55,94,a=.57,k=3)
    d.line('55351e',12,(-45,-129),(-41,-168,-74,-173))
    d.shape('c0dc53/368343/0f513f',(-48,-150),(15,-234,144,-172,164,-100),(84,-163,45,-102,-48,-150))
    d.line('d5dd69',4,(-47,-150),(13,-155,93,-168,155,-106))
    t=np.arange(37)
    dots(d,'bd6213',92*np.cos(t*2.67)*np.sqrt(t/38),88*np.sin(t*2.67)*np.sqrt(t/38),1.7,.59)
def crate(d):
    d.rect('3b201c',-163,-59,326,167)
    for j in range(2):stamp(d,mango,-66+126*j,-55,.53,r=.4*j)
    for j in range(3):
        d.rect(WOOD,-167,-34+49*j,334,43)
        for x in (-136,137):screw(d,x,-14+49*j,6)
    for x in (-163,135):d.rect(COPPER,x,-59,29,176)
def source(d):
    d.oval(IN,0,98,113,26,a=.68,k=3)
    d.rect(STEEL,-59,-89,118,173,k=1)
    for j in (-1,1):
        d.rect(COPPER,-77,77*j-14,154,29)
        screw(d,0,77*j)
    d.rect(IN,-37,-38,74,76)
    d.rect('fa7754/a93935',-23,-29,46,58)
def timer(d):
    d.oval(IN,0,128,166,31,k=3)
    for x in (-87,87):d.rect(COPPER,x-15,81,30,48)
    for r,c in [(142,IN),(135,STEEL),(117,IN),(114,'fffadb/dfcd96')]:d.oval(c,0,0,r)
    for j in range(30):
        with d.group(r=tau*j/30):d.rect(IN,-2,-106,4,21 if j%5==0 else 12)
    d.oval('753b28/a23726',0,0,55)
    d.shape('ff8251/c13418',(-16,-85),(16,-85),(24,36),(-24,36))
    d.rect('ffe2ac',-4,-80,8,21)
def scanner(d,t=0):
    d.rect('102437',-346,-205,202,380)
    d.rect(STEEL,-259,-85,153,167)
    d.rect(IN,-136,-55,36,106)
    with d.group(66*t,-46*t,r=.09*t):film(d)
def film(d):
    d.rect('14476e/071832',62,-203,291,378)
    for i in range(4):
        with d.group(171+32*i,-91,r=(i-1)*.08):
            for j in range(3):
                y=20-47*j+abs(1-i)*11
                d.oval('a2e3ed',0,y,8,21)
            d.line('aedaf1',15,(0,48),(-8*i,151))
    d.line('9dd6da',15,(154,49),(108,15))
    d.oval(STEEL.split('/')[1],199,92,64,33,a=.48)
def core(d):
    for i in range(6):
        x,y=22*cos(i*2.4)*sqrt(i),22*sin(i*2.4)*sqrt(i)
        if i%2:ball(d,x,y,28,SIL)
        else:ball(d,x,y,28,sign='+')
def path(d,x,y,X,Y,t):
    if not .001<t<.999:return
    u=interp(t,x,X);v=interp(t,y,Y)
    x0=interp(max(0,t-.25),x,X);y0=interp(max(0,t-.25),y,Y)
    d.line(AM,6,(x0,y0),(u,v))
    hot(d,u,v,12)
def paint(d,tag,k,u,D,b):
    if k in (1,8):
        p=b('Khoan bấm',.72) if k==1 else b('Cất đồng hồ',.05)
        stamp(d,crate,404,956,1.34)
        a=b('về tận chỗ',.88,1.2) if k==1 else b('rửa sạch',.83,1.2,-1.4)
        stamp(d,mango,417+219*a,955-125*a,.98,r=-.25*a)
        stamp(d,timer,824+(477*p if k==8 else 0),960,1.)
        tag('Đã chiếu xạ',396,659,47,AM,1-a)
        if k==1:
            tag('?',815,717,84,ICE,b('mấy phút',.63)*(1-p))
            arc(d,824,960,153,AM,5,p*(1-a))
        else:
            with d.group(852,665,s=max(.001,a)):
                d.line(STEEL,41,(300,224),(233,31,202,-45,52,-45),(-78,-45,-150,-26,-150,0))
                d.rect(STEEL,-183,-12,65,37,k=1)
            if a>.4:
                j=np.arange(13)
                dots(d,'9de0ff',700+27*np.sin(j*2.7),697+((j*113+u*312)%348),5,a,ry=12)
    elif k in (2,3,4,7):
        if k==3 and b.at('chụp X quang',.25)<u<b.at('Ở đây',.78):
            t=b('cầm tấm phim',.55,1.1)
            stamp(d,scanner,528,835,s=.98,args=(round(t,2),))
            if not t:
                for j in range(3):path(d,412,825,627,732+j*92,(u*.56+j/3)%1)
            tag('Tia X',281,647,42,ICE)
            return
        if k==7 and u<b.at('Tua lại',.63):
            t=b('hạt bụi',.18,2.2)
            x=378+252*t
            stamp(d,mango,x,862,1.23)
            arc(d,x,855,233,AM,7)
            d.oval(IN,x+104,928,28,a=t)
            hot(d,x+104,928,16,'ff3826',t)
            arc(d,x+104,928,52,IN,14,t)
            arc(d,x+104,928,52,'ff514a',8,t)
            tag('?',x+180,649,64,ICE,t)
            return
        if k!=4 or u<b.at('truyền bớt',.56)-1.1:
            d.rect('112937',361,1065,691,71)
            for j in range(11):
                x=389+j*62
                d.oval(STEEL,x,1098,26)
                screw(d,x,1098)
            d.rect(COPPER,349,1050,710,18)
            d.rect(STEEL,112,642,193,519,k=1)
            d.rect('183347',128,661,161,478)
            stamp(d,source,209,899,1)
            a=b('Thùng đi qua',.53,5.6) if k==2 else b('Tua lại',.61,4.3) if k==7 else .38
            X=539+273*a
            stamp(d,crate,X,944,.92)
            arc(d,207,899,127,R,6,b('vòng màu đỏ',.24) if k==2 else 1)
            arc(d,X,907,199,AM,6,b('màu vàng',.46) if k==2 else 1)
            if k in (3,4):
                for j in range(4):path(d,248,896,873,749+j*96,(u*.65+j*.25)%1)
            return
    if k in (4,5,6):
        q=b('giữa nguyên tử',.89,1.7,-.96) if k==5 else 1-b('được phép',.69,1.4) if k==6 else 0
        t=b.walk('truyền bớt',.56,2.4,-.95) if k==4 else 1
        recoil=max(0,2*t-1)
        with d.group(513,878,s=1+.86*q):
            stamp(d,core,0,0)
            arc(d,0,0,202,'75d4e9',3,.75*(1-q))
            for i in (0,1,2):
                r=i*tau/3+(.24*sin(u*.82) if i else -.62)
                ball(d,202*cos(r)+192*recoil*(i==0),202*sin(r)-124*recoil*(i==0),24,BLUE,'-',1-q)
            if k==4:
                if t<.5:path(d,-388,-117,164,-117,2*t)
                else:path(d,164,-117,366,30,recoil)
                if recoil>.1:ray(d,164,-117,164+192*recoil,-117-124*recoil,G,5,recoil)
            if k==6:
                arc(d,0,0,89,G,4,.88)
                if 1-q>.06:stamp(d,mango,-299,-149,.44,a=1-q)
        if k==5:
            tag('+',512,692,58,AM,1-q)
            f=b('kiểm soát',.55,.66,-1)-b('Nhưng muốn biết',.71,.7)
            if f>.001:
                with d.group(211,857-82*(1-f),s=f):
                    stamp(d,mango,0,0,.57)
                    with d.group(7,-55+17*sin(4*u),r=.26):
                        for j in (-1,1):
                            with d.group(0,0,r=j*(.61+.34*sin(39*u))):
                                d.oval('304557',0,-34,24,46)
                                d.oval('d8fdff',0,-34,20,41)
                        d.oval(IN,0,18,18,30)
                        d.oval('95391d',0,-13,22)
                        for j in (-10,10):d.oval(IN,j,-17,8)
