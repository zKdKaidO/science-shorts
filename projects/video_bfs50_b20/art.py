"""Van phao cấp từ bình cao. Một cần nhẹ có chốt treo trên thành sau."""
from core.minh_hoa import sm,mix,W
from math import sin,cos,sqrt,pi
THEME=('83DAEA','09202C')
ACCENTS={1:['vượt vạch'],2:['chốt xoay'],3:['ngừng ngay'],4:['đúng chiều'],5:['mạnh hơn'],6:['khe'],7:['tự chảy'],8:['ổn định']}
SFX=[dict(khung=k,t=t,am='tick',muc=-28,ly_do=s) for k,t,s in [
(1,.8,'Mở dòng cấp'),(2,15.46,'Lắp chốt'),(3,8.74,'Chặn đầu ống'),(4,10.05,'Đặt lại nút'),(6,5.66,'Đưa miệng ống chạm khít'),(7,14.83,'Khép vòi')]]
BG='0B2635';GLASS='AFD7DD';INK='113546';WATER='20BADD';JET='5DE2FA'
MARK='51FAAF';COPPER='D58B45';GOLD='FED37A';SEAL='CF4760';BALL='FFAC34'
X,Y,L=308.,949.,473.
TARGET=Y+34
R=91
def both(d,x1,y1,x2,y2,c,w=12,a=1):
    d.l(x1,y1,x2,y2,c,w,a)
    d.l(x1,y1-w*.22,x2,y2-w*.22,'FFE89A',max(2,w*.2),a*.75)
def bolts(d,x,y,r,a=1):
    d.dot(x+2,y+4,r+3,'041923',a*.66)
    d.dot(x,y,r,'C3D7DF',a)
    d.dot(x,y,r-4,'628899',a)
    d.l(x-r*.5,y+r*.19,x+r*.5,y-r*.19,'1B3949',r*.21,a)
def tank(d,level,covered=False):
    t=d.t
    d.box(540,1439,973,47,'041823',1,17)
    d.box(540,1418,962,24,'7D94A1',1,11)
    for x in (167,924):d.box(x,1390,82,38,'5D8297',1,8)
    d.box(540,1113,858,552,'1A4158',1,24)
    d.box(540,1113,826,518,BG,1,15)
    d.rect(540,(1371+level)/2,818,1371-level,'0F88AE',.86)
    for i in range(14):
        x=170+(i*311)%726;y0=level+22
        fy=(i*.642-t*.12)%1
        d.dot(x+10*sin(t*1.6+i),y0+fy*(1342-y0),3+i%6,GLASS,.28*sin(fy*pi),2)
    for i in range(4):
        y=level+20+i*27
        d.l(155,y,924,y,JET,23,.06*(1-.15*i))
    d.rect(540,(1370+level)/2,818,1370-level,WATER,.1)
    pts=[(132+i*16,level+2.3*sin(i*.56-t*3)+1.8*sin(i*.32+t*2.1)) for i in range(52)]
    d.path(pts,JET,6,.92)
    for x in [116,962]:
        d.l(x,833,x,1368,'5A859C',23)
        d.l(x-5,832,x-5,1364,GLASS,7,.82)
        d.l(x+11,878,x+11,1346,W,4,.36)
    d.l(115,1378,965,1378,GLASS,8,.89)
    d.l(106,832,971,832,GLASS,9,.66)
    for i in range(11):
        y=889+i*42
        d.l(920 if i%2==0 else 934,y,949,y,W,4,.58)
    if d.k==3:return
    for x in range(137,921,43):d.l(x,TARGET,x+22,TARGET,MARK,4,.65)
    d.l(868,TARGET,990,TARGET,MARK,12)
    d.poly([(866,TARGET),(903,TARGET-18),(903,TARGET+18)],MARK)
    if covered:
        d.box(541,815,918,49,'91ABB6',1,13)
        d.l(99,798,983,798,'D1EAEE',7)
        d.box(731,780,126,30,'427190',1,9)
def feed(d,nx,ny,covered=False):
    if not covered:
        d.box(235,660,242,174,'94C8DD',1,20)
        d.box(235,659,220,152,BG,1,15)
        d.box(235,688,218,95,'137DAD',1,8)
        d.l(130,641,339,641,JET,5)
        d.l(143,606,143,711,W,9,.57)
        d.l(114,574,356,574,GLASS,14)
        d.l(236,739,236,774,GLASS,32)
        d.l(236,724,236,774,WATER,18)
        for w,c in [(32,'688FA6'),(24,'A6D5EB'),(13,'0C80A8')]:
            d.l(236,774,nx,774,c,w)
            d.l(nx,774,nx,ny-42,c,w)
        d.l(nx-9,782,nx-9,ny-48,W,4,.74)
    else:
        d.l(nx,851,nx,ny-30,GLASS,34)
    d.box(nx,ny-32,46,64,'648BA1',1,7)
    d.box(nx-6,ny-32,19,61,'98B8C9',1,6)
    d.box(nx,ny-8,62,16,'E6EAE3',1,6)
    d.l(nx-16,ny-2,nx+16,ny-2,INK,5)
