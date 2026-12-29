"""Đường cong theo giây thực, lời căn một lần, mặt bàn và các vật nhỏ."""
from functools import lru_cache
from pathlib import Path
from math import sin, cos, pi, atan2, sqrt
from core.visual import Surface, surface, ease, vector_layer
from core.engine import text, blit, F_B
from tools.loi_doc import nhip_chu
from tools.visual_direction import phrase_start

INK='081B2C'
ICE='D8FCFF'
GOLD='FFDA70'
TEAL='6DF0DA'
RED='FF735C'
AZURE='60BBFF'
CHROME='66889C/E1F7FA/38536C'
BRONZE='FFE9AB/D49942/835233'
EGG='FFF7D8'
W='FFFFFF'
BG=Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float t;
uniform int mode;
float mist(vec2 p,vec2 q,vec2 s){
    vec2 d=(p-q)/s;return exp(-dot(d,d));
}
void main(){
    vec2 p=vec2(uv.x,1.-uv.y)*vec2(1080.,1920.);
    float drift=sin(.22*t);
    vec3 ink=vec3(.018,.049,.107);
    vec3 hue=(mode==1)?vec3(.065,.19,.34):(mode==2)?vec3(.17,.16,.32):vec3(.065,.278,.319);
    vec3 c=mix(ink,hue,mist(p,vec2(551.,803.),vec2(749.,545.)));
    c+=vec3(.065,.098,.09)*mist(p,vec2(215.,632.),vec2(320.,399.));
    c+=vec3(.03,.045,.04)*mist(p,vec2(703.,910.),vec2(136.,366.));
    for(int k=0;k<7;k++){
        float j=float(k);
        vec2 center=vec2(mod(j*417.,1140.),726.+224.*sin(33.*j)+11.*drift);
        c+=vec3(.121,.096,.051)*mist(p,center,vec2(17.+mod(39.*j,22.)));
    }
    if(mode<3 && p.y>1055.){
        vec2 q=vec2((p.x-530.)*915./(p.y-427.),p.y);
        float n=noise(q*vec2(.007,.033));
        vec3 acacia=vec3(.305,.142,.082)+vec3(.28,.184,.127)*
            (.31*n+.35*noise(q*vec2(.003,.15))+.111*cos(q.y*.65+n*12.));
        acacia*=.76+.45*mist(p,vec2(214.,1100.),vec2(650.,280.));
        acacia*=.97-.2*exp(-pow(abs(mod(p.y,110.)-2.),2.));
        c=mix(c,acacia,smoothstep(1055.,1105.,p.y));
    }
    c=mix(c,ink,smoothstep(1180.,1450.,p.y));
    c=mix(ink,c,smoothstep(185.,585.,p.y));
    f=vec4(c+.017*(hash(gl_FragCoord.xy)-.5),1.);
}""")

@lru_cache(None)
def marks():
    return nhip_chu(Path(__file__).parent/'voice')

@lru_cache(None)
def onset(k,phrase):
    return phrase_start(marks().get(f'{k:02}',()),phrase)

def frame(img,k,u,D,scene,mode=0):
    def go(phrase,fallback,width=.7,shift=0):
        start=onset(k,phrase)
        start=(fallback*D if start is None else start)+shift
        return ease(u,start,start+width)
    labels=[]
    def tag(s,x,y,size=43,c=EGG,a=1):
        if a>.012: labels.append((str(s),x,y,size,c,a))
    surface(img,BG,t=float(u),mode=int(mode))
    with vector_layer(img) as d:
        scene(d,go,tag,k,u,D)
    for s,x,y,size,c,a in labels:
        blit(img,text(s,F_B,size,(4,17,28)),x+1,y+3,a=a*.82)
        blit(img,text(s,F_B,size,tuple(bytes.fromhex(c))),x,y,a=a)

def mix(a,b,t):
    return a+(b-a)*t

def bounce(x):
    return 1-abs((x%2)-1)

def arrow(d,x,y,X,Y,c=GOLD,w=7,a=1):
    length=((x-X)**2+(y-Y)**2)**.5
    if length<5 or a<.005:return
    with d.group(x,y,r=atan2(Y-y,X-x)):
        h=min(length*.62,3.25*w)
        d.line(c,w,(0,0),(length-.46*h,0),a=a)
        d.shape(c,(length,0),(length-h,.53*h),(length-.7*h,0),(length-h,-.53*h),a=a)

def arc(d,c,x,y,r,ry=None,w=4,start=0,span=2*pi,a=1):
    if a<=0 or span<.005:return
    pts=[(x+r*cos(start+span*j/60),y+(ry or r)*sin(start+span*j/60)) for j in range(61)]
    d.line(c,w,*pts,a=a)

def bead(d,x,y,r,c=GOLD,a=1):
    if r<.25 or a<=0:return
    d.oval(c+'/254465',x,y,r,k=2,a=a)
    d.oval(c,x-r*.09,y-r*.11,r*.83,k=3,a=a)
    d.oval(W,x-r*.32,y-r*.39,r*.27,r*.22,a=.84*a)

def shade(d,x,y,w,h=30):
    d.oval('050E1D',x,y,w,h,k=3,a=.88)

def socket(d,x,y,r=12):
    d.oval(INK,x+2,y+3,r+3)
    d.oval(CHROME,x,y,r)
    d.line('294458',r*.27,(x-r*.6,y+r*.3),(x+r*.6,y-r*.3))

def lamp(d,x,y,r,c,a=1):
    if a<=.01:return
    d.oval(c,x,y,r*3.6,k=3,a=.54*a)
    d.oval(c,x,y,r,a=a)
    d.oval(EGG,x,y,.51*r,a=a)

def therm(d,x,y,val,c=RED):
    # y is centre of a 198 px probe.
    d.line(CHROME,32,(x,y+86),(x,y-100))
    d.oval(CHROME,x,y-100,16)
    d.oval(CHROME,x,y+85,27)
    d.line('193044',18,(x,y+82),(x,y-94))
    d.oval(c,x,y+85,18)
    d.line(c,13,(x,y+86),(x,y+62-147*val))
    for j in range(6):
        d.rect(ICE,x+20,y-88+30*j,10+9*(j%2),3)

def piston(d,x,y,dx,v,t,rate=1,n=24,hot=0):
    # The scale and barrel have a common origin at x, zero volume.
    z=x+dx*v
    shade(d,x+dx*20,y+139,dx*23,34)
    for f in (x+30,x+dx*40-28):
        d.rect('93B6C4/446678/213442',f-16,y+54,32,82,k=1)
        d.rect(CHROME,f-41,y+126,82,12)
    d.rect('142A40/254F5C/18314C',x,y-82,dx*40+28,164)
    d.rect('19516F/27789D/13394F',x,y-77,dx*v,154)
    d.rect('944D38/C56A35/964338',x,y-77,dx*v,154,a=.7*hot)
    for j in range(n):
        px=x+9+(dx*v-18)*bounce(j*.778+t*(.69+.32*sin(j*7))*rate)
        py=y-59+118*bounce(j*.271+t*(.83+.47*sin(j*8))*rate)
        d.oval((GOLD if j%3 else ICE),px,py,6)
    d.rect(CHROME,z+14,y-18,77,36)
    d.rect(CHROME,z+52,y-41,104,82,k=1)
    for j in range(5):d.rect(INK,z+69+j*16,y-31,6,62,a=.5)
    d.rect('07182D/30414F/121D2B',z,y-78,28,156)
    d.rect(CHROME,z+6,y-75,7,150)
    for yy in (-85,79):d.rect(CHROME,x-12,y+yy,dx*40+48,8)
    d.rect(W,x,y-71,dx*40,9,a=.21)
    d.rect(W,x,y+51,dx*40,15,a=.10)
    for j in range(41):
        d.rect(ICE,x+j*dx-1.5,y+79-(19 if j%5==0 else 10),3,19 if j%5==0 else 10)
    for xx in (x-12,x+dx*40+31):
        d.rect(CHROME,xx-6,y-97,17,194,k=1)
def dial(d,x,y,r,v,c=RED,extra=None,limit=300):
    with d.group(x,y,s=r/120):
        d.oval(INK,4,8,125)
        d.oval(CHROME,0,0,122)
        d.oval('F9FAE1/DAE6D5/B5CAC8',0,0,111)
        start=pi*.79
        span=pi*1.42
        for j in range(31):
            with d.group(r=start+span*j/30):
                d.rect(INK,78 if j%5==0 else 89,-1.7,25 if j%5==0 else 13,3.4)
        if limit==300:arc(d,'19AC87',0,0,100,w=13,start=start+span*2/3-.066,span=.132)
        for i,(a,col) in enumerate([(v,c),(extra,TEAL)]):
            if a is None:continue
            with d.group(r=start+span*a/limit):
                d.shape(col,(-20,-7+i*3),(90,-2),(90,2),(-20,7-i*3))
        socket(d,0,0,11)
