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

C='ffa135'
Y='ffdf86'
B='86e9ff'
D='09142d'
def moon(d):
    d.oval('fff3ae/daa349/a55524',0,0,132,132)
    g=np.random.default_rng(44)
    for j in range(65):
        r=113*sqrt(g.random());a=g.random()*pi*2
        z=g.uniform(3,16);x=r*sin(a);y=r*cos(a)
        d.oval('7d4125',x,y,z,z*.67,.47)
        d.oval('f9d977',x,y+2,z*.83,z*.61,.81)
        d.oval('63251c',x-1,y-3,z*.54,z*.32,.87)
    d.oval('fff3ab',-61,-40,81,88,.61,3)
def giant(d):
    d.oval('f6c791/d9a787/905d56',0,0,148,148)
    for i in range(-10,11):
        y=i*13
        w=sqrt(140**2-y*y)
        d.line(['a25d48','ffe2b1','954432','f2b16f','f0e6c9'][i%5],6+(i%4)*2,(-w,y),(0,y+6+sin(i)*9,w,y),a=.93)
    d.oval('fff1cd',42,46,43,21)
    d.oval('d67146/7a3737',42,46,37,17)
    d.oval('e99a58',40,42,25,7)
    d.oval('fffbdd',-53,-30,114,124,.47,3)
def plume(p,z):
    im=film(p,0,17,(p.t*.29)%1)
    plate(p,im,'New Horizons  ·  NASA / JHUAPL / SwRI',790+z*980,(.5-.071*z,.498-.337*z),y=883)
    p.tag('Tvashtar  ·  Chuỗi ảnh tua nhanh',508,1077,28,B,1,820,D)
def rubber(d,h):
    x=np.linspace(-238,238,43)
    y=h*(1-(x/238)**2)
    d.line('471925',78,*zip(x,y+11))
    d.line('ce6341',71,*zip(x,y))
    d.line('ffb256',16,*zip(x,y-28))
    for idx in (-1,1):
        with d.group(241*idx,0,r=.34*idx):
            d.oval('ffc693/b25b42',0,34,64,74)
            for i in range(4):d.oval('ffcd97/be7245',i*29-43,-11,17,48)
            d.oval('ffcf99/9b4232',-32*idx,33,29,47)
def orbit_scene(p):
    u,k,t=p.u,p.k,p.t
    ecc=.45 if k==7 else .45*(1-sm(t,1.5,6.6))
    a=259;b=a*sqrt(1-ecc**2)
    mean=(u-.217)*2*pi*1.53 if k==7 else 1.04*t
    angle=mean
    for j in range(7):angle=mean+ecc*sin(angle)
    x=505+a*cos(angle);y=881+b*sin(angle)
    jx=505+a*ecc;r=hypot(x-jx,y-881)
    ang=atan2(y-881,x-jx)
    bulge=.33*(a*.55/r)**3
    with vector_layer(p.img) as d:
        phase=np.linspace(0,2*pi,94)
        d.line(B,4,*zip(505+a*np.cos(phase),881+b*np.sin(phase)))
        d.line(Y,4,(jx,881),(x,y))
        stamp(d,giant,jx,881,.52)
        stamp(d,moon,x,y,.284*(1+bulge),ang,sy=.284*(1-bulge/2))
    model(p,'Độ lệch và biến dạng phóng đại',428,558)
    if k==9:p.tag('Giả sử bỏ qua các vệ tinh khác',514,1181,29,Y)
    else:p.tag('Gần  ·  giãn mạnh hơn' if r<a*.86 else 'Xa  ·  giãn yếu hơn',524,1183,30,Y)