def jet(d,x,y,level,r,phase=0):
    if r<.02 or level<y:return
    t=d.t+phase
    if r<.27:
        u=(t*1.9)%1
        d.ball(x,y+u*u*(level-y),6+8*r,JET,1-u**12)
        return
    w=3+20*r
    d.l(x,y,x,level,WATER,w)
    d.l(x-2,y,x-1,level-4,'B3F7FF',w*.31,.86)
    for i in range(8):
        f=(t*2.37+i*.291)%1
        d.l(x+1,y+f*f*(level-y),x+1,min(level,y+f*f*(level-y)+6),JET,w*.31,.83)
        h=(i*.721+t*2.15)%1
        d.dot(x+(-1)**i*(9+42*h),level-h*(1-h)*101,3+i%4,JET,r*(1-h**5))
def pad(d,x,y,a=1):
    d.box(x,y+32,26,29,COPPER,a,5)
    d.box(x,y+20,77,15,GOLD,a,6)
    d.box(x,y+9,85,18,SEAL,a,7)
    d.l(x-32,y+5,x+33,y+5,'FF9DA8',4,a)
def rim(d,x,y,t,a=1):
    d.dot(x+4,y+5,86,'041923',.34*a)
    d.ball(x,y,84,BALL,a)
    d.dot(x,y,84,'FFCC66',a,4)
    d.path([(x+j*8,y+16-15*(j*.1)**2) for j in range(-10,11)],'AD5C25',4,.69*a)
    d.l(x-49,y-48,x-27,y-57,'FFF3B7',10,.86*a)
    d.dot(x,y-8,13,'713920',a)
    d.dot(x,y-10,8,W,a)
def cup(d,x,y,f,a=1,angle=0):
    def pt(u,v):return x+cos(angle)*u-sin(angle)*v,y+sin(angle)*u+cos(angle)*v
    for i,j in [(-91,-34),(-91,44)]:
        d.l(*pt(-62,j),*pt(-112,j),GLASS,13,a)
    d.l(*pt(-112,-34),*pt(-112,44),GLASS,13,a)
    corners=[pt(-64,-76),pt(64,-76),pt(64,69),pt(-64,69)]
    d.poly(corners,'224E69',a)
    if f>.012:
        poly=[]
        above=min(q[1] for q in corners);below=max(q[1] for q in corners)
        line=max(pt(64,-76)[1],mix(below,above,.85*f))
        for j,q in enumerate(corners):
            p=corners[j-1]
            if (p[1]>=line)!=(q[1]>=line):poly.append((mix(p[0],q[0],(line-p[1])/(q[1]-p[1])),line))
            if q[1]>=line:poly.append(q)
        if len(poly)>2:d.poly(poly,JET,a)
    d.path(corners+[corners[0]],GLASS,8,a)
    d.l(*pt(-73,-76),*pt(73,-76),W,9,a)
    d.l(*pt(-47,-51),*pt(-47,41),W,4,.64*a)
    return pt(64,-76)
def hand(d,x,y,a):
    if a<=.01:return
    c='CE8869';skin='F8C291'
    d.l(x+125,y+115,x+166,y+149,c,82,a)
    d.box(x+131,y+106,117,104,c,a,47)
    d.box(x+129,y+103,112,102,skin,a,46)
    d.l(x+84,y+98,x+3,y+25,c,46,a)
    d.l(x+83,y+95,x,y+22,skin,42,a)
    d.l(x-6,y+20,x+4,y+30,'FFE0BA',14,a)
    for i in [0,1,2]:
        p=x+86+35*i;q=y+81-6*i
        d.l(p+3,q+31,p+4,q,c,39,a)
        d.l(p+2,q+27,p+2,q-3,skin,36,a)
    d.l(x+126,y+101,x+53,y+117,c,39,a)
    d.l(x+128,y+98,x+52,y+113,skin,36,a)
    d.l(x+103,y+169,x+201,y+119,'25899C',49,a)
