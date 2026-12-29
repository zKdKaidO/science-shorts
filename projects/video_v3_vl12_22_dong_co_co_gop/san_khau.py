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


def fan(d,a,m,air,loose):
    with d.group(374,786):
        shadow(d,0,350,265)
        panel(d,-33,46,66,288,steel)
        panel(d,-179,305,358,56,'86dcca/298492/10374a',20)
        switch(d,-114,332,m,red,.32)
        ring(d,0,0,228,c=ink,w=27)
        ring(d,0,0,228,c=steel,w=14)
        for i in range(4):
            with d.group(r=i*pi/2+.36):
                d.line('498696',11,(0,0),(221,0))
        for i in range(3):
            with d.group(r=a+tau*i/3):
                d.shape('befee0/3bc3c1/176980',(0,-29),(65,-163,202,-124,200,-39),(199,48,103,30,0,30))
                d.shape('b7f9eb',(18,-39),(97,-155,182,-87,195,-54),(159,-92,91,-109,18,-39),a=.6)
                if i==0:d.oval(red,160,-42,21)
        d.oval(steel,0,0,53)
        pole(d,0,0,23)
        if loose:
            for j in range(2):
                ring(d,206+55*j,329,42,35,c=copper,w=19,st=pi*.58+j*pi,end=pi*1.42+j*pi)
    if air>0:
        for i in range(4):
            with d.group(586+102*((a/pi*.18+i*.37)%1),691+i*79):
                d.line('c7fdff',6,(0,0),(70,-21,79,90,160,77),a=air*.65)
    shadow(d,811,1139,105,17,.65*(1-air))
    with d.group(799+268*air,1108-491*air,r=air*6.1-.13):
        d.shape('fffdd9/fcc776',( -81,-23),(61,-31),(88,28),(-57,23))
        d.shape('ea8653',(-81,-23),(-56,24),(-75,17))
        d.line('bc7e4a',4,(27,-12),(62,2))
        d.line('bc7e4a',4,(28,-2),(63,12))

def poles(d):
    shadow(d,523,1133,396)
    for j,c in ((-1,'ffb370/f25246/8a2039'),(1,'96f9fd/428be1/144478')):
        panel(d,521+349*j-69,682,138,365,c,19)
        panel(d,521+304*j-23,708,46,314,'f6ede3/899da5/546877',9)
    for h in (759,862,965):
        arrow(d,255,h,789,h,ivory,5,.40)

def rotor(d,a,q,paint=1,scale=1,wheel=0,center=(521,862)):
    with d.group(*center,s=scale):
        if wheel>0:ring(d,0,0,159,c='3c5967/283243/131d2b',w=51,a=wheel)
        with d.group(r=a):
            panel(d,-171,-16,342,32,copper)
            if wheel>0:d.line(steel,25,(0,0),(0,158),a=wheel)
        for j,c in ((1,red),(-1,blue)):
            x,y=-159*cos(a)*j,-159*sin(a)*j
            d.oval(copper,x,y,41)
            d.oval(c,x,y,40,a=paint)
            spot(d,x,y,27,q*j)
        d.oval(steel,0,0,47)
        pole(d,0,0,24)
def forces(d,a,q,show=1):
    for i in (1,-1):
        x,y=521-i*159*cos(a),862-i*159*sin(a)
        if abs(q)>.1:arrow(d,x,y-40*i*q,x,y-132*i*q,gold,11,show)
def split(d,a,z,ch,wire,q,multi=False):
    with d.group(521,861):
        with d.group(r=a):
            d.oval(ink,0,0,106)
            count=6 if multi else 2
            for j in range(count):
                b=pi+tau*j/count
                with d.group(0 if multi else (2*j-1)*111*(1-z),0,r=b):
                    ring(d,0,0,86,c=copper,w=58,st=-pi/count+.064,end=pi/count-.064)
                    ring(d,0,0,111,c='ffcd8a',w=4,st=-pi/count+.064,end=pi/count-.064)
                    d.oval(ink,85,0,16)
                    c=(red if j==0 else blue) if not multi else (red,blue,gold)[j%3]
                    d.oval(c,85,0,12)
                    if not multi:
                        lead(d,[(74,-24),(79,-69),(129,-120),(157,-107)],c,11,wire)
                        if wire>.6:spot(d,157,-107,25,-q if j else q,c)
            pole(d,0,0,42)
        for j in (-1,1):
            c=red if j<0 else blue
            x=j*(115+121*(1-ch))
            lead(d,[(j*300,157),(j*300,0),(x,0)],c,16,ch)
            if ch>.01:
                panel(d,x-(107 if j<0 else 0),-28,107,56,'99acb0/4c606c/203242',7,ch)
                panel(d,x+(-12 if j<0 else 0),-26,12,52,'b0c7bd',4,ch)
                d.oval(gold,x,0,62,a=.76*abs(q)*ch,k=3)
        for j in (-1,1):
            lead(d,[(j*300,157),(j*300,257),(j*135,257)],red if j<0 else blue,16,ch)
        panel(d,-141,219,282,76,'485467/223045/101929',10,ch)
        panel(d,-147,217,85,80,brass,10,ch)
        for j in (-1,1):d.line(ivory,7,(103*j-15,257),(103*j+15,257),a=ch)
        d.line(ivory,7,(-103,242),(-103,272),a=ch)

