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

def shirt(d):
    d.line(STEEL,11,(0,-126),(0,-147,44,-162,31,-183),(20,-211,-24,-207,-24,-180))
    d.line('e2b675',12,(-153,-66),(0,-138),(153,-66),(-153,-66))
    d.shape('7f9eab/c9d3d5/7696a3',(-66,-99),(-176,-62),(-224,29),(-134,82),(-99,40),(-116,204),(123,204),(108,40),(154,78),(237,-1),(176,-68),(70,-100))
    d.shape('e2eff4/fff9da/b9d4d7',(-69,-108),(-181,-68),(-231,24),(-150,67),(-103,19),(-122,192),(126,192),(100,19),(147,63),(224,-7),(172,-74),(67,-108),(33,-61,-37,-68,-69,-108))
    d.line('8eabac',9,(-71,-106),(-36,-58,40,-59,72,-106))
    d.line('739ca8',4,(-112,183),(120,183))
    d.line('99b7bd',6,(-145,46),(-184,-2))
    d.shape('5b818c',(-97,35),(-61,119,-111,183,-98,181),a=.24)
    d.shape('75899b',(93,18),(70,87,66,106,94,172),a=.19)
def nozzle(d):
    d.rect(STEEL,-27,0,54,201,k=1)
    d.rect(COPPER,-75,184,150,36)
    d.rect('385571/237886/0e3343',-58,-41,117,86)
    d.rect(STEEL,46,-55,37,109,k=1)
    d.rect(COPPER,78,-61,22,122)
    d.oval('063044',98,-1,12,58)
    screw(d,-21,0,15)
def cube(d,c):
    d.shape(c,(-113,-53),(42,-92),(118,-57),(118,63),(-28,100),(-112,72))
    d.shape('f7fff3',(-113,-53),(42,-92),(118,-57),(-31,-17),a=.41)
    d.shape('160D19',(-113,-53),(-31,-17),(-27,100),(-112,72),a=.34)
    d.line('fff3d1',4,(-111,-53),(-31,-17),(117,-57))
    for j in range(3):
        d.line('fffad5',2,(-26,73-j*28),(116,36-j*28),a=.46)
def sprinkle(d,u,n):
    j=np.arange(59)
    r=(j*.61803399+u*1.55)%1
    x=317+r*364
    y=762+179*r*r+112*np.sin(j*7.62)*r
    dots(d,'87ebff',x,y,5.3,n)
def cells(d):
    for j in range(7):
        for i in range(6):
            x=48*i+(j%2)*22
            y=43*j
            d.oval('de9471/9e5454',x,y,24,23)
            d.oval('662949',x+5,y+6,11,10)