def closeup(d):
    t=d.t
    tank(d,1336)
    feed(d,540,866)
    d.box(540,749,142,227,'6788A6',1,19)
    d.l(512,667,512,832,'B7DDE1',42)
    d.box(540,853,177,49,'C9D7CD',1,15)
    d.l(499,875,581,875,INK,8)
    h=sm(t,6.96,8.62)-sm(t,10.16,11.38)+sm(t,14.76,16.63)
    f=sm(t,5.69,6.69)
    y=878+198*(1-h)
    x=540+268*(1-f)
    if f<.96:
        jet(d,540,879,1334,1)
    elif h<.998:
        jet(d,540,879,y,min(1,(1-h)*5))
        for j in [-1,1]:
            path=[(540,y-5),(540+j*96,y-7),(540+j*126,y+8),(540+j*136,y+24)]
            d.path(path,JET,12,(1-h**6))
            jet(d,540+j*136,y+24,1332,min(.68,(1-h)*5),j*.2)
    d.box(x,y+54,219,56,COPPER,1,12)
    d.box(x,y+24,240,48,SEAL,1,17)
    d.l(x-93,y+10,x+87,y+10,'FF9EA6',6,.88)
    hand(d,x+5,y+82,1)
    d.tag('Cao su',x-248,y+27,38,'FFADBC',f,bg=BG)
    d.arrow(741,1074,741,923,GOLD,9,sm(t,5.48,6.49)*(1-sm(t,8.11,8.87))+sm(t,13.77,15.78))
    d.tag('Khép kín' if h>=.998 else 'Còn khe',273,1210,35,MARK if h>=.998 else JET,f,bg=INK)
def pivot(d,bx,by,r,xp,yp,a):
    if a<=.001:return
    d.box(X,903,44,132,'4C7188',a,14)
    d.l(X-11,855,X-11,934,'92B8CA',6,a)
    for y in (858,893):bolts(d,X,y,12,a)
    xa,ya=(xp,yp+43) if r<0 else (X,Y)
    d.l(xa,ya+5,bx,by+5,'442E26',25,a)
    both(d,xa,ya,bx,by,COPPER,22,a)
    bolts(d,X,Y,26,a)
