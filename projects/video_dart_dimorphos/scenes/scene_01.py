from core.khung_doc import *
import cv2

@lru_cache(1)
def camera(path):
    return cv2.VideoCapture(str(path))

@lru_cache(4)
def frame(path,k):
    cap=camera(path)
    if int(cap.get(1))!=k:cap.set(1,k)
    ok,arr=cap.read()
    if not ok:raise RuntimeError((path,k))
    im=Image.fromarray(cv2.cvtColor(arr,cv2.COLOR_BGR2RGBA))
    im.info['scale']=1
    return im

def film(p,a,b,phase):
    return frame(p.root/'assets'/'sequence.mp4',round(mix(a,b,min(1,max(phase,0)))))

Y='ffc35b'
B='76ceff'
def asteroid(d):
    rng=np.random.default_rng(24)
    ang=np.arange(42)*2*pi/42
    r=117+rng.uniform(-11,10,len(ang))
    d.shape('f6e3c7/817466/292639',*zip(r*np.cos(ang),.88*r*np.sin(ang)))
    with d.group(6,-7,r=-.6):
        for j in range(136):
            a=rng.uniform(0,2*pi);r=rng.uniform(0,86)
            x=r*cos(a);y=r*sin(a);h=rng.uniform(1,9)
            d.oval('151629',x+1,y+2,h*1.3,h,.75)
            d.oval('f1dfc3/4f4947',x,y,h*1.22,h,min(1,1-y/105))
def craft(d):
    d.rect('c5d6ed',-5,-188,11,376)
    for y in (-195,35):
        d.rect('4e92e5/1b3074/0c123c',-31,y,63,160,k=1)
        for j in range(11):d.line('bfd7fe',2,(-31,y+j*16),(32,y+j*16),a=.59)
        for j in range(4):d.line('65d7ea',1,(-31+j*21,y),(-31+j*21,y+160))
    d.rect('ffdf80/b56616',-49,-44,89,88)
    d.rect('889bb4/192846',-71,-27,34,54)
    d.oval('203444/070713',-71,0,12,28)
    d.oval('ffe29d',47,0,21,36)
def jet(d,t,x,y,a):
    rng=np.random.default_rng(138)
    n=240
    dist=rng.uniform(43,501,n)*a
    th=rng.uniform(-.55,.55,n)
    dots(d,'ffc87a',x+dist*np.cos(th),y+dist*np.sin(th),2.8,.94)
    d.oval('ffa356',x+75,y,259,139,.78*sin(a*pi),3)
def system(p):
    k,t,q,u=p.k,p.t,p.q,p.u
    X=508;Z=862
    with vector_layer(p.img) as d:
        stamp(d,asteroid,X,Z,.86,r=.05*t)
    n=2 if k==10 and u>.225 else 1
    for j in range(n):
        f=sm(t,p.at-.15,p.end-.46) if k==3 else sm(u,.29,.78)*(1 if j else .953) if k==10 else .94+.037*(t-5)
        c=[W,Y][j];rx=[374,292][j];ry=[225,164][j]
        a=f*2*pi
        x=X+rx*cos(a);y=Z+ry*sin(a)
        with vector_layer(p.img) as d:
            ang=np.linspace(0,2*pi,95)
            d.line(c,3,*zip(X+rx*np.cos(ang),Z+ry*np.sin(ang)),a=.46)
            if f>.006:
                r=np.linspace(0,a,78)
                d.line(c,6,*zip(X+rx*np.cos(r),Z+ry*np.sin(r)),a=.93)
            if k in (2,3):stamp(d,asteroid,x,y,.31,r=-.16*t)
            else:d.oval(c,x,y,16,16)
        p.l(X+rx,829,X+rx,895,c,5,1 if k==10 else q)
    if k in (2,3):
        p.tag('Didymos',508,989,32,Y,1,300,'090f24')
        p.tag('Dimorphos',min(792,max(202,x)),y-65 if y<745 else y+62 if y>990 else y-64,31,B,1,323,'090f24')
    else:
        p.tag('Trước va chạm',274,703,29,W,1,343,'060f21')
        p.tag('Sau va chạm',345,820,27,Y,sm(u,.24,.3),303,'060f21')
        p.tag('−33 ± 1 phút',503,1151,49,Y,q,745,'060f21')
def cart(d):
    d.rect('f8c47e/cc751d',-162,-22,324,38)
    d.rect('938599/252938',-151,16,308,12)
    for j in [-106,104]:
        d.oval('0c1826',j,43,36,36);d.oval('bbc2cc/445069',j,43,23,23)
    d.line('43576c',45,(-89,-53),(18,-51),(45,-23))
    d.line('3483a6',65,(-86,-153),(-96,-75))
    d.oval('efa775',-85,-207,38,42)
    d.oval('28567e',-91,-231,47,26)
    d.line('469ccc',28,(-75,-150),(9,-123,54,-153))
def sack(d):
    d.shape('f5e1a8/c68544',(-31,-54),(0,-71),(26,-60),(7,-41),(86,26,38,55,11,55),(-77,66,-51,0,-9,-41))
    d.line('734732',8,(-22,-42),(18,-42))
    d.line('fff2c4',6,(-17,-21),(-48,11,-23,35))