def paint(d,tag,k,u,D,b):
    if k in (1,2,8):
        # Keep the nozzle fixed. Only the hanger moves in and out of the spray cone.
        zoom=1-b('Kéo rộng',.91,1.63,-1.15) if k==1 else 0
        a=0 if k==1 else b('Dời cái móc',.075,1.26) if k==2 else 1-b('dịch cái móc',.16,2.0)
        x=719
        y=697+246*a
        push=(.49+.083*min(1,u/14))*zoom
        with d.group(-195*zoom-719*push,175*zoom-697*push,s=1+push):
            d.line('ffd396',9,(0,550),(436,548,720,565,1100,537))
            d.line('e9ca8a',7,(x,546),(x,y-145))
            stamp(d,shirt,x,y,.73,r=.023*sin(u*2.31)*zoom)
            stamp(d,nozzle,211,762)
            if k==1:
                sec=b.at('bật vòi',.2)
                sprinkle(d,min(u,sec+1.),ease(u,sec,sec+.15))
            elif k==2:
                sec=b.at('Cũng một giây',.16)
                sprinkle(d,min(max(0,u-sec),1.),1)
            else:sprinkle(d,u,1.)
            wet=b('Ướt cả',.2,.93,-.11) if k==2 else 1 if k==8 else 0
            if wet>.01:
                d.oval('2a8baf',x-21,y+42,71*wet,78*wet,a=.71)
                for h in range(4):d.oval('11749a',x-44+h*16,y+25,16,28*wet,a=.3)
        tag('1.000 giọt',248,638,45,ICE,1-zoom)
        if k==2:
            a=b('một nghìn becquerel',.6)
            tag('1.000 Bq',261,1077,46,AM,a)
        return
    if k in (3,4):
        x=278
        d.rect(STEEL,142,704,256,345)
        d.rect('0e344b',154,715,230,320)
        for j in range(24):
            i=j%4;h=j//4
            v=(u*.29+j*.624)%1
            ball(d,193+54*i,754+49*h,18,SIL if v>.9 else 'ffe097/cc8735/97581d')
        tag('1.000 Bq',273,632,54,AM)
        if k==3:
            for j in range(7):
                v=(u*.49+j*.145)%1
                a=j*.42-1.26
                X=344+184*v*cos(a)
                Y=862+192*v*sin(a)
                hot(d,X,Y,9 if j%2==0 else 17,AM if j%2==0 else G)
                d.line(ICE,3,(352,859),(X,Y),a=.39)
            tag('1 Bq',696,786,54,G,b('một lần',.29))
            tag('=',696,849,46,G,b('một lần',.29))
            tag('1 phân rã/s',704,914,47,ICE,b('một lần',.29))
        else:
            stamp(d,cells,646,751,.84)
            t=b.walk('Bạn chọn',.27,6.)
            ray(d,388,855,493,774,AM,6,.7)
            ray(d,388,855,634,1076,AM,6,.7)
            d.rect(STEEL,493,629,49,181,k=1)
            if t>.002:ray(d,382,867,382+551*t,867,AM,12 if t<.5 else 5)
            a=b('một phần năng lượng',.47)
            d.oval(AM,737,877,163,k=3,a=a)
            hot(d,737,877,29,AM,a)
        return
    if k==5:
        q=b('hai kilôgam',.68,1.17,-.92)
        d.rect(STEEL,190,965,642,37)
        d.rect('5a7c89/243f4e',234,997,552,132)
        d.rect(IN,333,1011,368,91)
        tag('1 kg' if q<.51 else '2 kg',515,1054,52,G)
        stamp(d,cube,515-163*q,862,args=('eca977/ab5040',))
        stamp(d,cube,515+163*q,862,args=('eca977/ab5040',),a=q)
        tag('1 J',518,617,52,AM)
        for j in (-1,1):
            X=519+163*q*j
            if q>.01 or j==1:ray(d,519,659,X,740,AM,6,q if j<0 else 1)
            if q<.1 and j==1:tag('1 Gy',516,860,46,ICE,b('một gray',.5))
            elif q>.85:tag('0,5 Gy',X,861,40,ICE,b('nửa gray',.86))
        return
    if k==7:
        q=b('liều hiệu dụng',.42,1.1)
        m=b('tính thêm',.12,.7)
        a=b('liều tương đương',.29,.65,-.21)
        t=b('độ nhạy',.55)
        # H combines radiation types for one tissue. E combines equivalent doses for all tissues.
        for j in range(2):
            x=295+j*440
            c=G if j else AM
            if q<.99:
                tag('D',x-104,666,56,c,1-q)
                tag('γ' if j==0 else 'α',x-70,684,32,c,1-q)
                tag('× w',x+24,666,50,ICE,m*(1-q))
                tag('R',x+88,684,29,ICE,m*(1-q))
                ray(d,x,729,517+(2*j-1)*117,834,c,6,m*(1-q))
            if q>.01:
                stamp(d,cube,x,785,.88,args=(('e59778/ba6251' if j==0 else 'd885bb/9c4f77'),),a=q)
                tag('H₁' if j==0 else 'H₂',x,795,43,ICE,q)
                tag('× w₁' if j==0 else '× w₂',x,933,47,c,t)
                ray(d,x,971,517+(2*j-1)*96,1052,c,5,t)
        if q<.99:
            stamp(d,cube,517,867,1.02,args=('e59778/ba6251',),a=1-q)
            tag('H',517,881,53,ICE,a*(1-q))
            tag('Sv',517,1058,64,G,a*(1-q))
        if q>.01:
            tag('…',517,799,69,ICE,q)
            tag('E',517,1020,48,ICE,t)
            tag('Sv',517,1116,61,G,t)
        return
    if k==6:
        for j in range(2):
            x=297+j*427
            t=b('loại bức xạ',.78,1.13,-3.2) if k==6 else 1
            y=880
            c=AM if j==0 else G
            stamp(d,cube,x,y,1.13,args=('e59778/ba6251',))
            hot(d,x,866,31,AM,.88)
            if j==0:
                z=np.linspace(610,765,37)
                d.line(c,6,*zip(x+13*np.sin(z*.12-u*4),z),a=t)
            else:
                hot(d,x,621+139*((u*.84)%1),16,c,t)
            tag('Gy',x,1067,53,ICE)
