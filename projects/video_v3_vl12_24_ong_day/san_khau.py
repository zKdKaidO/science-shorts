"""Bàn thí nghiệm. Tọa độ cảnh là 1080 × 1920, gốc ở góc trên trái."""
from math import pi, tau, cos, sin, sqrt, atan2, exp, hypot
from pathlib import Path
from functools import lru_cache
from core.visual import Surface, surface, vector_layer, ease, stamp
from core.engine import text, blit, F_B
from tools.loi_doc import nhip_chu
from tools.visual_direction import phrase_start
root = Path(__file__).parent
gold='ffdb71'
red='ff645b'
blue='53c9ff'
aqua='75ffe0'
ivory='fff3cb'
ink='081e2d'
steel='526778/d8f6fa/64819b'
brass='ffe482/f5a64a/875335'
copper='ffdc8e/ed8648/8f3929'
sky=Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float u;
uniform float night;
float gauss(vec2 p,vec2 w){vec2 r=p/w;return exp(-dot(r,r));}
void main(){
 vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
 vec3 c=vec3(.023,.06,.11)+vec3(.054,.218,.203)*gauss(p-vec2(620.,850.),vec2(720.,565.));
 c+=vec3(.074,.093,.10)*gauss(vec2(p.x+.55*p.y-536.,p.y-552.),vec2(197.,526.));
 for(int j=0;j<6;j++){
 float i=float(j);
 c+=vec3(.17,.13,.07)*gauss(p-vec2(47.+mod(331.*i,1100.),605.+212.*cos(i*21.)+8.*sin(.3*u+i)),vec2(16.+mod(223.*i,32.)));
 }
 if(p.y>1110.){
 vec2 uv0=vec2((p.x-540.)*900./(p.y-338.),p.y);
 float n=noise(uv0*vec2(.003,.018));
 vec3 wood=vec3(.41,.209,.116)+vec3(.82,.7,.58)*(.09*n+.041*cos(uv0.y*.53+15.*n)+.144*noise(uv0*vec2(.002,.108)));
 wood*=.67+.5*gauss(p-vec2(411.,1123.),vec2(666.,233.));
 c=mix(c,wood,smoothstep(1110.,1140.,p.y));
 }
 if(night>0.){
 vec2 q=p/54.;
 vec2 n=floor(q);
 vec2 pt=fract(q)-vec2(hash(n),hash(n+22.));
 float star=smoothstep(.5,1.,hash(n-12.))*(.74+.23*sin(u*1.5+n.x))*exp(-dot(pt,pt)*950.);
 c=mix(c,vec3(.033,.052,.126)+vec3(.09,.11,.24)*gauss(p-vec2(645.,814.),vec2(602.,390.))+star,night);
 }
 c*=.34+.66*smoothstep(240.,658.,p.y)*(1.-smoothstep(1197.,1500.,p.y));
 f=vec4(c+.017*(hash(gl_FragCoord.xy)-.5),1.);
}
""")
def bench(img,u,night=0.):
    surface(img,sky,u=float(u),night=float(night))

@lru_cache(maxsize=1)
def speech():
    return nhip_chu(root/'voice')

@lru_cache(maxsize=180)
def anchor(k,words):
    return phrase_start(speech().get(f'{k:02d}',[]),words)

class Beat:
    def __init__(self,k,u,D):
        self.k,self.u,self.D=k,u,D
    def at(self,words,p):
        z=anchor(self.k,words)
        return p*self.D if z is None else z
    def __call__(self,words,p,w=.67,lead=.14):
        t=self.at(words,p)-lead
        return ease(self.u,t,t+w)
    def spring(self,words,p):
        t=max(0.,self.u-self.at(words,p))
        return 1-exp(-4*t)*cos(9*t)

def txt(img,s,x,y,r=41,c=ivory,a=1):
    if not s or a<=0:return
    blit(img,text(str(s),F_B,r,(6,16,23)),x+2,y+3,a=a)
    blit(img,text(str(s),F_B,r,tuple(bytes.fromhex(c))),x,y,a=a)

def shadow(d,x,y,w,h=31,a=.79):
    d.oval('030e1c',x+8,y+7,w*1.25,h*1.85,k=3,a=a)
    d.oval('030d17',x,y,w,h,k=3,a=a)
def panel(d,x,y,w,h,c=steel,r=14,a=1):
    if a<.003 or w<=0 or h<=0:return
    r=min(w*.48,h*.48,r)
    d.shape(c,(x+r,y),(x+w-r,y),(x+w,y,x+w,y+r),(x+w,y+h-r),(x+w,y+h,x+w-r,y+h),(x+r,y+h),(x,y+h,x,y+h-r),(x,y+r),(x,y,x+r,y),a=a)
def arrow(d,x,y,X,Y,c=gold,w=8,a=1):
    l=hypot(X-x,Y-y)
    if l<5 or a<.004:return
    t=min(3.6*w,l*.46)
    with d.group(x,y,r=atan2(Y-y,X-x)):
        d.rect(c,0,-w/2,l-t*.76,w,a=a)
        d.shape(c,(l,0),(l-t,t*.52),(l-t,-t*.52),a=a)
def ring(d,x,y,r,h=None,c=gold,w=5,a=1,st=0,end=tau):
    if a<.004 or abs(end-st)<.001:return
    if h is None:h=r
    d.line(c,w,*[(x+r*cos(st+(end-st)*m/64),y+h*sin(st+(end-st)*m/64)) for m in range(65)],a=a)
def loop(d,x,y,r,h,c,u=0,ccw=False,a=1):
    if a<.005:return
    ring(d,x,y,r,h,c,5,a*.84)
    s=-1 if ccw else 1
    for m in (0,pi):
        b=m+s*(u*1.8+.17)
        X,Y=x+r*cos(b),y+h*sin(b)
        ang=atan2(h*cos(b)*s,-r*sin(b)*s)
        with d.group(X,Y,r=ang):
            d.shape(c,(15,0),(-11,-12),(-11,12),a=a)
def pole(d,x,y,R=16):
    d.oval('131a2e',x,y+3,R*1.2)
    d.oval('80909e/f1fffa/546878',x,y,R,k=1)
    d.line('2b4655',3,(x-R*.53,y-R*.38),(x+R*.53,y+R*.38))
def lead(d,pts,c,w=14,a=1):
    if a<=.002:return
    d.line('091526',w+5,*pts,a=.85*a)
    d.line(c,w,*pts,a=a)
    d.line(ivory,w*.18,*pts,a=.41*a)
def switch(d,x,y,q,c=red,s=1):
    with d.group(x,y,s=s):
        panel(d,-48,-78,96,166,'0c283a',20)
        panel(d,-45,-79,90,158,steel,18)
        panel(d,-36,-70,72,140,'041827/142432',11)
        d.oval('132533',0,-q*39,32,28)
        d.oval(c,0,-q*39-4,30,26)
        d.oval(ivory,-7,-q*39-13,16,6,a=.68)
        if abs(q)>.65:d.oval(c,0,-q*39,65,65,a=.4,k=3)
def spot(d,x,y,r,sign,c=ivory):
    d.oval(ink,x,y,r)
    ring(d,x,y,r,c=c,w=5)
    if sign>.1:d.oval(c,x,y,r*.38)
    elif sign<-.1:
        for i in (-1,1):
            d.line(c,6,(x-r*.45,y+i*r*.45),(x+r*.45,y-i*r*.45))


def turn(d,x,y,w,h,new=False,a=1):
    if a<.002:return
    with d.group(x,y):
        c='ffd582/e68441/8a4228' if not new else 'ffeead/fbbc5a/b86623'
        d.line(c,w,(-w*.4,-h),(w*.45,h),a=a)
        d.line('fff1af',w*.19,(-w*.61,-h),(-w*.25,.21*h),a=.62*a)

def zoom(d,n,a=1,how=1):
    if a<.003:return
    with d.group(494,1012):
        panel(d,-220,-100,440,225,'b37b4c/f6dba0/c18e4a',25,a)
        panel(d,-161,-84,322,153,'193748/0b2432',10,a)
        for j in range(n):
            x=-151+302*(j+.5)/n
            turn(d,x,-10,14,65,n==10 and j%2==1,a*ease(how*n,j,j+1))
        for j in (-1,1):
            d.line(ivory,5,(j*151,81),(j*151,117),a=a)
            arrow(d,j*68,94,j*151,94,ivory,5,a)
def measure(d,x,y,t):
    with d.group(x,y):
        panel(d,-144,-93,288,188,'e1e4cb/788798/34445a',17)
        panel(d,-126,-77,252,134,'fff1cc/d1bf9c',17)
        ring(d,0,51,107,102,c='60351f',w=4,st=3.50,end=5.92)
        for j in range(11):
            with d.group(0,51,r=(j-5)*.24):
                d.line('473220',4,(0,-108),(0,-87 if j%5==0 else -96))
        with d.group(0,51,r=1.20*(t-1)):
            d.shape('c73428',(0,-98),(7,0),(-7,0))
        pole(d,0,51,13)
        d.oval(aqua if t>0 else ink,-107,73,8)

def wire_pack(d,cx,y,k,left,right,dense,count):
    for i in range(-round(50*left),100+round(50*right)):
        if k==1 and i>=count:continue
        x=cx+3.8*(i-49.5)-.95*dense
        turn(d,x,y,2.85-1.34*dense,58,i<0 or i>=100)
        if 0<=i<100 and dense>.001:
            turn(d,x+1.9,y,1.51,58,True,ease(100*dense,i,i+1))

def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    left=right=1 if k in (3,4,5,6) else 0
    dense=1 if k==7 else 0
    I=1
    probe=0
    f=0
    if k==1:
        right=e('một trăm',.05,.34)-1
    if k==2:
        left=e('năm mươi vòng bên trái',.25,1.56,.29)
        right=e('năm mươi vòng bên phải',.39,1.56,.12)
        I=1-e('Giờ thêm',.22)+e('Bật điện',.75,.25)
    if k==3:f=e('tấm bìa',.70,1.16)
    if k==4:
        left=right=1-e('kéo đoạn phim',.19,1.43)+e('Toàn bộ',.82,1.64)
        f=1
    if k==6:
        left=right=1-e('tháo giúp',.19,1.94)
        dense=e('len vào',.41,3.04,.64)
        I=e('Thử đo',.93,.42)
        f=e('Đặt tấm bìa',.67)
    if k==7:probe=e('kéo đầu đo',.14,1.7)-e('phải đặt dây',.45,1.81)
    if k==8:
        dense=e('Thêm dây',.05,1.77,.08)
        I=1/(1+dense)
    count=100+round(50*left)+round(50*right)+round(100*dense)
    if k==1:count=98+int(u>=e.at('chín mươi chín',.02))+int(u>=e.at('một trăm',.05))
    cm=20+(round(10*(left+right)) if k!=1 else 0)
    if k==1:left=right=0
    # Thước có 19 điểm ảnh mỗi cm. Khung phóng to tách từng vòng.
    cx=494
    y=802 if k in (3,4,6) else 834
    val=(1+dense)*I*(1-probe*.49)
    with vector_layer(img) as d:
        shadow(d,504,1137,418,37)
        for j in (1,-1):
            panel(d,cx+313*j-22,y+12,44,1115-y,'637d8b/284458')
            panel(d,cx+313*j-72,1092,144,49,steel)
        # Lõi giấy trong suốt, đầu dò ở trục.
        panel(d,cx-406,y-54,812,108,'ead9a6/ab8c6e/584e41',22)
        d.oval('9f876c/ffedb7/ae886a',cx+392,y,23,53)
        d.oval('38291f',cx+395,y,16,42)
        if dense in (0,1):
            stamp(d,wire_pack,0,0,args=(cx,y,k,round(50*left)/50,round(50*right)/50,dense,count))
        else:wire_pack(d,cx,y,k,left,right,dense,count)
        if k==3:
            a=e('lần theo dây',.19,6.3)
            x=cx-380+760*a
            d.oval(gold,x,y,54,84,.78,3)
            d.oval(ivory,x,y-56*cos(tau*a*16),9)
        panel(d,cx-380,y-16,761,32,'8c583c',1,.74)
        if k==7:
            for j in range(3):
                d.line(aqua,4,(cx+105,y-32-8*j),(cx+211,y-32-8*j,cx+280+30*j,y-29-44*j,cx+286+42*j,y-101-40*j),a=.73*probe)
        x=cx+190*probe
        panel(d,x,y-10,948-x,20,steel,9)
        panel(d,887,y-31,69,62,'55cbea/2274a8/115077')
        d.oval(aqua,x,y,35,k=3)
        d.oval(aqua,x,y,13)
        d.line(ink,4,(x,y-10),(x,y+10))
        for j in (-1,1):
            t=left if j<0 else right
            X=cx+j*190*(1+t)
            lead(d,[(X,y+51),(X,y+99),(X+j*34,y+126),(X+j*34,1151),(cx+117*j,1151)],red if j<0 else blue,8)
        panel(d,cx-120,1134,240,35,steel,7)
        for j in (-1,1):pole(d,cx+j*110,1150,11)
        if k in (1,2,7,8):
            measure(d,480,1044,val)
            switch(d,758,1037,I if k!=8 else 1,red,.81)
        if k in (1,2,4,6,7,8):
            x1,x2=cx-190*(1+left),cx+190*(1+right)
            panel(d,x1,y-114,x2-x1,31,brass,5)
            for j in range(cm+1):
                d.line('6f4326',3,(x1+j*19,y-91),(x1+j*19,y-(109 if j%5==0 else 101)))
        if k in (3,4,6):
            for j in (-1,1):
                d.line(ivory,5,(cx+j*9.5,y-64),(cx+j*9.5,y+63),(cx+j*164,932),a=f)
            n=5 if k!=6 else 10
            how=e('bạn đếm',.10,1.18) if k==4 else e('mở cửa ra',.76,1.72) if k==6 else f
            zoom(d,n,f,how)
        if k==5:
            h=e('càng xa',.31,2.77,.32)
            x=cx+330*h
            ring(d,x,y,11,59,c=aqua,w=7)
            d.line(aqua,4,(cx,y+22),(cx,1001))
            arrow(d,cx,1001,cx+256/(1+64*h*h)**1.5,1001,gold,10)
            d.oval(gold,cx,1001,8)
            for i in [-1,1]:
                d.line(ivory,4,(cx+9.5*i,y-84),(cx+9.5*i,y-132))
    txt(img,str(count)+' vòng',cx,603,46,gold)
    if k in (1,2,4,6,7,8):txt(img,str(cm)+' cm',cx,y-151,39)
    if k in (3,4,6):txt(img,'1 cm',cx,1103,31,'664326',f)
    if k in (1,2,7,8):
        txt(img,'B',582,1117,27,ivory)
        txt(img,'I' if I>=.99 else 'I/2' if I<=.51 and k==8 else '0' if I==0 else '',757,931,32,aqua)
