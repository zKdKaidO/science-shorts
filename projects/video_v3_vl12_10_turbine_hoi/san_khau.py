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

P='ff6a43'
Q='62ecff'
def linepipe(d,c,*pts,w=33):
    d.line(IN,w+12,*pts)
    d.line(STEEL,w+4,*pts)
    d.line(c,w-7,*pts,a=.89)
    d.line(ICE,4,*pts,a=.48)
def loop1(d):
    d.oval(IN,355,1125,319,50,k=3)
    # The warm loop turns inside the steam generator shell.
    d.rect(STEEL,110,691,130,316,k=1)
    for y in (708,983):d.oval('d9dccc/627989',175,y,66,34)
    d.rect(IN,116,745,111,211)
    d.rect('451932/a23b26',122,758,102,194)
    for j in range(5):d.rect('e0b451/ff643a/facc84',135+j*17,792,11,128)
    d.rect(STEEL,316,669,217,343,k=1)
    d.rect('17718a/06354b',332,685,186,312)
    d.rect('37a6b8',341,777,169,208,a=.43)
    d.oval('83d2e2',426,779,85,14,a=.55)
    linepipe(d,'b83231',(178,756),(382,756),(421,756,421,806),(421,911),(421,952,381,952),(178,952))
    d.oval(IN,281,952,39)
    d.oval(STEEL,281,952,31)
def wheel(d):
    for j in range(12):
        with d.group(r=j*tau/12):
            d.shape(STEEL,(22,-11),(55,-12,80,-6,103,8),(79,31),(27,9))
    d.oval(COPPER,0,0,37)
    screw(d,0,0,21)
def turbine(d,t,glow=1):
    d.rect(STEEL,708,804,204,31)
    d.rect(COPPER,824,768,104,105)
    d.rect('182734/658393/203542',845,761,59,119,k=1)
    for j in range(4):d.rect('d18a57',850+j*14,758,7,122)
    d.line('391d16',14,(913,769),(969,759,923,688,885,685))
    d.rect(STEEL,855,654,58,49)
    d.oval(AM,884,622,117,k=3,a=.58*glow)
    d.oval('648397/c4eff4',883,612,48,53)
    d.oval('fff2a9/ffc343',883,613,47,52,a=glow)
    d.line('fffaf0',5,(870,655),(870,610),(879,620),(887,606),(898,615),(898,655))
    for r,c in [(117,IN),(110,'628191/2b4958')]:d.oval(c,697,818,r)
    stamp(d,wheel,697,818,r=t*1.45)
def cool(d):
    linepipe(d,'116a87',(476,778),(476,688),(476,638,526,638),(643,638),(697,638,697,688),(697,719))
    linepipe(d,'237697',(697,922),(697,1022),(697,1065,650,1065),(521,1065),(476,1065,476,1018),(476,782))
    d.rect(STEEL,607,967,193,68)
    d.rect('3d6ca0',612,974,182,54)
    d.line('b2ffff',9,(860,986),(647,986),(627,986,628,1014,647,1014),(860,1014))
    d.oval(IN,562,1065,34)
    d.oval(STEEL,562,1065,28)
def pump(d):
    for j in range(4):
        with d.group(r=j*pi*.5):
            d.shape('144558',(-6,0),(0,-14,14,-26,24,-11),(13,-9),(3,4))
    screw(d,0,0,8)
def point(t,pts):
    p=t%len(pts)
    i=int(p)
    a,z=pts[i],pts[(i+1)%len(pts)]
    return tuple(interp(p-i,v,w) for v,w in zip(a,z))
def power(d,u,k,b):
    stamp(d,loop1,0,0)
    stamp(d,cool,0,0)
    stamp(d,pump,281,952,r=3*u)
    stamp(d,pump,562,1065,r=-3*u)
    l=b('máy phát',.82) if k==6 else .85
    turbine(d,u,l)
    for j in range(6):
        h=(u*.46+j*.173)%1
        arc(d,373+73*sin(j*2.1)*.33,889-169*h,6+h*5,Q,3,.64)
    if k==1:a=1.78*b('Mở đường',.88,1.92,-.65)
    elif k==2:a=float(np.interp(u,[0,2.9,4.8,7,8.75,9.65,11.06,17],[1.78,3.14,4.17,5.05,7.1,8.39,13,26]))
    elif k==7:a=u*.94
    elif k==6:a=(u-5.58)*1.32
    else:a=u*1.2
    p1=[(178,756),(254,756),(341,756),(399,761),(421,806),(421,873),(419,925),(383,952),(302,952),(245,952),(178,949),(178,884),(178,823)]
    p2=[(476,854),(476,751),(476,671),(519,638),(612,638),(680,646),(697,715),(655,819),(697,922),(697,1004),(689,1050),(605,1065),(530,1065),(476,1049),(476,958)]
    for j in range(4):hot(d,*point(a+j*3.25,p1),7,P,.68)
    x,y=point(a,p1)
    hot(d,x,y,17,P)
    arc(d,x,y,23,ICE,4)
    if k>=6:
        q=b('giọt xanh',.52,3.3) * 7 if k==6 else 8+7*b('hơi tới',.13,9.1) if k==7 else u*1.5
        x,y=point(q,p2)
        hot(d,x,y,17,Q)
        arc(d,x,y,24,ICE,4)
    if k==7:
        a=b('tờ giấy',.89,1.23)
        d.rect('ffe8ba/e8bd8d',-504+550*a,579,500,570)
