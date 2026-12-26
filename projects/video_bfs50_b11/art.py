"""Cửa vòm lắp ghép, quay chính diện. Mặt trong của mỗi viên nhìn về tâm."""
from core.minh_hoa import *
THEME=('72E3D0','112031')
ACCENTS={1:['Không dùng keo'],2:['cái cột'],3:['hình tam giác'],4:['khoảng trống'],5:['viên khóa vòm'],6:['vẫn sập'],7:['đẩy ngang'],8:['hai cái chặn']}
X,Y=508,1027
I,O=242,340
dt=pi/11
edge='E5F6E9'
colors=['94CAD0','78B8C5','8BC6B9']
wood='AC6A4C'
ink='123548'
def on(d,text,f,span=.85):
    v=d.when(text)
    if v is None:v=f*d.end
    return sm(d.t,v-.13,v+span)

def P(t,r):
    return X+r*sin(t),Y-r*cos(t)

def brick(d,points,j=0,a=1,key=False):
    if a<.001:return
    c=A if key else colors[j%3]
    d.poly(points,c,a)
    for k in range(4):
        d.l(*points[k],*points[(k+1)%4],('FFE3A3' if key else edge) if k<2 else ('B16D34' if key else '46879B'),5,a)
    d.path(points+[points[0]],THEME[1],2,a)
    # Vết lõm trên mặt khối xốp.
    m,n=[sum(u)/4 for u in zip(*points)]
    d.dot(m,n,6,'B57524' if key else '305C77',a*.45)
    d.dot(m-2,n-2,3,W,a*.67)

def block(d,x,y,w,h,i=0,a=1):
    brick(d,[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],i,a)

def base(d):
    for j in range(9):
        r=j/8
        y=982+407*r
        d.box(X,y,150+266*r,10+12*r,wood,.4+.6*r,6)
    for s in (-1,1):
        d.l(X+47*s,981,X+137*s,1402,'617D8C',14)
        d.l(X+42*s,981,X+131*s,1402,edge,4)
    for s in [-1,1]:
        d.box(X+317*s,1288,292,40,'3B566B')
        d.l(X+184*s,1269,X+448*s,1269,edge,5)

def train(d,q,a=1):
    # Điểm tụ giữa hai đường ray.
    if a<.001:return
    for i in [2,1,0]:
        u=q-.26*i
        z=.25+.89*u
        if z<.16:continue
        y=1016+302*u
        x=X
        def box(m,n,w,h,c):
            d.box(x+m*z,y+n*z,w*z,h*z,c,a,9*z)
        def dot(m,n,r,c):d.dot(x+m*z,y+n*z,r*z,c,a)
        box(0,-159,272,173,'BB4F3E' if not i else '68947E')
        box(0,-239,301,22,A)
        for s in (-1,1):
            box(78*s,-173,76,77,ink)
            box(78*s,-163,62,43,'8CD8DD')
            box(104*s,-25,39,51,ink)
            box(104*s,-27,19,34,'899F9F')
        box(0,-44,302,37,'E86B46')
        if not i:
            box(0,-211,48,98,ink)
            box(0,-250,72,23,'4C7385')
            dot(0,-118,89,ink)
            dot(0,-118,75,'547B89')
            dot(0,-118,60,ink)
            dot(0,-118,34,A)
            dot(0,-118,23,'FFF9BD')
            d.glow(x,y-118*z,65*z,62*z,A,.42*a)
            for j in (-1,1): dot(121*j,-43,13,ink)
            box(0,-37,173,14,A)

def wall(d,out=0,build=1,slide=0,stop=0):
    for s in (-1,1):
        x=X+s*(.5*(O+I)+out)
        for j in range(3):
            z=sm(build*3-j)
            block(d,x,Y+201-j*80-106*(1-z),O-I,80,j,z)
        d.box(x,1256,125,24,R,slide)
        for j in (-1,1):
            d.dot(x+j*39,1263,9,ink,slide)
        b=X+s*(O+33+(1-stop)*54)
        d.box(b,1221,65,94,'CD6A38',stop,8)
        d.box(b,1193,65,32,A,stop,7)
        d.l(b-13,1225,b+13,1225,ink,6,stop)
        d.dot(b,1245,7,W,stop)

def form(d,drop=0,a=1):
    if a<=.001:return
    y=drop*158
    pts=[(x,h+y) for x,h in [P(pi*(j/40-.5),I-13) for j in range(41)]]
    d.path(pts,wood,24,a)
    d.path([(x,h-7) for x,h in pts],'FBD2A4',4,a)
    d.l(X-I+14,Y+y,X+I-14,Y+y,wood,25,a)
    for s in (-1,1):
        d.l(X+205*s,Y+y,X+205*s,1256,'CA835F',18,a)
        d.l(X+168*s,Y+y,X+66*s,Y-202+y,'D19164',12,a)

