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

def scale(d):
    shadow(d,496,1141,326,31)
    panel(d,215,975,564,165,'8295aa/385068/102334',25)
    panel(d,228,954,537,85,steel,22)
    panel(d,294,1045,381,79,'112937/081e23',15)
    d.oval('82edc8',719,1085,21)
    d.oval('eaffdd',714,1079,9)
    d.rect('1d3545',329,934,347,39)
    d.oval('3a5664',495,945,318,48)
    d.oval('b1c8d2/e7f9fc/7192a8',495,924,320,43)
    ring(d,495,924,300,36,'d1fdff',3)
def magnet(d):
    shadow(d,495,920,209)
    panel(d,285,868,420,65,'a9c4d1/5a7e90/304a67',15)
    for j,c in enumerate(('ff9981/f53f36/932338','89dafa/259dea/214673')):
        x=285+315*j
        panel(d,x,689,105,233,c,9)
        d.shape(c,(x,690),(x+25,669),(x+128,669),(x+105,690))
        d.shape('233e56',(x+105,690),(x+128,669),(x+128,891),(x+105,921),a=.74)
        d.rect('ffffff',x+10,708,6,194,a=.27)
        d.rect(steel,x,858,105,46)
        pole(d,x+52,882,11)
    ring(d,321,683,29,30,'c1dfde',10,st=pi,end=tau)
def stand(d,hi):
    shadow(d,864,1143,96,19)
    panel(d,776,1104,174,41,steel,13)
    d.rect(steel,852,593,35,520,k=1)
    d.rect('3d5164',462,580,465,38)
    d.rect(steel,462,578,465,21)
    for x in (493,868):
        panel(d,x-26,565,53,63,'83a8bc/355264',10)
        pole(d,x,596,16)
    d.rect('6592a1',479,620,34,150)
    lead(d,[(493,709),(493,783)],copper,16)
    d.line(aqua,9,(495,667),(495,599),(867,599),(867,1117),a=.86*hi)
    if hi>.01:arrow(d,866,974,866,1102,aqua,13,hi)
def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    q,stretch,hi,F,L,rot=0.,0.,0.,0.,0.,0.
    if k==1:q=-e('bật điện',.57)
    if k==2:
        q=-1+e('Tạm tắt',.03,.35)
        stretch=e('Kéo lên',.3,.96)-e('thả chậm',.69,.86)+e('Giờ kéo',.83,.83)
    if k==3:
        stretch=1-e('tháo nó',.53,.73)
        q=-e('Bật điện',.65);F=e('vật nào',.81)*.54
    if k==4:q=-1;F=e('đẩy đoạn dây xuống',.58);L=e('đẩy đoạn dây xuống',.58)
    if k==5:q=-1;F=L=1;hi=e('lần theo',.32)
    if k==6:q=-1+2*e('đảo chiều',.14);F=L=1
    if k==7:
        q=1
        longer=e("hoặc tăng",.3)-e("Muốn biết riêng",.52)
        F=L=1+e("lớn gấp đôi",.2)-e("Muốn biết riêng",.52)
    if k==8:
        rot=e('xoay đoạn dây',.34,1.7)
        q=1-.5*e('một ampe',.17)-.5*e('xoay đoạn dây',.34,.21)
        F=L=1
    with vector_layer(img) as d:
        stamp(d,scale,0,0)
        stand(d,hi)
        stamp(d,magnet,0,0)
        for y in (711,781,853):
            arrow(d,419,y,590,y,'75dcff',5,.66)
        if rot>.002:
            lead(d,[(487-71*rot,783+12*(1-rot)),(499+80*rot,783-12*(1-rot))],copper,17)
            arrow(d,425,783,576,783,ivory,7,1 if rot>.96 else 0)
        if rot<.99:spot(d,494,783,23*(1-rot),q,copper.split('/')[0])
        if k in (2,3):
            a=e('móc giúp',.11,.46) if k==2 else 1-e('tháo nó',.53)
            top=610-28*stretch
            if a>.001:
                d.line(gold,7,*[(321+18*sin(tau*6*i/65),top+(655-top)*i/65) for i in range(66)],a=a)
                d.line(steel,9,(321,top),(321,top-12),(295,top-27,280,top-19),a=a)
                panel(d,257,top-43,98,36,'ffdebb/f2b583/ab5e45',17,a)
                arrow(d,248,821,248,815-130*stretch,aqua,11,a)
                arrow(d,217,top,217,top+101*stretch,gold,10,a)
        if F>.001:
            arrow(d,538,783,538,783-86*q*min(1.38,F),gold,11,F)
            arrow(d,249,799,249,799+86*q*min(1.38,L),red,11,L)
        if k==7:
            d.line(gold,4,(475,802),(416,885),(423,885),a=e("năm xăng",.72))
            if e("Kết quả",.81)<.1:
                panel(d,230-60*longer,570,120+120*longer,14,copper,6)
                for j in (-1,1):
                    d.line(ivory,4,(290+j*60*(1+longer),559),(290+j*60*(1+longer),593))
        if k>=7:panel(d,116,950,205,82,'1a3644/112130',12)
    txt(img,'N',341,778,40)
    txt(img,'S',653,778,40)
    val=2*(q-stretch)*(F if k==7 else 1)
    txt(img,f'{val:+.1f} g'.replace('.',',').replace('-', '−') if abs(val)>=.05 else ('—' if k==1 and u<e.at('bấm nút',.16)+.3 else '0,0 g'),487,1080,53,aqua)
    if k==6:txt(img,'≈ 0,02 N',237,597,44,gold,e('hai phần trăm',.81))
    if k==7:
        txt(img,'5 cm',495,878,29,ivory,e('năm xăng',.72))
        txt(img,'≈ 0,20 T',248,592,42,gold,e('Kết quả',.8))
        txt(img,('4 A' if F-longer>1.51 else '2 A'),218,990,40,aqua)
        txt(img,'2L' if longer>.5 else 'L',290,617,31,gold,1-e('Kết quả',.81))
    if k==8:
        txt(img,'2 A' if u<e.at('một ampe',.17) else ('0 A' if .02<rot<.96 else '1 A'),218,990,40,aqua)
