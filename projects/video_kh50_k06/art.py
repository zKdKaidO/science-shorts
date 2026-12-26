from core.minh_hoa import *
import random
THEME=('7C93EB','0D1421')
INK='FFBD74'
ACCENTS={2:['bảy cạnh'],3:['co ngắn'],6:['thân cột']}
SFX=[dict(khung=4,t_hh=13.83,am='click',muc=-33,ly_do='Khe đầu tiên tách ra')]
PALETTE=['72819B','425778','61738D','898C9A','525E75','8C94A8']
def cell(a,sites):
    pts=[(-447,-355),(447,-355),(447,355),(-447,355)]
    for b in sites:
        if b==a:continue
        def eq(x,y):return (x-(a[0]+b[0])*.5)*(b[0]-a[0])+(y-(a[1]+b[1])*.5)*(b[1]-a[1])
        out=[]
        for u,v in zip(pts,pts[1:]+pts[:1]):
            i,j=eq(*u),eq(*v)
            if i<=0:out.append(u)
            if (i<=0)!=(j<=0):out.append((mix(u[0],v[0],i/(i-j)),mix(u[1],v[1],i/(i-j))))
        pts=out
    return pts
def floorplan(seed):
    rng=random.Random(seed)
    sites=[(147*(i+.48*(j%2))+rng.uniform(-45,45),j*128+rng.uniform(-44,44)) for j in range(-3,4) for i in range(-4,5)]
    cells=[(x,y,cell((x,y),sites)) for x,y in sites]
    return [s for s in cells if len(s[2])>=3]

CELLS=floorplan(39)
HITS={n:min((s for s in CELLS if len(s[2])==n),key=lambda s:hypot(s[0],s[1])) for n in (5,6,7)}
def columns(d,q=0,em=False,f=1):
    t,k=d.t,d.k
    depth=430*q
    cx,cy=521,989-202*q
    def pos(x,y):return (cx+x,cy+y*(1-.58*q))
    for i,(x,y,path) in enumerate(CELLS):
        coords=[pos(*p) for p in path]
        if q>0:
            for a,b in zip(coords,coords[1:]+coords[:1]):
                if a[1]>cy+354.4*(1-.58*q) and b[1]>cy+354.4*(1-.58*q):
                    d.poly([a,b,(b[0],b[1]+depth),(a[0],a[1]+depth)],('344057','454455','56576B')[i%3])
                    d.l(*a,a[0],a[1]+depth,D,7)
                    for j in range(1,6):
                        u=mix(a[0],b[0],j/6)
                        d.l(u,a[1]+.018*depth,u,a[1]+depth*.93,B,3,.09)
        d.poly(coords,PALETTE[(i*31+int(x*.09))%6],.97 if not em else 1-sm(t,10.7,14)*.48)
    for i,(x,y,path) in enumerate(CELLS):
        coords=[pos(*p) for p in path]
        g=sm(f,.7*min(1,hypot(x,y)/494),.28+.7*min(1,hypot(x,y)/494))
        d.path(coords+coords[:1],'071026',6,g)
        if q>0 and not em:
            v=sm(q,.2,.99)
            d.path([pos(a,b) for a,b in path[:2]],'D0D6EA',2,.25*v)
    for n,c,w in ((6,A,1.7),(5,C,3.35),(7,'FF9983',5.18)):
        x,y,pts=HITS[n]
        a=(sm(t,w,w+.73)*(1-sm(t,10,12)) if em else (sm(t,2.25,4.5)*(1-sm(t,6.7,8.9)) if n==6 and k==1 else 0))
        if k==8:a=(.67+.33*sin(t*2))*sm(t,2.33,4.1)*(1-sm(t,6.6,8.3))
        if a<.01:continue
        ps=[pos(*v) for v in pts]
        d.poly(ps,c,a*.35);d.path(ps+ps[:1],c,7,a)
        if k in (2,8):
            xx=sum(p[0] for p in ps)/n;yy=sum(p[1] for p in ps)/n
            d.dot(xx,yy,29,D,a)
            d.tag(str(n),xx,yy,42,c,a)
def lava(d,freeze,split):
    d.box(524,1037,886,569,'4D1F2B')
    d.box(524,1032,863,523,'A03019')
    d.glow(540,1103,628,327,'FF5705',.7)
    for j in range(152):
        x=124+(143.064*j+d.t*13)%786;y=824+(47.356*j*j)%427
        d.l(x,y,x+16+11*sin(d.t+j),y-6,'FFBE46',3+j%8,.56)
    H=freeze*534
    if H>1:
        d.rect(524,766+H/2,858,H,'5D5C6E')
        d.l(98,766+H,950,766+H,'FFA053',9,.82)
        d.l(98,766,950,766,'CCC5BF',6)
    for j in range(5):
        x=190+167*j
        if H>3:d.l(x,766,x+3*sin(j),766+max(.01,H-10)*split,'0D101D',10,split)
    if d.k==3:
        d.tag('Vỏ đá',503,818,43,W,sm(d.t,5.6,6.52)*(1-sm(d.t,10,11)),bg='262636')
        d.tag('Dung nham',519,1189,43,'FFD28E',bg='541621')
        for i in range(4):
            x=267+i*166
            for s in (-1,1):d.arrow(x+64*s,866,x+11*s,866,C,6,sm(d.t,11.2,12.9))
    else:
        d.tag('Vùng nguội dần',509,1438,42,SKY)
        for i in range(4):d.arrow(192+i*167,651,192+i*167,749,SKY,7,sm(d.t,3.3,4.9))