def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    with vector_layer(img) as d:
        if k==1:
            start=e.at('Bật điện',.3)
            t=max(0,u-start)
            a=pi*.5*(1-exp(-.44*t)*(cos(2*t)+.22*sin(2*t)))
            fan(d,a,float(0<t<7),0,1)
        if k in (2,3,4,5):
            poles(d)
            if k==2:
                a=.71*e('Quay được rồi',.91,1.4,1)
                q=e('Dòng điện',.38,.42)
                rotor(d,a,q,0,wheel=e('vô lăng',.75))
                forces(d,a,1,e('đẩy bên trái lên',.57))
            elif k==3:
                a=pi*.5*ease(u,e.at('Nó đi từ',.32)-.22,e.at('đúng đỉnh',.46))
                rotor(d,a,1,e('sơn cạnh',.04))
                for i in range(-9,10):
                    d.line(gold,5,(521,862+i*26),(521,873+i*26),a=e('kéo dài',.56))
                forces(d,a,1)
            elif k==4:
                a=pi*.5+1.08*e('qua được đỉnh',.13,2.34,.76)-.22*e('hãm mình',.79,2.3)
                rotor(d,a,1)
                forces(d,a,1)
                x,y=521-159*cos(a),862-159*sin(a)
                arrow(d,x+45,y+11,x+45+105*sin(a),y+11-105*cos(a),aqua,10,e('đi xuống',.40))
            else:
                # Các lần gạt cuối dồn vào nhau, trục vẫn đi qua phương thẳng đứng.
                words=[('Gạt',.32),('Gạt nữa',.61),('gạt gạt',.66),('Gạt bạn',.70)]
                times=[0.]
                for w,p in words:times.append(max(times[-1]+.34,e.at(w,p)))
                times.append(D+.01)
                n=min(4,sum(t<=u for t in times[1:-1]))
                offset=(u-times[n])/max(.01,times[n+1]-times[n])
                a=(.5+n-1+offset)*pi if n else .5*pi*offset
                q=(-1)**n
                if n==4:a=3.5*pi+pi*(1-exp(-.64*(u-times[n]))*cos(3.6*(u-times[n])))
                rotor(d,a,q)
                forces(d,a,q)
                switch(d,855,1082,q,s=.93)
        if k==6:
            split(d,0,e('ôm hai mảnh đồng',.38,1.35),e('hai miếng',.68,1.25),e('mỗi mảnh',.55),1)
        if k==7:
            a=pi*e('Quay nửa vòng',.34,2.12,.23)+tau*e('đúng lúc',.68,4.2)
            q=0 if abs(cos(a))<.085 else (1 if cos(a)>0 else -1)
            split(d,a,1,1,1,q)
        if k==8:
            t=max(0,u-e.at('lắp cánh quạt',.66))
            if t<=0:
                a=pi*.5+7*e('đẩy tiếp',.60,2.26,1.57)
                add=e('cuộn dây',.37,.93)
                poles(d)
                for j in range(1,3):
                    if add>.01:rotor(d,a+j*pi/3,1 if cos(a+j*pi/3)>0 else -1,.44,add)
                rotor(d,a,0 if abs(cos(a))<.03 else (1 if cos(a)>0 else -1))
                if add>.46:
                    with d.group(521*(1-.36),861*(1-.36),s=.36):
                        split(d,a,1,0,0,1,True)
            else:fan(d,10*(t-1+exp(-t)),ease(t,.14,.49),e('mẩu giấy',.91,1.6,.89),0)
    if k in (2,3,4,5) or (k==8 and u<=e.at('lắp cánh quạt',.66)):
        txt(img,'N',163,862,60)
        txt(img,'S',880,862,60)