def sector(j,wedge=1):
    t=j*dt
    # Góc trong chạm nhau trước. Cạnh viên nêm hướng tâm.
    v=P(t,I*cos(dt/2))
    shift=mix(0,(O-I)*sin(dt/2),wedge)
    def inv(px,py):return v[0]+px*cos(t)+py*sin(t),v[1]+px*sin(t)-py*cos(t)
    h=I*sin(dt/2)
    return [inv(-h-shift,(O-I)*cos(dt/2)),inv(h+shift,(O-I)*cos(dt/2)),inv(h,0),inv(-h,0)]

def first(d):
    base(d)
    if d.k==1:
        wall(d,build=sm(d.t,0,1.9))
        s=on(d,'đoàn tàu',.17,2.8)
        train(d,.11+s*1.17,sm(s,.0,.16)*(1-sm(s,.82,1)))
        lifted=on(d,'một hàng gạch',.42,.86)
        gap=on(d,'rộng hơn',.52,.6)
        for side in (-1,1):
            block(d,X+side*(I+49),Y-40-85*(1-lifted),98,79,2,lifted)
            d.arrow(X+side*87,806,X+side*228,806,A,8,gap)
        a=on(d,'Viên đầu tiên',.61,.85)
        drop=on(d,'rơi thẳng',.76,.74)
        y=Y-38-226*(1-a)+270*drop**2-24*sin(4*pi*drop)**2*drop
        block(d,X,y,151,78,1,a)
        d.tag('Một viên có đủ dài?',X,685,40,W,gap)
        d.glow(X,1261,172,52,R,.49*drop)
        return
    wall(d)
    temp=on(d,'cột xốp',.075,1.4)
    change=on(d,'Đổi sang',.41,1.3)
    for j in range(3):
        a=sm(temp*3-j)*(1-change)
        block(d,X,1227-j*80-74*(1-a),123,78,2,a)
    block(d,X,989-177*(1-temp),153,78,1,sm(temp,.7,1)*(1-change))
    q=on(d,'Tàu tới',.27,1.28)
    if q and change<1:
        train(d,.06+.60*q-.04*sin(3*pi*q)**2,q*(1-change))
        block(d,X,1227,123,78,2,1-change)
        block(d,X,1147,123,78,2,1-change)
        block(d,X,1067,123,78,2,1-change)
        d.tag('Vướng đường tàu',X,755,42,R,sm(q,.75,1)*(1-change))
    form(d,1-change,change)
    build=on(d,'xếp gạch',.75,2.18)
    for j in range(-5,6):
        a=sm(build*11-5-j)
        brick(d,[(x,y-63*(1-a)) for x,y in sector(j,0)],j,a)
    d.tag('Khuôn đỡ',X,884,36,A,change,450,ink)

def closeup(d):
    k=on(d,'gọt cho',.61,2.35)
    # Dịch hai viên đã gọt sát lại, trong khi bề rộng ngoài giữ nguyên.
    gap=(1-k)*106
    for s in (-1,1):
        # Hai mặt tiếp xúc cuối cùng cùng nằm trên đường thẳng x = X.
        p=[(X+s*gap,721),(X+s*(gap+291),812),(X+s*(291-106*k),1160),(X+s*(1-k)*3,1070)]
        brick(d,p,0 if s==-1 else 1)
        if k>.02:
            d.l(*p[1],*p[2],A,7,k)
            d.arrow(X+340*s,1185,X+s*(178+(1-k)*90),1140,A,8,k)
    mark=on(d,'hở toác',.24,.8)*(1-k)
    d.poly([(X-gap,721),(X+gap,721),(X,1070)],R,mark*.42)
    d.arrow(X,619,X,772,R,8,mark)
    d.tag('Hai viên hộp' if k<.55 else 'Hai viên hình nêm',X,1304,44,W)
    d.tag('Chạm cạnh trong' if k<.55 else 'Áp sát cả mặt bên',X,1378,33,R if k<.55 else C)
    d.l(X,727,X,1065,C,9,sm(k,.82,1))

def detail(d):
    cue=d.when('Đây là') or d.end*.30
    alpha=sm(d.t,cue-.91,cue-.45)*(1-sm(d.t,cue+1.83,cue+2.30))
    if alpha:
        d.rect(540,1000,1080,1028,THEME[1],alpha)
        d.photo('silverton','Geof Sheppard · CC BY-SA 4.0',X,973,824,620,alpha,zoom=0)
        d.tag('Viên khóa ở cầu Silverton',X,1360,39,W,alpha)
        d.arrow(730,606,535,884,A,9,alpha)

