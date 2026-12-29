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

def star(d):
    d.oval('fc5822',0,0,351,k=3,a=.76)
    d.oval('ffb729',0,0,241,k=3)
    for j in range(37):
        with d.group(r=j*tau/37):
            h=193+15*sin(j*17.391)
            d.line('fb8b2c',4,(153,0),(h,11,h,31,132,38),a=.73)
    d.oval('ffde78/fda535/e94815',0,0,176,k=2)
    t=np.arange(335)
    r=173*np.sqrt(t/335);v=t*2.399963
    x=r*np.cos(v);y=r*np.sin(v)
    dots(d,'ffc644',x,y,5+np.sin(t)*3,.69)
    dots(d,'bf2809',x+4,y-2,2+np.cos(t*18),.36)
    dots(d,'fff8ba',x+3,y+3,2+np.sin(t*9),.49)
    arc(d,0,0,175,'fff387',5,.67)
def flame(d,t,f):
    d.oval('030b13',0,132,207,36,k=3)
    d.oval(COPPER,0,111,164,35)
    d.oval(STEEL,0,99,155,28)
    d.rect('f8ccb1/ffe7c1/b5725d',-56,-33,112,139,k=1)
    d.oval('c57853',0,106,56,14)
    d.oval('fff0bf',0,-33,56,16)
    d.line('341c24',7,(0,-32),(3,-78))
    d.line('fff2be',13,(-33,-29),(-28,9,-39,62,-18,34))
    d.oval('fff2be',-23,34,7,11)
    with d.group(1,-58,s=max(.002,f),r=.098*sin(7*t)):
        d.oval('ff8927',0,-40,143,184,k=3,a=.9)
        d.shape('ffb85a/ffd63b/f26e26',(0,-131),(9,-91,73,-27,7,0),(-46,7,-34,-60,0,-131))
        d.oval('fff8cc',-2,-33,16,37,k=3)
def lid(d,h):
    with d.group(0,-426*(1-h)):
        d.shape('80eaff/409bbe',(-164,125),(-128,-210),(128,-210),(164,125),a=.21*h)
        d.line('bff4ff',6,(-164,125),(-129,-206),(126,-206),(164,125),a=h)
        d.oval('adfffe',0,-205,128,26,a=.29*h)
        arc(d,0,-206,128,'d5ffff',4,h,h=26)
        d.line('eeffff',17,(-109,-161),(-122,51),a=.32*h)
        arc(d,0,123,165,'d5ffff',7,h,h=38)
def atom(d,x,y,s,j=1):
    if j:ball(d,x,y,s,sign='+')
    else:ball(d,x,y,s,SIL)
def water(d,x,y,r,closed,mark):
    ball(d,x,y,r,'aadfff/45a4d8/245778')
    for i in (-1,1):
        X=x+i*r*interp(closed,2.5,1.05)
        Y=y+r*interp(closed,1.7,.81)
        ball(d,X,Y,r*.63,sign='+')
        arc(d,X,Y,r*.76,AM,5,mark)
def energy(d):
    x=np.linspace(-370.,370.,84)
    y=141-335*np.exp(-(x/105.)**2)
    d.line('ffbb65',11,*zip(x,y))
    d.line('e98536',4,*zip(x,y+6))
    d.rect('578c94',-371,-5,742,5)
