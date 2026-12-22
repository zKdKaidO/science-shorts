from .scene_01 import *

def finger(d):
    d.shape('b15333/efa06e/ffd198',(-51,231),(-39,141,-37,56,-31,-79),(-29,-135,28,-131,30,-78),(36,62,40,136,78,231),k=1)
    d.shape('ffc797/ffe1c2',(-24,-86),(-19,-117,22,-106,21,-86),(20,-52),(-19,-45,-24,-57))
    for j in range(4):d.line('9a4829',2,(-22,15+j*5),(3,19+j*4,23,11+j*6),a=.52)
    d.line('fff1d7',4,(26,-78),(29,-10,31,77),a=.72)

def double(p):
    t=p.t;k=p.k
    rock=k==10 and t>=3.54
    bed(p,'111126/345670/0a1427')
    with vector_layer(p.img) as d:
        for j in (-1,1):
            x=520+219*j
            d.rect('526983/1d2f46',x-208,660,416,394)
            if rock:
                d.rect('ce7455/eab374/fce4ae',x-208,660,416,193)
                d.shape('955341/382029',(x-208,849),(x-47,771),(x+56,830),(x+208,795),(x+208,916),(x-208,916))
                d.rect('ba6a43/50212b',x-208,858,416,196)
                stamp(d,stone,x-53*j,988,.92)
            else:
                for r in range(6):
                    y=671+r*69
                    d.rect('293c4c',x-207,y,414,4)
                    for a in (-153,0,153):d.rect('28394a',x+a+20*(-1)**r,y,4,68)
                if k==10 or t>2.48:
                    gap=76 if k==9 else 76-50*sm(t,.12,1.38)
                    sc=1 if k==9 else 1-.29*sm(t,.12,1.38)
                    stamp(d,finger,x-j*gap,1054-231*sc,sc)
            d.rect('fbdb8b',x-2,674,4,356,.68)
    for j in (-1,1):
        x=520+j*219
        on=1 if rock else .5+.5*(j==(-1 if int(t*1.28)%2 else 1))
        p.tag(('Camera ' if rock else 'Mắt ')+('trái' if j<0 else 'phải'),x,1115,36,W,on,340,D)
        if rock:p.l(x-194,853,x+194,853,W,3,.71)
    model(p)

@directed
def scene(p):
    k,u,t=p.k,p.u,p.t
    if k in (1,12):
        clip=film(p,0,94,min(1,u*1.16)) if k==1 else film(p,95,191,u)
        plate(p,clip,'NASA/JPL-Caltech · Sol 200 · Tua nhanh',span=clip.width*1850/clip.height,focus=(.53,.51),dark='161727')
        veil(p,573,1118,'101628',.52)
    elif k==2:road(p)
    elif k in (3,4,5,7):relay(p)
    elif k==6:
        p.stars()
        p.glow(537,911,916,603,'3c6ab8',.25)
        p.tag('20 phút = 1 200 giây',524,679,53,C,sm(t,2.2,3.25))
        p.l(122,842,926,842,B,9)
        for j in range(21):
            x=122+804*j/20;p.l(x,812,x,866,W,4 if j%5==0 else 2)
            if j%5==0:p.tag(str(j)+'′',x,765,31,W)
        p.rect(125.35,840,6.7,70,A)
        q=sm(t,5,6.48)
        for x,X in [(122,220),(128.7,824)]:p.l(x,874,X,984,A,3,q)
        p.l(220,984,824,984,A,12,q)
        p.tag('10 giây đầu · Phóng đại',512,1082,44,A,q)
    elif k in (8,11):
        if k==8:
            plate(p,'ground','NASA/JPL-Caltech · Tuyến minh họa',1710,focus=(.54,.55))
            veil(p,618,1090,'091420',.46)
        else:
            bed(p,'0a1225/253855/061322');model(p,'Độ sâu mô phỏng',252)
            q=sm(t,1.24,5.91)
            xs=np.linspace(64,983,43)
            for j in range(21):
                yy=683+j*22
                depth=201*q*np.exp(-((xs-518)/109)**2-((yy-936)/88)**2)
                p.path(list(zip(xs,yy-depth)),C if j%5 else W,3,.78)
            for x in xs[::2]:
                pts=[(x,y-201*q*exp(-((x-518)/109)**2-((y-936)/88)**2)) for y in range(683,1124,22)]
                p.path(pts,B,2,.49)
        route=[(346,1068),(325,920),(388,787),(500,724),(757,672)]
        if k==8:
            p.dot(561,916,101,R,.48*sm(t,5.63,6.48))
            p.dot(561,916,101,'ff6548',sm(t,5.63,6.48),5)
        for j in range(int(29*sm(t,6.38,8.52))):
            p.l(*along(route,j/29),*along(route,(j+.63)/29),A,10)
        f=sm(t,4.57,5.24) if k==8 else sm(t,5.96,6.84)
        p.dot(*route[-1],19,G,f)
        p.tag('Đích',833,667,30,G,f,115,D)
    else:double(p)