def arch(d):
    k=d.k
    base(d)
    drop=0
    slide=0
    stop=0
    chain=0
    apart=0
    fall=0
    key=1
    n=10
    if k==4:
        key=0
        n=on(d,'chân trái',.23,6.72)*10
    if k==5:
        key=on(d,'viên màu vàng',.08,2.36)
        drop=on(d,'hạ khuôn',.44,2.25)
    if k==6:
        slide=on(d,'miếng đế',.18,1.1)
        drop=on(d,'rút khuôn',.29,1.1)
        apart=on(d,'đẩy xa nhau',.42,1.45)
        fall=on(d,'lọt xuống',.54,1.35)
    if k==7:
        chain=on(d,'các viên',.033,4.06)*(1-sm(d.u,.655,.706)+sm(d.u,.875,.983))
        stop=on(d,'hai cữ',.47,1.37)
        drop=on(d,'rút khuôn',.91,1.0)
    if k==8:
        drop=stop=1
        chain=on(d,'lần từ',.59,4.18)
        q=on(d,'Đẩy đoàn tàu',.12,8.45)
        train(d,q*1.19,sm(q,.0,.14)*(1-sm(q,.90,1)))
    wall(d,81*apart,1,slide,stop)
    form(d,drop,1-sm(drop,.49,1))
    for j in range(-5,6):
        if not j and k==4:continue
        a=sm(n-(5-abs(j))*2-(j>0)) if j else 1
        if k==7:
            redraw=on(d,'Dựng lại',.77,1.42)
            a*=1-sm(d.u,.696,.751)+sm(redraw*11-(5-abs(j))*2)
        dy=-(1-a)*101
        dx=0
        if j==0:
            dy+=-134*(1-key)+fall**2*486
        elif k==6:
            dx=(1 if j>0 else -1)*81*apart
            # Khi tuột chân, khối vỡ tách ra và rơi riêng từng bên.
            u=sm(fall,abs(j)*.081,1)
            dx+=(1 if j>0 else -1)*u*(-27-abs(j)*6)
            dy+=(1180-max(y for x,y in sector(j))+(70 if j%2 else -44))*u*u
        pts=[(x+dx,y+dy) for x,y in sector(j)]
        brick(d,pts,j,a,j==0)
    if k==4:
        d.dot(X,Y,12,W)
        f=sm(n,.2,1)*(1-sm(n,4,9))
        for s in (-1,1):
            d.arrow(*P(dt*5*s,223),X,Y,C,5,f)
        g=sm(n,9.35,10)
        d.path(sector(0)+[sector(0)[0]],A,4,g)
        d.arrow(X,575,X,678,A,7,g)
        d.tag('Còn thiếu một viên',X,1445,37,A,g,510,ink)
    if k==5:
        z=on(d,'muốn đi xuống',.61,.48)
        d.arrow(X,572,X,683,R,9,z)
        g=on(d,'đang đẩy',.81,.72)
        for side in [-1,1]:
            d.arrow(X+side*45,744,X+side*151,772,A,8,g)
        detail(d)
    if k==6:
        for s in (-1,1):
            d.arrow(X+s*317,1355,X+s*441,1355,R,10,slide)
        d.arrow(X,722,X,986,R,10,sm(apart,.48,1)*(1-sm(fall,.75,1)))
        d.tag('Chân vòm trượt ra',X,710,40,R,fall)
    if k in (7,8):
        for s in (-1,1):
            for j in range(5):
                a=sm(5.8*chain-j)
                u=(j+.45)*dt*s
                v=(j+1.29)*dt*s
                if a>.005:d.arrow(*P(u,291),*P(v,291),ink,8,a)
            a=sm(5.8*chain-5)
            d.arrow(X+289*s,Y+12,X+s*296,Y+181,ink,9,a)
            if k==7:
                z=on(d,'đẩy ngang',.34,.8)
                d.arrow(X+282*s,Y+116,X+s*429,Y+116,R,10,z*chain)
            d.glow(X+372*s,1202,73,79,A,.51*stop*chain)
            d.arrow(X+s*433,1321,X+s*378,1271,A,8,stop*chain)
        d.tag('Hai cữ giữ chân vòm',X,1453,39,A,stop*chain,520,ink)

def draw(d):
    if d.k<3:first(d)
    elif d.k==3:closeup(d)
    else:arch(d)