def paint(d,tag,k,u,D,b):
    if k==1:
        h=b('úp lên',.18,1.6,-.55)
        with d.group(281,962):
            flame(d,u,1-b('bé dần',.31,1.74,-.4))
            lid(d,h)
        s=b('quả cầu',.71,1.8)
        stamp(d,star,759,834,.91+.12*s,r=u*.032)
        tag('O₂',279,676,54,G,h*(1-s))
    elif k==2:
        t=b('Khi cháy',.36,2.03)
        if t<.999:
            with d.group(479-364*t,972,s=1-.78*t):flame(d,u,1)
        if t>.01:
            with d.group(570,813,s=t):
                water(d,0,0,83,b('ghép thành',.54),b('hai cái chấm',.79))
            tag('H₂O',573,1032,62,ICE,b('thành nước',.68))
    elif k==3:
        t=b('nhiệt độ',.22,1.1)
        if t<.98:
            stamp(d,star,508,854,1.41+2*t,r=u*.022,a=1-t)
            hot(d,507,854,36,ICE,1-t)
        if t>0:
            q=b('hai proton',.67,2.4,-.66)
            for i in [-1,1]:
                x=516+i*(254-168*sin(pi*q))
                ball(d,x,861,47,sign='+',a=t)
                if q>.02:ray(d,x+58*i,861,x+135*i,861,AM,10,q)
                if t<1:ball(d,x+117*i*t,847-201*t,23,BLUE,'-',1-t)
        tag('p⁺',518,630,59,ICE,b('một proton',.61))
    elif k in (4,5):
        with d.group(520,857):
            stamp(d,energy,0,0)
            if k==4:
                h=sin(b('con dốc',.46,4.45)*pi)
                early=1-b('con dốc',.46)
                for j in [-1,1]:
                    ball(d,j*(208-114*abs(sin(u*1.4))),-236,27,sign='+',a=early)
                x=-351+248*h
                y=141-335*exp(-(x/105.)**2)
                slope=670*x*exp(-(x/105.)**2)/105**2
                ball(d,x+39*slope/hypot(1,slope),y-39/hypot(1,slope),34,BLUE)
                if h>.15:ray(d,0,-23,0,-173,AM,6,h)
            else:
                t=b('cơ hội nhỏ',.43,3.1,-1.5)
                x=np.linspace(-371,-94,92)
                y=55*np.sin(x*.103-6*u)
                d.line(G,7,*zip(x,y))
                x=np.linspace(-94,94,78)
                y=55*np.exp(-(x+94)*.011)
                d.line(G,5,*zip(x,-y),a=.8)
                d.line(G,5,*zip(x,y),a=.8)
                x=np.linspace(94,372,96)
                d.line(G,6,*zip(x,11*np.sin(x*.103-6*u)),a=t)
                if t>.01:hot(d,94+264*t,0,12,AM,t)
                v=b('vô số cặp',.85)
                j=np.arange(33)
                dots(d,AM,j*22-350,218+34*np.sin(j*11+u),6,v)
    elif k==6:
        a=b('thành neutron',.27,1.3,-.22)
        z=b('thêm nhiều bước',.48,1.2,-.88)
        q=b('một hạt nhân heli',.66,1.75,-1.34)
        if a>0 and z<1:
            X=515-182*a
            ball(d,X,837-166*a,21,BLUE,'+',a*(1-z))
            hot(d,515+182*a,837+158*a,12,ICE,a*(1-z))
            tag('e⁺',X,837-166*a-58,43,G,a*(1-z))
            tag('ν',515+182*a,837+158*a+58,44,ICE,a*(1-z))
        join=b('bốn hạt nhân',.54,1.28,-1.53)
        free=b('một hạt nhân heli',.66,1.64,-.03)
        for sign in (-1,1):
            if sign==1 and z<.01:continue
            x=515+sign*(194*(1-q)+38*q)*z
            with d.group(x,837,s=1 if sign<0 else z):
                atom(d,0,-38-61*(1-a),37)
                atom(d,0,38+61*(1-a),37,a<.51)
            if join>0 and free<1:
                x0=x+sign*(202-137*join+292*free)
                ball(d,x0,837+162*free,35,sign='+',a=(1-free**3)*z)
                pulse=b.walk('bốn hạt nhân',.54,.8,-.21)
                hot(d,x+sign*72,837-221*pulse,11,AM,sin(pi*pulse))
        tag('⁴He',514,1049,61,AM,q)
    elif k==7:
        h=b('nhẹ hơn',.23)
        t=b('neutrino',.48,2.56,-.55)
        if t<.94:
            d.shape(WOOD,(456,994),(516,817),(582,994))
            d.line(COPPER,15,(262,834+61*h),(766,834-61*h))
            screw(d,514,834,17)
            for j in range(2):
                y=862+52*h*(1 if j==0 else -1)
                x=306+j*427
                d.rect(STEEL,x-11,y-31,22,31,k=1)
                screw(d,x,y-30,9)
                for i in range(4):atom(d,x+(i%2)*48-24,y-29-49*(i//2),23,not(j and i<2))
                d.rect(STEEL,x-99,y,198,18)
            tag('ΔE = Δmc²',525,1039,57,AM,h*(1-t))
            if 0<t<.94:
                X=817+128*t
                Y=681-82*t
                hot(d,X,Y,14,ICE)
                tag('ν',X-4,Y-46,42,G)
        else:
            stamp(d,star,405,866,1.32,r=u*.06)
            hot(d,405,866,40)
            q=b('quang cầu',.73,1.56,-1.35)
            pts=[(405+226*j/38,866+35*sin(j*1.83)) for j in range(1+int(38*q))]
            if len(pts)>1:d.line(ICE,4,*pts)
            hot(d,*pts[-1],10)
            ball(d,875,872,51,BLUE)
            d.oval('93db66',855,849,19,23)
            ray(d,652,862,788,868,AM,8,b('ánh sáng',.84))
    elif k==8:
        water(d,277,809,84,1,b('phân tử nước',.15))
        stamp(d,star,767,847,.93,r=u*.036)
        a=b('hạt nhân đã',.51,1.2)
        for i in range(4):atom(d,740+i%2*53,820+i//2*53,25,not(i<2))
        arc(d,767,847,88,ICE,6,a)
        tag('H₂O',277,1068,49,ICE)
        tag('⁴He',767,1068,49,AM,a)
