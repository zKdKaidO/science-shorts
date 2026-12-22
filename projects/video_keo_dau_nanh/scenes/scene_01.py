from core.khung_doc import *
T='6cffd6'
Y='ffdc82'
L='72cbff'
N='1d1621'
def wood(d):
    d.rect('ffda9b/c47b46/994d32',-360,-50,720,100)
    for j in range(24):
        y=-47+4*j
        d.line('6f331b' if j%4 else 'fff6be',1.1+(j%6)*.36,(-360,y),(-119,y+6,6,y+9*sin(.5*j),62,y+3),(144,y+13*cos(j*.24),182,y-9,360,y),a=.21)
    for r in range(4):
        d.oval('93512e' if r%2==0 else 'd89058',123,2,41-r*10,10-r*2,.56)
    d.rect('ffddad',-360,-50,720,4)
def bean(d):
    d.oval('562c1d',4,16,98,77,.54)
    d.oval('ffe89c/e5b456/9e592d',0,0,96,81)
    d.oval('ffedc6',-19,-17,72,56,.57,3)
    d.line('b5783b',16,(-33,53),(-21,66,27,66,44,43))
    d.line('76422b',5,(-33,53),(-21,66,27,66,44,43))
def seeds(p):
    with vector_layer(p.img) as d:
        for j in range(16):
            stamp(d,bean,187+j%5*159+((j//5)%2)*35,715+j//5*122+21*cos(j*3.5),.81+.1*sin(j),j*2.86+.07*p.t)
def cabinet(p):
    with vector_layer(p.img) as d:
        d.rect('371e20',268,622,518,486)
        for x in (405,651):
            stamp(d,wood,x,856,.62,pi/2,sy=2.32)
            d.rect('733921',x-97,658,194,392)
            stamp(d,wood,x,855,.53,pi/2,sy=1.88)
            d.rect('ffdfb6/745040/efbf89',x+(-65 if x>500 else 53),815,14,92,k=1)
            d.rect('8d4731/5c3127',x-104,1092,46,53)
        d.rect('eaa769/82492e',251,601,554,34)
    model(p,'Minh họa',162)
def panel(p):
    t=p.t
    gap=143*sm(t,2.14,4.49)*(1-sm(t,7,8.5))
    peel=sm(t,10,12.1)
    with vector_layer(p.img) as d:
        for i in (1,0,-1):
            y=874+i*(55+gap)
            if i==-1:y-=65*peel
            r=-.181*peel if i==-1 else 0
            with d.group(520,y,r=r):
                d.shape('703621/a2542a',(-368,31),(274,31),(361,-27),(361,12),(274,70),(-368,70))
                d.shape('f8d194/c57a49',(-368,31),(-281,-27),(361,-27),(274,31))
                if i==0:
                    for j in range(35):d.line('a05b39',3,(-366+j*18,30),(-280+j*18,-26),a=.7)
                else:
                    for j in range(10):d.line('a56131',2,(-365+j*9,29-j*6),(272+j*9,29-j*6),a=.52)
                d.rect('ffd480',-368,62,642,6)
    a=sm(t,4,5)*(1-sm(t,6.86,7.33))
    for i in (-1,1):arrow(p,285,875+i*(gap+55),690,875+i*(gap+55),W,a=a)
    arrow(p,443,934,618,817,T,a=a)
    if peel:arrow(p,909,685,801,774,Y,peel)
    model(p)
def drop(d):
    d.shape('dcffff/56aff0/255590',(0,-72),(-8,-35,-46,1,-41,32),(-31,78,34,78,42,32),(47,1,18,-27,0,-72))
    d.oval('ffffff',-18,20,7,17,.78)
def rock(p):
    with vector_layer(p.img) as d:
        d.shape('a89787/322d3a',(0,1017),(142,965),(310,990),(517,956),(818,985),(1080,941),(1080,1319),(0,1319))
        for j in range(80):
            x=(j*49.9)%1064;y=1005+(j*13.8)%170
            d.oval('232a35',x,y,2+j%23,2+j%7,.31)
        for j in range(5):
            x=154+181*j;y=(969,989,960,975,976)[j]
            d.line('f0c87b',11,(415,712),(417+13*j,852,x,830+21*cos(p.t+j),x,y))
            d.oval('ecd29b/a96939',x,y,56,17)
            d.oval('ffde84',x,y-6,21,7)
        with d.group(349,730,r=.42):
            d.oval('302839/130e17',0,27,231,106)
            for j in range(14):
                d.oval('363353/181d2a/5b4355' if j%2==0 else '242232/9f6650',8*j,0,246-j*14,125-j*6)
            d.oval('b0ddf9',0,-32,161,36,.55,3)
    p.tag('Đĩa bám',729,1083,44,Y,1,356,N)
    model(p,'Phóng đại minh họa',254,608)
def strands(p):
    t=p.t;k=p.k
    pull=sm(t,12.65,14.6) if k==8 else 0
    join=sm(t,5.55,11.62) if k==8 else 0
    def pt(j,n):
        x=174+n*22.9
        y=750+j*78+20*sin(n*.52+j*3+p.t*.6)+6*cos(n*.95+j*2)
        return x+pull*(84-28*abs(j-2))*n/30,y
    with vector_layer(p.img) as d:
        for y in (634,1135):stamp(d,wood,516,y,1.21,sy=.91)
        for j in range(5):
            v=[pt(j,n) for n in range(31)]
            d.line('6b381b',21,*v)
            d.line('ffcf70',15,*v)
            d.line('fff7db',4,*[(x,y-4) for x,y in v])
        for j in range(4):
            for n in range(3+j%2*3,31,8):
                a=sm(join,n/40,n/40+.23)
                if a>0:
                    x,y=pt(j,n);X,V=pt(j+1,n)
                    d.line(T,10,(x,y),(x+a*(X-x),y+a*(V-y)))
                    d.oval(T,x,y,12,12)
                    d.oval(T,X,V,12,12,a)
    model(p,'Mô hình protein',249,633)
    if k==8:
        p.tag('Liên kết chéo',754,633,35,T,sm(t,5.86,6.34),348,N)
        arrow(p,852,911,972,911,T,sm(t,12.28,13.96))
def fracture(p):
    t,k=p.t,p.k
    if k==10:
        f=sm(t,2.65,4.61)
        with vector_layer(p.img) as d:
            stamp(d,wood,513,802-99*f,1.05)
            stamp(d,wood,513,925+94*f,1.05)
            d.rect('e39727/fff1a8',135,852-99*f,756,23)
            for j in range(8):
                x=340+42*j;h=23+22*abs(cos(j))
                d.shape('a55027/eb9b5e',(x,875-99*f),(x+16,874+h-99*f),(x+42,875-99*f))
                d.shape(N,(x,874+94*f),(x+16,874+h+94*f),(x+42,874+94*f),a=f)
        arrow(p,776,941,645,822,T,p.q)
        p.tag('Xé trong gỗ',401,912,39,Y,p.q)
        p.tag('Cần đo lực  ·  Lặp lại phép thử',511,1140,35,W,sm(t,8.45,9.21))
    else:
        with vector_layer(p.img) as d:
            for j,x in enumerate((306,744)):
                f=sm(t,1.81+j*3.49,3+j*3.49)
                stamp(d,wood,x,790-83*f,.526,sy=1.04)
                stamp(d,wood,x,949+83*f,.526,sy=1.04)
                for m in range(2):
                    y=842+m*27+(83*f if m==1 or not j else -83*f)
                    d.rect('f2c457',x-189,y,378,28)
                    for n in range(14):
                        d.oval('ffe69e',x-173+n*26,y+13,5,5)
        for j,x in enumerate((306,744)):
            p.tag(('Bong khỏi gỗ','Đứt trong keo')[j],x,872,41,T if j else Y,sm(t,2.7+3.5*j,3.04+3.5*j),384)
    model(p,'Mô phỏng phép thử',237,594)
