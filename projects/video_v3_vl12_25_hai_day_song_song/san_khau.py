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


def frame(d,distance,deflect,ql,qr,flash,force):
    shadow(d,530,1146,343)
    panel(d,213,1100,625,59,'617c94/244262/0a222b')
    for x in (235,820):
        panel(d,x-13,617,26,490,steel)
        pole(d,x,1087,14)
    for y in (596,1025):
        panel(d,208,y,638,46,steel)
        for x in (235,820):pole(d,x,y+21,15)
    for j,c,q in ((-1,blue,ql),(1,red,qr)):
        x=525+j*distance
        X=x-j*deflect
        pts=[(x-j*deflect*sin(pi*i/32),628+410*i/32) for i in range(33)]
        d.line(ink,24,*pts)
        d.line(c,17,*pts)
        d.line('e9fff4',4,*pts,a=.67)
        for y in (621,1049):
            panel(d,x-34,y-32,68,63,'dfb471/75533d',12)
            d.oval(c,x,y,18)
            pole(d,x,y,12)
        if abs(q)>.08:
            arrow(d,X+j*44,822+q*84,X+j*44,822-q*84,c,11,min(1.,abs(q)))
        if flash>0:d.line(c,5,(x,658),(x,1020),a=.5*flash)
        if force:
            arrow(d,X-j*9,842,X-j*(9+force),842,aqua,8)
        lead(d,[(x,1067),(x,1116),(525+j*346,1116),(525+j*346,974)],c,12)
        switch(d,525+j*346,898,q,c,.97)

def grasp(d,x,y,s):
    with d.group(x,y,s=s):
        skin='ffdfae/dc9666/aa5c48'
        panel(d,-57,18,112,120,'7dcddb/3284af',20)
        d.oval(skin,-4,-10,87,102)
        for j in range(4):
            with d.group(-41+28*j,43-13*j,r=-.44):
                panel(d,-22,-72,43,107,skin,19)
                d.oval('ffcf9e',-2,-58,15,10)
        d.oval(skin,-40,28,45,43)
        d.oval('fae0b1',-42,21,27,22)
        d.oval('fff6d7',-44,17,19,8)
def left_hand(d,x,y,s):
    with d.group(x,y,s=s):
        skin='ffe1ae/d9906b/9b574b'
        panel(d,-84,-112,175,128,'9ec2cf/5583a1',26)
        panel(d,-99,-51,199,129,skin,42)
        panel(d,-213,5,171,54,skin,24)
        for i in range(4):
            x=-70+46*i
            d.oval(skin,x,65,25,33)
            d.oval('ffdfbf',x,56,16,20)
            d.oval('ffeddb',x,52,9,9)
        arrow(d,-75,32,-200,32,aqua,8)
        arrow(d,0,179,0,97,gold,8)

def draw(img,k,u,D):
    bench(img,u)
    e=Beat(k,u,D)
    ql=qr=1.
    flash=0
    with vector_layer(img) as d:
        if k in (1,2,7,8):
            d0=136
            bend=34
            F=0
            if k==1:
                ql=e('gạt lên trước',.47,.27)
                qr=e('bạn cũng gạt lên',.74,.32)
                bend*=e.spring('Nhìn cái khe',.79)
            if k==2:
                qr=1-2*e('gạt xuống đi',.04,.39)+2*e('hai nút về',.21,.41)
                bend*=1-2*e.spring('tránh nhau',.12)+2*e.spring('Lại hút nhau',.31)
                flash=1.
            if k==7:
                # Khung đầu cho thấy kết quả đổi lần hai, rồi đặt lại hai công tắc.
                ql=qr=-1+2*e('cùng hướng lên',.58,.37)-2*e('ba gạt',.72,.28,-.2)
                flash=.7
            if k==8:
                off=e('tăng dòng điện',.20,.34)
                close=e('lại gần',.34,1.64)
                on=e('vừa bật',.87,.28)
                ql=qr=-1+off-on
                d0=136-68*close
                bend=34*(1-off)
                F=27*(1-off)+54*on
            frame(d,d0,bend,ql,qr,flash,F)
            if k==8:
                for j in (-1,1):
                    x=525+j*d0
                    d.line(ivory,4,(x,679),(x,721))
                    arrow(d,525+27*j,699,x,699,ivory,6)
        elif k in (3,4,5,6):
            x,Y,z=326,865,689
            if k==3:qr=1-e('tắt bên đỏ',.07,.34)
            if k==4:qr=e('bật dòng điện',.72,.41)
            if k==6:
                qr=1-2*e('nút đỏ xuống',.14,.28)
                ql=1-2*e('nút xanh xuống',.74,.28)
            if k==3:
                s=e('từ trên xuống',.18,.71)
                if s<.5:
                    frame(d,136,0,ql,qr,0,0)
                    return
                g=e('ngón cái',.49)
                if g>.02:grasp(d,731,724,g*.82)
                y=e('khum quanh',.68)
                for j in range(1,4):loop(d,x,Y,63+44*j,63+44*j,gold,u,True,y)
            if k==4:
                z=x+363
                fade=1-e('một mũi tên',.51,1.3)
                for j in range(1,3):loop(d,x,Y,103*j,103*j,gold,u,True,fade)
                ring(d,x,Y,363,c=gold,w=5,st=-.82,end=.82,a=fade)
            if k>=4:
                arrow(d,z,Y-54*ql,z,Y-206*ql,gold,11,1 if k!=4 else e('từ trường',.29))
            if k==5:
                h=1-e('Đổi vai',.66)
                left_hand(d,574-46*h,661,h*.73+.001)
                b=e('Sang trái',.5)
                r=e('dây trái cũng',.82)
                arrow(d,z-53,Y,z-166,Y,aqua,12,b)
                arrow(d,x,Y+53,x,Y+206,gold,11,1-h)
                arrow(d,x+53,Y,x+166,Y,aqua,12,r)
            if k==6:
                arrow(d,z-53*ql*qr,Y,z-161*ql*qr,Y,aqua,11,abs(ql*qr))
                arrow(d,x+53*ql*qr,Y,x+161*ql*qr,Y,aqua,11,.5*abs(ql*qr))
            for j,c,q in ((x,blue,ql),(z,red,qr)):
                d.oval(c,j,Y,53)
                d.oval(copper,j,Y,45)
                spot(d,j,Y,31,q)
                switch(d,172 if j==x else 854,1084,q,c,.83)
    if k==8:txt(img,'d/2' if close>.66 else 'd',525,697,32,ivory)
