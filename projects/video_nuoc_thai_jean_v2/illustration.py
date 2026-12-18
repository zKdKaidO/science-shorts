"""Đạo cụ, máy quay và ánh sáng riêng cho câu chuyện dòng kênh."""
from math import sin, cos, pi, tau
from functools import lru_cache
import numpy as np
from core.visual import (vector_layer, Pen, Surface, surface, ease as E,
                         Mesh3D, lighting, look_at)
from core.engine import text, blit, size_of
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula
from . import visuals as G

ink='081f35'
sun='ffce69'
mint='8dffde'
snow='fff5dc'
red='ff7655'
# Ánh nước khúc xạ, vệt sáng mặt sóng và hạt phim, y gốc trên.
WATER=Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float tm,dim,violet;
void main(){
    vec2 p=vec2(uv.x,1.-uv.y);
    float w=p.x+.22*p.y+.017*sin(29.*p.y+tm)+.006*sin(54.*p.y-tm*1.7);
    float r=noise(vec2(w*13.,tm*.38))+.32*noise(vec2(w*52.,tm*.54));
    float v=sat(1.-p.y*1.22);
    float a=pow(v,1.9)*(1.-dim*.95);
    vec3 c=mix(vec3(.017,.066,.145),vec3(.035,.51,.58),v*v);
    c+=a*(.12+pow(r,3.))*vec3(.26,.58,.5);
    float rim=noise(vec2(w*9.,p.y*108.-tm*.37));
    c+=vec3(.27,.71,.68)*pow(rim,4.)*(1.-smoothstep(.06,.28,p.y));
    c=mix(c,vec3(.063,.092,.146)+r*.025,dim*.84);
    c=mix(c,vec3(.17,.07,.5)*(.3+v)+.035*r,violet);
    c*=1.-.61*dot(p-.5,p-.5);
    c+=.023*(hash(floor(p*vec2(1080,1920)))-.5);
    f=vec4(c,1.);
}""")

def sea(img,t,dim=0,violet=0):

    surface(img,WATER,tm=float(t),dim=float(dim),violet=float(violet))

@lru_cache(96)
def drawing(fn,args):
    p=Pen((1080,1920))
    fn(p,*args)
    return np.concatenate(p.batch)

def put(d,fn,x,y,s=1,r=0,sy=None,a=1,args=()):
    if a<=0 or s==0:return
    with d.group(x,y,r,s,sy):
        q=drawing(fn,args).copy()
        m=d.mat.astype('f4')
        x0,y0=q[:,0].copy(),q[:,1].copy()
        for j in range(2):
            q[:,j]=m[j,0]*x0+m[j,1]*y0+m[j,2]
        if a<1:q[:,13]*=a
        d.batch.append(q)

ring=np.linspace(0,tau,13)
ring=np.stack([np.cos(ring),np.sin(ring)],1)
dot=np.stack([ring[1:]*0,ring[1:],ring[:-1]],1).reshape(-1,2)
def dots(d,c,x,y,r,a=1,ry=None):
    circles=np.stack(np.broadcast_arrays(x,y),-1).reshape(-1,1,2)
    radii=np.stack(np.broadcast_arrays(r,r if ry is None else ry),-1).reshape(-1,1,2)
    d.paint((circles+dot*radii).reshape(-1,2),c,a)

def word(img,s,x,y,n=40,c=snow,a=1,width=880):
    if a<=0:return
    im=text(s,BV_XBOLD,n,tuple(bytes.fromhex(c)))
    blit(img,im,x,y,min(1,a),min(1,width/size_of(im)[0]))

def cap(img,t,pd):
    # Giữ cả nhịp nảy đầu cụm trong vùng an toàn.
    for i,(s,t0,t1) in enumerate(pd):
        end=pd[i+1][1] if i+1<len(pd) else t1+.6
        if t0-.035<=t<end-.035:
            im=G.phu_de_can(G._gon(s),58)
            p=min(1,(t-t0+.035)/.22)
            scale=min(1+.12*(1-p)**3,910/size_of(im)[0],256/size_of(im)[1])
            blit(img,im,540,1355,min(1,3*p),scale)
            break

def pill(d,c,x,y,w,h,a=1):
    d.rect(c,x-w/2+h/2,y-h/2,w-h,h,a)
    for z in [-1,1]:d.oval(c,x+z*(w-h)/2,y,h/2,a=a)

def tag(img,s,x,y,w=380,c=snow,a=1,n=39):
    if a<=0:return
    with vector_layer(img) as d:pill(d,ink,x,y,w,n+39,a)
    word(img,s,x,y,n,c,a,w-20)

def flash(d,x,y,s=1,c=snow):
    with d.group(x,y,s=s):
        d.shape(c,(0,-36),(4,-4,26,0),(5,3,0,36),(-4,4,-26,0),(-4,-4,0,-36))

def halo(d,x,y,r,c='37e7de',a=.4):
    d.oval(c,x,y,r,r,a,k=3)

def bubble(d,x,y,r,c='82f6ff',a=1):
    d.oval(c,x,y,r,a=.52*a)
    d.oval('0a4564/0e7991',x,y-r*.03,r*.9,a=.82*a)
    d.oval('eaffff',x-r*.31,y-r*.43,r*.28,r*.17,a=.86*a)
    d.oval(c,x+r*.35,y+r*.38,r*.13,a=.8*a)

def dust(d,t,amount=1):
    i=np.arange(82)
    dots(d,'baf3e6',((i*117.1+50*np.sin(i+t))%1140)-30,
         ((i*307-30*t)%1900),1.8+2*np.sin(i*18)**2,.28*amount)

def frond(d,f):
    c=('0b415b/07253a','2dafa1/0b536a','167b78/051628')[f]
    d.line(c,11,(0,0),(-55,-186,45,-350,0,-514))
    for i in range(12):
        x=13*sin(i*.6-2)
        with d.group(x,-36-i*41,r=(-1)**i*(.85-i*.04),s=1-i*.042):
            d.shape(c,(0,0),(-84,-83,-8,-134,0,-221),(8,-131,74,-113,0,0))
            d.line('9fefba',3,(0,-9),(0,-142),a=.24)
def garden(d,t,h=1640):
    for i,(x,s,f) in enumerate([(90,.94,0),(822,.83,0),(1130,1.54,0),(232,.8,1),
                   (1016,1.21,1),(46,1.36,1),(874,.62,1),(5,1.12,2),(1040,.77,2)]):
        put(d,frond,x+25*sin(t*.42+f),h+80,s,.17*cos(i*31)+.083*sin(1.6*t+i),args=(f,))
    d.shape('08384a/051226',(-10,h),(360,h-135,740,h+65,1090,h-80),(1090,1940),(-10,1940))
    for i in range(16):
        d.oval('176066/08273c',i*79-55,h+60*sin(i*45),45+34*sin(i+1)**2,31+16*cos(i*23))

def tail(d):
    d.shape('ffe778/f46b39/b52c3d', (13,-24),(-48,-22,-73,-111,-179,-145),
            (-138,-38,-112,-8,-147,59),(-183,126),(-89,115,-49,30,12,24))
    for i in range(-5,6):
        d.line('7e3145',3,(-5,i*3),(-74,i*9,-125-6*abs(i),i*23),a=.57)
    d.line('ffeb99',6,(-159,-131),(-95,-103,-42,-23,-4,-23))

def body(d):
    # Vây lưng, vây bụng, thân có đường bên, vảy và nắp mang
    d.shape('ffb84b/ba3744',(-210,-54),(-158,-91,-132,-203,-9,-193),(-70,-149,55,-139,94,-67))
    for i in range(7):
        d.line('762645',4,(-177+i*29,-65),(-145+i*23,-118,-94+20*i,-143-34*sin(i*.6)),a=.5)
    d.shape('ffcf6b/ea5541',(-162,42),(-165,146,-229,157),(-144,169,-24,93),(45,138),(-23,180),(109,119),(98,59))
    d.shape('cd5037/ffb336/fff7bb',(-237,-28),(-122,-61,-89,-166,86,-116),
            (174,-97,204,-28,234,-8),(221,6),(228,17),(125,137,17,156,-133,65),(-225,17,-237,28))
    d.shape('ffad3b/fff7a1',(-222,-14),(-93,-98,-38,-140,124,-93),(-23,-123,-89,-26,-222,-14))
    for j in range(5):
        with d.group(-145+46*j,-54-10*j,r=.14):
            d.shape('76234a/b93a31',(0,1),(9,53,-7,61,12,87+12*j),(27,49,16,24,24,-11),a=.56)
    for j in range(5):
        for i in range(6):
            x=-148+37*i+18*(j%2)+abs(j-2)*17;y=-37+j*25
            d.line('fff2a7',3,(x,y),(x+15,y+12,x,y+24),a=.7)
    d.line('fffbe0',5,(-216,3),(-120,26,-48,-24,88,-4),a=.81)
    d.shape('ff8041/ffe397',(98,-94),(64,-24,58,61,115,89),(182,66,196,40,213,18),(190,-57,165,-77,98,-94))
    d.line('9b3144',7,(97,-76),(67,-31,63,63,111,84))
    d.oval('ff8550',133,25,33,19,.8)
    for rad,c in [(40,'c6633b'),(36,'fff7bb'),(29,ink)]:d.oval(c,152,-29,rad)
    d.oval('ffffff',161,-40,10)
    d.oval('99e3ee',139,-21,5)
    d.line('943537',5,(195,6),(215,10,229,-4))
    d.oval('9d4233',203,-19,4)

def fin(d):
    d.shape('ffe17d/e8652f/ac2838',(0,-9),(-28,-12,-67,-12,-129,46),(-64,61,-15,43,0,7))
    for i in range(4): d.line('ffdf75',3,(-10,5),(-82,8+10*i),a=.72)

def fish(d,t,x,y,s,r=0,stress=0):
    q=sin(5.4*t)
    with d.group(x,y,r,s):
        put(d,tail,-225,0,.95+.15*q,.21*q,1)
        put(d,body,0,0)
        breath=.5+.5*sin(t*(5+stress*6))
        d.line('9b2334',4+breath*(9+13*stress),(94,-61),(66,15,85,53,105,73))
        put(d,fin,69,28,1,.22*cos(t*5))
        d.oval(ink,224,5,7,2+breath*(5+9*stress))

def cellbody(d,gold):
    edge,main=('ffdc62','ffc639/c34e33') if gold else ('abffbb','6def97/048772')
    for i in range(18):
        a=i*tau/18
        d.line(edge,3,(101*cos(a),53*sin(a)),(118*cos(a),67*sin(a)))
    pill(d,edge,0,0,208,120)
    pill(d,main,0,0,195,107)
    d.line('ffffff',5,(-76,-22),(-66,-39,-38,-38,28,-38),a=.69)
    d.line('794135' if gold else '065567',9,(-60,13),(-28,-60,21,59,49,-8),
           (60,-34,-16,19,-37,15))
    i=np.arange(12)
    dots(d,'fffdb4',72*np.cos(i*.54),31*np.sin(i*.54),4+2*np.cos(i*32),.78)

def cell(d,t,x,y,s,r,gold=False):
    with d.group(x,y,r,s,sy=s*(1+.054*sin(6*t))):
        w=36*sin(t*7)
        for j in (-1,1):
            d.line('ffe598' if gold else '94f5ad',5,(-78,8*j),(-129,w+19*j,-157,-w+24*j,-205,w+31*j))
        put(d,cellbody,0,0,args=(gold,))

def oxygen(img,v,a=1,y=330):
    if a<=0:return
    c=red if v<2 else mint
    with vector_layer(img) as d:
        pill(d,ink,540,y,752,105,.89*a)
        pill(d,'3d5a70',670,y,417,19,a)
        if v>.5:pill(d,c,462+20.8*v,y,41.6*v,19,a)
        d.rect(red,541,y-22,6,44,a)
    word(img,'O₂',236,y,39,c,a)
    word(img,'MÔ PHỎNG    /    VẠCH ĐỎ  2 mg/L',540,y+82,28,snow,a)
    word(img,f'{v:.1f}'.replace('.',',')+' mg/L',351,y,34,snow,a)

def grain(d):
    d.oval('fffef0/ffdb9a',0,0,56,30)
    d.oval('fffefa',0,-7,46,21,.87)
    d.line('e6ba75',3,(-31,4),(-20,15,12,14),a=.75)

def bag(d):
    p=[(-178,-278),(-103,-278),(-97,-37,95,-37,103,-278),(174,-278),(189,218),(131,248),(-168,244)]
    d.shape('d1f8f9/61bdde/358cd3',*p,a=.87)
    d.line('e6fffb',6,*p,p[0])
    for j in [-1,1]:
        d.line('f4fffc',7,(j*128,-257),(j*79,66,j*144,212),a=.5)
        d.shape('2269a9',(j*170,-136),(j*183,210),(j*130,229),a=.43)
    for i in range(3):
        with d.group(0,72,r=tau*i/3):
            d.shape('ecffff',(-73,-21),(-25,-102),(6,-102),(36,-52),(53,-60),(46,-9),(-9,-23),(8,-34),(-15,-74),(-49,-8))


# Nền bàn minh họa riêng cho các đoạn ở xưởng và bảng số liệu.
DESK=Surface("""#version 330
#include kit
in vec2 uv;
out vec4 f;
uniform float tm,cloth;
void main(){
    vec2 p=vec2(uv.x,1.-uv.y);
    vec2 q=p*vec2(1080,1920);
    float x=q.x-.73*q.y+tm*14.;
    float g=sin(x*.74)*sin(q.y*1.14)+sin(x*.78+cos(q.y*1.14));
    vec2 l=abs(fract((q+vec2(0,tm*9.))/75.)-.5);
    float v=smoothstep(.489,.5,max(l.x,l.y));
    vec3 c=mix(vec3(.055,.105,.19),vec3(.065,.16,.35),cloth);
    c+=mix(vec3(.075,.16,.17),vec3(.15,.19,.21),cloth)*exp(-7.*dot(p-vec2(.42,.31),p-vec2(.42,.31)));
    c+=.022*(hash(floor(q))-.5)+mix(.048*v,.021*g,cloth);
    f=vec4(c,1.);
}""")

def desk(img,u,cloth=0):
    surface(img,DESK,tm=float(u),cloth=float(cloth))