SKY='96C5FF'
def stretch(d):
    t=d.t;z=sm(t,3,4.65)*(1-sm(t,5.03,6.27))
    rock=sm(t,8.51,9.67);split=sm(t,13.51,14.75)
    X=522;r=398-z*133
    d.box(X,979,r*2,308,'E57B54',1,14)
    d.box(X,979,r*2,308,'68788F',rock,14)
    for i in range(9):
        for j in range(3):
            x=X+(i-4)*r/5
            d.dot(x+(14*split if i>4 else -13*split),889+j*89,13,'F6F5DC',1-rock*.58)
    for s in (-1,1):
        d.box(X+s*(r+8),979,57,448,'44516B',1,9)
        d.l(X+s*r,768,X+s*r,1190,'A0ADBF',13)
        d.arrow(X+97*s,724,X+312*s,724,A,9,sm(t,5,6.51)*(1-split))
        d.arrow(X+42*s,1275,X+254*s,1275,C,9,split)
    d.tag('Bị giữ hai bên',517,1381,42,W,sm(t,5,6.3)*(1-sm(t,12,13)))
    line=[(568,824),(541,936),(580,1049),(550,1137)]
    d.path(line,D,19,split)
    d.tag('Khe nứt',517,1379,44,C,split)
def node(d):
    t=d.t;x,y=506,993
    def p(a,r):return x+r*cos(a),y+r*sin(a)
    for j in range(3):
        a=pi/6+j*tau/3
        d.l(x,y,*p(a,363),'ABC8E3',11,sm(t,.7+j,2+j))
        if t>5.38:d.path([p(a+u*tau/120,94) for u in range(41)],A,6,sm(t,5.4,7.22))
    d.dot(x,y,14,W)
    d.tag('120°',506,1153,56,A,sm(t,7.24,8.7))
    h=sm(t,9.65,10.46)
    d.rect(534,976,940,860,THEME[1],h)
    pts=[p(j*pi/3,298) for j in range(6)]
    for j in range(6):
        q=sm(t,10.22+.665*j,10.88+.665*j)
        if q>0:
            d.l(*pts[j],*along([pts[j],pts[(j+1)%6]],q),A,12)
            d.dot(*pts[j],14,W)
            d.tag(str(j+1),*p((j+.5)*pi/3,314),43,W,q)
    d.tag('6 cạnh',x,y,61,A,sm(t,14.17,14.94))

def draw(d):
    k,t,u=d.k,d.t,d.u
    if k==1:columns(d,sm(t,5.1,10.32))
    elif k==2:columns(d,1-sm(t,0,1.24),True)
    elif k==3:lava(d,.37*sm(t,1.85,7.25),sm(t,11.63,12.74))
    elif k==4:stretch(d)
    elif k==5:
        if t<6.3:
            d.box(526,982,866,572,'5D657D')
            pts=[(527+31*sin(i*7.4),714+23*i) for i in range(24)]
            d.path(pts,D,18)
            for s in [-1,1]:
                z=sm(t,.23,2.3)
                d.arrow(526+74*s,987,526+s*(74+91*z),987,C,10,z)
                d.arrow(526+237*s,835,526+s*347,835,A,8,sm(t,3.4,4.38))
            d.tag('Gần khe',517,1382,43,C,1-sm(t,3,4))
            d.tag('Xa khe vẫn căng',517,1382,43,A,sm(t,4.1,5.33))
        else:columns(d,f=sm(t,6.4,11.5))
    elif k==6:
        if t<10.14:lava(d,.12+.88*sm(t,1.81,9.71),sm(t,2,4.6))
        else:columns(d,sm(t,10.24,14.91))
    elif k==7:node(d)
    else:
        if t<8.61:columns(d,sm(t,6.3,8.56)*.62)
        elif t<12.11:
            d.photo('canyon','USGS · Michael Poland',x=540,y=996,w=1080,h=738,zoom=.12)
            d.arrow(511,756,502,958,A,8,sm(t,8.74,9.42))
            d.tag('Yellowstone',518,1443,44,W)
        else:
            d.photo('yellowstone','USGS · W. K. Stovall',x=230,y=974,w=347,h=401)
            d.tag('Yellowstone',251,1234,37,W)
            for j in range(5):
                x=460+j*107;y=811+32*sin(j*1.71)
                d.rect(x,y+186,99,372,PALETTE[j])
                d.rect(x+18,y+186,36,372,D,.18)
                d.poly([(x+51*cos(i*pi/3),y+45*sin(i*pi/3)) for i in range(6)],'B1C1C9')
                d.l(x-43,y+4,x+43,y+4,A,6,sm(t,13.3,14.4))
            d.tag('Mặt cắt',697,663,40,A,sm(t,13.2,14))
