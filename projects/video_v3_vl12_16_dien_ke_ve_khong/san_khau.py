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

def meter(d):
    shadow(d,0,105,158)
    panel(d,-178,-117,356,242,'364e60/193243/102036',27)
    panel(d,-168,-109,336,199,'fff8d4/ead49f',21)
    for j in range(-8,9):
        with d.group(0,58,r=.103*j):
            d.rect('283844',-2,-154,4,9 if j%2 else 18)
    for j in (-1,1):
        pole(d,135*j,107,12)
        d.rect('446172',j*103-11,-13,22,5)
    d.rect('446172',100,-22,5,22)
    ring(d,0,-59,7,10,ink,3)
def gauge(d,x,y,q,hide=0.,s=1):
    with d.group(x,y,s=s):
        stamp(d,meter,0,0)
        with d.group(0,58,r=q*.71):
            d.shape('cf3933',(0,-148),(-6,0),(6,0))
        pole(d,0,58,15)
        if hide>.001:
            with d.group(0,-(1-hide)*185,r=-.04):
                d.shape('fffadf/f2dfbc',(-167,-106),(169,-106),(169,80),(93,85),(58,79),(25,84),(-54,80),(-167,89),a=hide)
                d.rect('efb04e',-44,-112,92,32,a=.72*hide)
                d.line('8b604c',8,(-27,-29),(-20,-93,77,-37,7,-3),(0,2,0,18),a=hide)
                d.oval('8b604c',0,38,6,a=hide)
def rod(d,x,y):
    with d.group(x,y):
        shadow(d,-109,63,122,20)
        d.rect('75ceff/2984c3/1f4474',-220,-42,110,86)
        d.rect('ff9b7e/ed4e39/972139',-110,-42,110,86)
        d.rect('ffe9c0',-218,-35,215,6,a=.5)
        d.rect('8e3028',-6,-42,7,86)
def coil(d,x,y,ang=0.,fore=False):
    with d.group(x,y,r=ang):
        for j in range(9):
            for c,w in (('552a28',17),('ee8544',13),('ffcf80',4)):
                ring(d,22*j-86,0,41,110,c,w,st=0 if fore else pi,end=pi if fore else tau)
def set_up(d,x,y,xm,q,hide=0.,s=1,cut=0.,rot=0.,flux=0.):
    with d.group(x,y,s=s):
        shadow(d,222,256,151,22)
        panel(d,105,224,237,41,steel,10)
        lead(d,[(108,118),(16,213,-21,56,-119,-70)],'ff7564',12)
        lead(d,[(342,118),(472,203,303,-135,151+110*cut,-70+cut*60)],'77dfff',12)
        d.oval(gold,151+110*cut,-70+60*cut,10)
        gauge(d,0,-177,q,hide)
        d.line('ffe8ab',5,(-22,48),(-22,259))
        coil(d,222,118,rot)
        if flux>0:
            d.oval(aqua,199,118,34,108,a=.6)
            for j in range(-3,4):
                arrow(d,xm,118+10*j,370,118+31*j,aqua,5,ease(flux-abs(j),-.33,.20))
        rod(d,xm,118)
        coil(d,222,118,rot,True)
        if hide>0.01 and xm== -22:
            ring(d,xm,118,60,60,gold,6,.65)
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    q,hide,xm,cut,rot,flux=0.,0.,-22.,0.,0.,0.
    if k==1:hide=1
    if k==2:
        hide=1-e('Bỏ tờ giấy',.03)
        q=1-e('lùi lại',.41)+e('đẩy nó',.61,.78)
        xm-=198*(e('lùi lại',.41)-e('đẩy nó',.61,1.95))
    if k==3:
        start=e('đẩy tiếp',.05,1.65)
        back=e('rút nam châm',.38,1.48)
        q=1-e('giữ yên',.22)-back
        xm+=306*(start-back)
    if k==4:q=-1+e('chờ kim',.33,.72)
    if k==5:
        xm=-179+237*(e('tiến lại gần',.46,2)-e('Rút ra',.65,2))
        flux=.6+3.15*(xm+179)/237
        q=sin(pi*e('tiến lại gần',.46,2))-sin(pi*e('Rút ra',.65,2))
    if k==6:
        a=e('từ vạch xa',.48,2);b=e('Làm lại',.63,.71);c=e('nửa giây',.7,.5)
        xm=-186+164*(a-b+c);q=.42*sin(a*pi)-.42*sin(b*pi)+sin(c*pi)
    if k==7:
        cut=e('tháo một đầu',.52,.45)
        xm=-191+206*e('đẩy nam châm',.58,1.27)
    if k==8:
        cut=1-e('Nối đầu dây',.18)
        t=e('xoay nghiêng',.44,5.46)
        rot=t*.83;q=-sin(t*pi)**.54
        hide=e('che kim',.69)
    with vector_layer(img) as d:
        if k in (3,4) and u>=e.at('hai bức ảnh' if k==3 else 'Đủ cả ba',.66):
            for j in range(2+(k==4)):
                n=2+(k==4);x=520+(j-(n-1)/2)*(440 if n==2 else 291)
                with d.group(x,840,s=.48 if n==2 else .34):
                    panel(d,-418,-483,836,960,'d0e2d8/8ab0bd',18)
                    set_up(d,0,0,-22,[1,-1,0][j],0,1.)
                    if k==4 and u>e.at('ngay trước',.89):
                        rod(d,-22+[-122,122,0][j],375)
        else:
            set_up(d,534,865,xm,q,hide,(.83+.11*ease(u,.1,.72*D) if k==1 else .94),cut,rot,flux)
            if k==1:
                ring(d,740,974,138,128,gold,4,e("Một cuộn dây",.51)-e("Hai đầu dây",.64))
            if k==6:
                d.rect(gold,356,926,4,170)
                arrow(d,362,1134,505,1134,aqua,8)
            if k==7:
                ring(d,677+103*cut,799+56*cut,44,c=gold,a=cut)
            if k==8 and hide>.88:
                arrow(d,225,1120,462,1120,gold,10,e('thêm tấm ảnh',.88))
    if k==6:
        txt(img,'2 s',237,738,41,gold,a)
        txt(img,'0,5 s',226,806,41,aqua,c)
    if k==7:
        txt(img,'×4',245,757,56,gold,1-cut)
        txt(img,'U',190,756,45,gold,1-cut)