def tank_test(d):
    t=d.t;k=d.k
    covered=(k==8 and t<7.34)
    spill=0
    lift=0
    a=1
    cy=Y;h=TARGET;water=0;r=R;off=0
    cap=1
    if k==1:
        water=sm(t,.18,.76)-sm(t,8.24,8.74)
        h=1254-345*sm(t,.42,8.91)
        cy=h-34-254*(1-sm(t,11.02,12.69))+sin((t-12.69)*6)*25*(1-sm(t,12.69,14.58))
        a=sm(t,10.67,11.35)
        r=226
    if k==2:
        f=sm(t,.43,1.98)-sm(t,2.28,3.68)
        h=909+176*f+74*sm(t,11.36,14.82)
        cy=h-34+sin(t*5)*4*(1-sm(t,10,13))
        r=226
    if k==4:
        move=sm(t,7.99,10.14)
        r=-119+345*move
        h=1161
        cy=Y+178*(1-sm(t,2.83,4.22)+sm(t,6.53,7.97)-sm(t,12.68,14.5)+sm(t,15.31,16.27))
        off=55*(1-move)
        cap=sm(t,.22,1.23)*(1-sm(t,7.77,8.38)+sm(t,9.69,10.31))
        lift=sm(t,2,2.49)-sm(t,5.82,6.91)+sm(t,12.06,12.63)-sm(t,14.78,15.39)
        water=sm(t,14.97,16.2)
    if k==5:
        r=226-135*sm(t,3.52,6.57)
        h=TARGET+172*(sm(t,12.17,13.37)-sm(t,13.37,15.36))
        cy=h-34
        spill=1-sm(t,4.48,6.76)
    if k==6:
        lift=sm(t,.21,1.17)-sm(t,5.17,6.1)
        h=TARGET+176*(1-sm(t,.49,3.1)+sm(t,6.52,8.78)-sm(t,8.79,16.65))
        cy=Y+176*(1-sm(t,.79,2.66)+sm(t,6.52,8.78)-sm(t,8.79,16.65))
        off=37*(1-sm(t,3.4,5.37))
    if k>=7:
        if k==7:delta=173*(sm(t,3.91,7.26)-sm(t,7.31,15.46))
        else:delta=132*(1-sm(t,4.63,7.13)+sm(t,9.25,11.46)-sm(t,11.78,16.29))
        h=TARGET+delta
        cy=h-34
    # Lever radius is fixed. At closure the arm is horizontal.
    sv=(cy-Y)/L
    cv=sqrt(max(.0001,1-sv**2))
    bx=X+L*cv
    if k==1:bx=718
    if k==2:bx=718-411*sm(t,5.48,8.7)+474*sm(t,10.27,13.4)
    xp=X+r*cv;yp=Y+r*sv-43
    nx=X+r;ny=Y-43-off
    tank(d,h,covered)
    feed(d,nx,ny,covered)
    if k in (1,2):
        if k==1:jet(d,nx,ny,h,water)
        d.dot(nx,811,25,'5B96A2')
        d.l(nx-32*(1-water),811-31*water,nx+32*(1-water),811+31*water,SEAL,14)
    amount=sm(t,11.93,14.81) if k==2 else 1 if k>=4 else 0
    if k>=6:water=min(1,max(0,(yp-ny)/28))* (sm(t,6.86,8.42) if k==6 else 1)
    if k>=4 and water>.008:
        jet(d,nx,ny,yp,water)
        d.l(nx,yp-4,xp-48,yp-2,JET,9,water)
        jet(d,xp-49,yp-2,h,water,.5)
    if k==5 and spill>.001:
        z=(t*1.61)%1
        d.ball(xp-45,yp+z*z*(h-yp-1),11,JET,spill*(1-z**18))
    pivot(d,bx,cy,r,xp,yp,amount)
    if k>=4:pad(d,xp,yp,cap)
    rim(d,bx,cy,t,a)
    if cy+83>h:
        radius=sqrt(max(0,84**2-(h-cy)**2))
        d.l(bx-radius,h,bx+radius,h,'61E1F8',6,.7*a)
    if lift>.01:hand(d,bx,cy+83,lift)
    if k==1:
        d.dot(915,TARGET,54+8*sin(3*t),MARK,(sm(t,2.26,3.01)-sm(t,7.49,8.35)),5)
        d.arrow(885,TARGET-12,885,911,'FD916B',8,sm(t,6.98,8.2)*(1-sm(t,9.3,10.84)))
    elif k==2:
        y=832+231*(sm(t,0,.59)-sm(t,.64,1.56))
        q=sm(t,1.91,3.74)
        lx,ly=cup(d,370,y,sm(t,.33,.85)*(1-q**3),1-sm(t,3.54,4.54),1.97*q)
        jet(d,lx,ly,h,sm(t,2.18,2.54)-sm(t,3.41,3.76))
        d.tag('Chốt xoay',X,1069,36,W,amount,bg=INK)
        d.l(X,1040,X,983,GLASS,3,amount)
    elif k==4:
        p=sm(t,2.55,3.44)-sm(t,6.31,7.11)
        q=sm(t,12.7,13.41)-sm(t,15.02,15.66)
        d.arrow(902,1106,902,925,GOLD,9,p+q)
        d.arrow(202,946,202,1062,'FF7C82',8,p)
        d.arrow(600,1046,600,918,MARK,8,q)
        d.tag('Ngược chiều',544,1282,42,'FF99A3',p,bg=BG)
        d.tag('Cùng chiều',544,1282,42,MARK,q,bg=BG)
    elif k==5:
        p=sm(t,7.22,8.71)-sm(t,12.31,12.99)
        d.arrow(bx,1160,bx,cy+85,GOLD,12,p)
        d.arrow(xp,1129,xp,964,'FF91A5',19,p)
        d.tag('Ép mạnh hơn',xp,1199,33,W,p,bg=INK)
        q=sm(t,12.69,13.51)
        for x,dy,c in [(X+R,172*R/L,'FF91A5'),(X+L,172,GOLD)]:
            xx=x+81 if x<X+140 else x+110
            d.l(xx,Y,xx,Y+dy,c,6,q)
            for yy in [Y,Y+dy]:d.l(xx-14,yy,xx+14,yy,c,6,q)
        d.tag('Đi ít',X+R+81,1235,36,'FF91A5',q,bg=INK)
        d.tag('Đi xa',X+L+60,1235,36,GOLD,q,bg=INK)
    elif k>=6:
        if k==7:
            y=843+287*(sm(t,2.12,3.58)-sm(t,3.7,5.84))
            cup(d,223,y,sm(t,3.08,4.25),sm(t,1.11,2.61)-sm(t,5.68,6.51))
        if not covered:
            # Separate close view clarifies how the small gap controls the stream.
            right=770
            gap=max(0,yp-ny)
            d.box(right,678,325,224,'426377',1,27)
            d.box(right,678,317,216,BG,1,25)
            d.box(right,607,68,61,'79A0B8',1,7)
            d.box(right,637,95,17,'D9D7BA',1,6)
            ty=645+1.36*gap
            d.box(right,ty+23,141,28,GOLD,1,7)
            d.box(right,ty+11,160,22,SEAL,1,7)
            if water>.06:
                d.l(right,647,right,ty-2,JET,16,water)
                d.l(right,ty-3,right-89,ty-3,JET,10,water)
                d.l(right-89,ty-3,right-103,ty+23,JET,9,water)
            d.tag('Còn khe' if gap>1 else 'Khép kín',right,761,30,MARK if gap<=1 else W)
            d.l(603,732,442,875,GLASS,3,.68)
            d.dot(nx,max(ny,yp-13),50,GLASS,.72,4)
def draw(d):
    if d.k==3:closeup(d)
    else:tank_test(d)