def paint(d,tag,k,u,D,b):
    if k==6 and u<5.58:
        paint(d,tag,5,u+19.8,D,lambda *args:1.)
        return
    if k in (1,2,6,7):
        power(d,u,k,b)
        if k==1:tag('Tua bin',688,580,44,AM,b('gọi là',.45)*(1-b('Cược',.63)))
        if k==2:arc(d,385,850,91,AM,6,b('khúc cua',.27)*(1-b('cái bơm',.54)),h=159)
        return
    if k in (3,4):
        # One tubular wall, no material crosses it.
        d.oval(IN,524,1105,428,63,k=3)
        d.rect(STEEL,157,591,704,533,k=1)
        d.rect('b33834/512339',183,618,314,476)
        d.rect('114463/1892ae',530,618,304,476)
        for j in range(23):
            h=(j*.153+u*.23)%1
            x=684+112*sin(j*11.46)
            arc(d,x,1078-436*h,5+13*h,'adf7ff',3,.7)
        a=b('đánh dấu xanh',.32) if k==3 else 1.
        t=b('truyền sang',.74,1.8) if k==3 else 1.
        hot(d,400,844+26*sin(2*u),33,P)
        hot(d,638,866-194*t+14*cos(u*2),28,Q,a)
        for j in range(3):ray(d,434,807+j*86,602,807+j*86,AM,8,a*t)
        if k==4:
            p=b('nồi áp suất',.37)*(1-b('áp suất đủ',.68))
            if p>.01:
                with d.group(333,764,s=p):
                    d.rect(STEEL,-101,-59,202,153,k=1)
                    d.oval('a4cfda/4a768c',0,89,100,21)
                    d.rect(IN,-147,-69,294,27)
                    d.oval(STEEL,0,-73,116,23)
                    d.rect('173342',-42,-113,83,24)
                    d.rect(IN,60,-110,19,37)
            tag('Áp suất cao',337,1002,40,ICE,b('Áp suất càng',.47))
        return
    if k==5:
        t=b('tách làm',.3,.94)
        q=b('tương tác',.73)
        x,y=505,856
        for j in range(11):
            for h in range(6):
                X=145+j*74;Y=643+h*84
                if hypot(x-X,y-Y)<196:continue
                w=2+9*q
                ball(d,X+w*sin(6*u+j*7.2),Y+w*cos(u*9+h*5),15,SIL,a=.79)
        z=b('neutron',.26,1.76,-1.55)
        ball(d,128+350*z,y,21,SIL,a=1.-t)
        a=1-(1-t)**2
        for side in [-1,1]:
            X=x+side*(42+87*a);Y=y+side*48*a
            for j in range(13):
                v=2.399*j;r=15*sqrt(j)
                ball(d,X+r*cos(v),Y+r*sin(v),17,SIL if j%2 else 'ffd352/fa6747/ac2740')
            hot(d,x+side*78*a,y-side*203*a,11,ICE,t)
        d.oval('ff6522',x,y,287,k=3,a=.33*sin(pi*t))
        return
    if k==8:
        a=b('Kéo tờ giấy',.45,1.3)
        for j in range(2):
            with d.group(251,256+j*320,s=.534):
                if j==1:stamp(d,loop1,0,0)
                else:
                    d.rect(WOOD,161,808,212,226)
                    for h in range(9):
                        ball(d,202+h%4*45,950-h//4*49,28,'807772/3d332f/161527')
                        hot(d,206+h*17,809+27*sin(4*u+h),24,R,.85)
                    linepipe(d,'16697f',(315,819),(315,760),(476,760))
                stamp(d,cool,0,0)
                turbine(d,u)
                d.rect('ffe5ac/c99773',-68-a*1060,580,621,571)
            tag('Than' if not j else 'Phân hạch',184,717+j*320,42,AM,a*a)
