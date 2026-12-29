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

def stacked(d):
    shadow(d,525,1091,304)
    for j in range(5):
        x=266-j*3;y=664+4*j
        panel(d,x,y,540,402,'385160/132a3d',14)
        panel(d,x,y,536,396,'acc1c4/71888d/3f5367',14)
        panel(d,x+73,y+66,390,264,'122738/1d5055',8)
    for x in (288,763):
        for y in (712,1044):pole(d,x,y,15)
def sine(d,x,y,w,col,t,constant=False):
    d.line(col,6,*[(x+i*w/55,y-(0 if constant else 24*sin(i/55*tau+t))) for i in range(56)])
def winding(d,x,y,c,n):
    panel(d,x-72,y-16,144,264,'97664a/5f3e2c',16)
    for i in range(n):
        yy=y+(228/n)*i
        d.line('091c28',185/n,(-70+x,yy-4),(70+x,yy+8))
        d.line(c,156/n,(-70+x,yy-4),(70+x,yy+8))
        d.line(ivory,37/n,(-66+x,yy-7),(63+x,yy+5),a=.45)
    for yy in (y-13,y+226):
        panel(d,x-79,yy,158,16,brass,6)
def bulb(d,x,y,a=1):
    d.oval('ffcc4f',x,y,139,146,k=3,a=a*.66)
    panel(d,x-30,y+51,60,65,steel,10)
    for j in (58,76,94):d.rect(ink,x-29,y+j,58,5)
    d.shape('b2e1eb/538690',(x-24,y+56),(x-136,y-86,x+122,y-110,x+24,y+56),a=.8)
    d.shape('fffac7/ffd34f',(x-24,y+56),(x-136,y-86,x+122,y-110,x+24,y+56),a=a)
    d.line('8c602d',4,(x-17,y+55),(x-21,y-7),(x,y+7),(x+17,y-7),(x+17,y+55))
    d.oval('fff5d5',x,y,37,a=a*.92,k=3)
    d.oval('ffffee',x-28,y-30,11,17,a=.69)
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    active=1
    if k==4:active=e('Bóng đèn',.85)
    if k in (5,6):active=0
    if k==7:active=e('mười hai vôn',.17)
    dc=e('đứng yên',.19)-e('đổi chiều liên tục',.81) if k==8 else 0
    if k==8:active=1-dc
    flick=sin(3.2*u)*(1-dc)+dc
    n=12 if k<=4 or k==8 else (6 if k==5 and u>e.at('một trăm vòng',.68) else 24 if k in (6,7) else 12)
    with vector_layer(img) as d:
        stamp(d,stacked,0,0)
        if k<=2:
            cover=1-e('tháo vỏ',.90,.98) if k==2 else 1.
            if cover>.01:
                panel(d,245,632,557,481,'466776/2c4355/172738',28,cover)
                for xx in (281,756):
                    panel(d,xx-69,706,138,311,steel,14,cover)
        for j,x in enumerate((292,756)):
            c='397bbc/92eaff/2771b1' if not j else 'c13432/ff8b55/bd2028'
            C=blue if not j else red
            X=148 if not j else 900
            y=841
            muted=0.36 if (k==1 and j==0) or (k==2 and j==1) else 1.
            if j and k in (5,6):y=862
            lead(d,[(x,740),(X,722,X,724,X,y-45)],C,13,muted)
            lead(d,[(x,972),(X,1040,X,988,X,y+64)],C,13,muted)
            stamp(d,winding,0,0,args=(x,744,c,n if j else 12))
            if j==0:
                d.oval(ink,X,y+8,63)
                ring(d,X,y+8,62,c=blue,w=6)
                sine(d,X-45,y+10,90,aqua,3.2*u,dc>.6)
            elif k in (5,6):
                panel(d,844,804,117,129,steel,12)
                panel(d,851,813,103,64,ink,9)
                pole(d,874,904,11);pole(d,922,904,11)
                bulb(d,512,867,0)
            else:bulb(d,902,818,active*(.92+.08*abs(flick)))
            if (j and k==1) or (not j and k==2):
                progress=.07*ease(u,3.1,6.2)+.83*ease(u,6.2,9.)+.1*ease(u,9.,10.5)
                if k==1 and u>e.at('thêm một vòng',.81):progress=e('thêm một vòng',.81,2.4)
                pts=[(X,800),(X,740),(x+60,740)]
                for m in range(12):pts.extend([(x-63,744+m*18),(x+66,753+m*18)])
                pts.extend([(x,972),(X,971),(X,912)])
                pos=progress*(len(pts)-1)
                a=min(len(pts)-2,int(pos))
                xx,yy=[pts[a][r]+(pts[a+1][r]-pts[a][r])*(pos-a) for r in (0,1)]
                if a>0:d.line('f8ffac',4,*pts[:a+1],a=.68)
                d.oval(gold,xx,yy,48,a=.75,k=3)
                d.oval(ivory,xx,yy,13)
                with d.group(xx,yy,r=-.59):
                    d.shape('f6dfb7',(0,0),(-10,-29),(10,-29))
                    d.rect(C,-10,-121,20,94)
                    d.rect(steel,-10,-130,20,12)
        if k>=3:
            a=e('đường màu vàng',.49) if k==3 else 1
            for j in (-1,1):
                y=879+j*163
                arrow(d,522+j*143*flick,y,522-j*143*flick,y,gold,9,a)
                x=524+j*232
                arrow(d,x,876-j*83*flick,x,876+j*83*flick,gold,8,a)
            d.line(gold,5,(290,758),(290,710),(756,710),(756,1043),(291,1043),(291,758),a=a*.64)
        if k==4:
            for j in range(3):
                q=e('Mỗi vòng xuất',.56,1.4)-j*.27
                if q>0:arrow(d,468,820+52*j,582,820+52*j,red,10,min(1,4*q))
        if k==7:
            sine(d,423,877,192,gold,3.2*u)
            sine(d,423,893,192,red,3.2*u)
    if k>=5 and k!=8:
        txt(img,'6 V',262,610,51,blue)
        txt(img,'200',294,1138,38,ivory)
        txt(img,str(n*200//12),756,1138,38,ivory)
        if k in (5,6):
            if k==6 or u>e.at('ba vôn',.76):
                txt(img,'12 V' if k==6 else '3 V',903,845,31,aqua)
        if k==7:
            txt(img,'12 V',750,610,51,red)
            if u>e.at('nửa ampe',.57):
                txt(img,'0,5 A',753,819,39)
                txt(img,'1 A',292,819,39)
            if u>e.at('sáu oát',.86):
                txt(img,'6 W',519,963,43,gold)
