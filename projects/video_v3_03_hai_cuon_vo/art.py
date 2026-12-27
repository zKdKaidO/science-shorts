"""Thí nghiệm kéo hai tập vở xen lá. Đường dốc đổi theo độ lồng thực."""
from math import copysign, sin, cos, pi, hypot
from core.minh_hoa import sm, mix, W, col
from core.visual import vector_layer, stamp

THEME='BDA1F9','1D1A34'
INK='FFE175'
SUN='FFCA54'
SKY='64DBE4'
RED='FF795F'
PINK='FFAB8C'
PAPER='FFEFCE'
SFX=[dict(khung=i,t_hh=t,am=a,muc=-34,ly_do=c) for i,t,a,c in [
    (1,3.4,'paper','Kéo rời hai tập'),(1,8.7,'paper','Trang đầu mở'),
    (1,12.15,'paper','Lồng những tờ còn lại'),(3,1.05,'paper','Thử kéo một tờ'),
    (3,4.4,'thud','Đè tờ giấy dưới quyển sách'),(5,7.24,'tick','Dây căng trên hộp'),
    (8,15.96,'paper','Rút được hai cuốn vở')]]

def box(p,c,x,y,w,h,r,a=1,k=0):
    p.shape(c,(x+r,y),(x+w-r,y),(x+w,y,x+w,y+r),(x+w,y+h-r),(x+w,y+h,x+w-r,y+h),(x+r,y+h),(x,y+h,x,y+h-r),(x,y+r),(x,y,x+r,y),a=a,k=k)

def cover(p,right):
    c,edge,shade=('7CE1E4/25ADBF/197791','A2F2F5','185B73') if right else ('FFE08A/FFBB46/EF842D','FFF3AE','B15D37')
    p.oval('090B1B',3,70,280,360,.85,k=3)
    box(p,shade,-161,-209,327,466,16)
    box(p,'C9BCAF/FFEDD0',-159,-210,315,455,12)
    for j in range(5):p.line('BFA888',1.4,(-149,227+4*j),(142,227+4*j))
    box(p,c,-165,-231,329,457,16,k=1)
    box(p,edge,-162,-229,323,453,14,.8)
    box(p,c,-160,-227,319,449,13,k=1)
    for i in range(8):
        p.line(edge,2,(-88+26*i,-188),(-88+26*i,188),a=.19)
    for i in range(15):
        p.line(edge,2,(-108,-182+26*i),(106,-182+26*i),a=.21)
    g=1 if right else -1
    box(p,shade,136*g-17,-228,34,452,13,.88)
    p.line(edge,3,(113*g,-224),(113*g,220),a=.9)
    for j in range(11):
        h=-196+38*j
        p.oval('273144',128*g,h,7)
        p.line('DAE0E2',5,(130*g,h),(160*g,h-8))
    box(p,'FFFAE7',-97,-155,194,119,12)
    box(p,shade,-91,-149,182,107,10)
    box(p,'FFFBF2',-88,-146,176,101,8)
    for j in range(3):p.line('9BA3A8',2.2,(-68,-117+25*j),(70,-117+25*j))
    # Two distinct cover motifs: a geometric sun and a stylized wave.
    if right:
        for j in range(3):
            p.line('D3F9F3',7,(-78,76+j*23),(-17,15+j*23,22,134+j*23,80,72+j*23))
    else:
        p.oval('FFF4BF',0,90,38)
        for j in range(12):
            a=pi*j/6
            p.line('FFF1AE',6,(51*cos(a),90+51*sin(a)),(68*cos(a),90+68*sin(a)))

def face(d):
    t=d.t
    apart=sm(t,2.95,4.35)*(1-sm(t,6.4,7.7))
    for i,side in enumerate((-1,1)):
        x=506+side*(133+130*apart)
        y=956+side*32+7*sin(t*2+side)
        with vector_layer(d.img) as p:
            stamp(p,cover,x,y,s=1.12,r=side*(.14-.1*apart),args=(i,))
        j=sm(t,1.8,2.5)*(1-sm(t,5,5.55))
        d.arrow(x,1334,x+146*side,1334,(SUN,SKY)[i],11,j,j)

def spine(d,x,y,h,factor,side,alpha=1):
    main,shade=(SUN,'B15E40') if side==-1 else (SKY,'186482')
    w=29*factor
    d.box(x,y,w+8,h+11,shade,alpha,9)
    d.box(x,y-3,w,h+5,main,alpha,8)
    d.l(x+side*w*.33,y-h*.44,x+side*w*.33,y+h*.44,W,3*factor,.63*alpha)
    for j in (-1,0,1):
        d.dot(x,y+j*h*.3,4.5*factor,shade,alpha)
        d.l(x+side*w*.66,y+j*h*.3-3*factor,x,y+j*h*.3,'E3E8E8',3*factor,alpha)

def stack(d,y=970,x=510,span=718,length=552,h=11,n=7,scale=1,seq=1,focus=0,press=0,peel=0):
    # Same sheet count on both sides. When there is no overlap, both piles flatten.
    left=x-span/2; right=x+span/2
    start=right-length
    end=left+length
    engaged=sm(2*length-span,0,29)
    d.glow(x,y+2*n*h,562,71,'070717',.57)
    for i in range(2*n-1,-1,-1):
        j=i//2
        s=i%2
        before=(j-(n-1)/2)*h
        contact=(i-(2*n-1)/2)*h
        level=mix(before,contact,engaged)
        pc=sm(seq*2*n,2*n-i-1,2*n-i)
        if pc<.003: continue
        slide=(1-pc)**2
        sign=1 if s else -1
        sx=(right if s else left)+sign*slide*210
        sy=y+before-slide*294
        ex=sx-sign*length
        ey=y+level-slide*230
        mid=ex+sign*max(0,2*length-span)
        if engaged<.001:mid=(sx+ex)/2
        base=(('2D9CA7','70DEE9','C0FDFB') if s else ('BE7632','FFCA55','FFF0BA'))
        mark=(i==0 and focus>0)
        pts=[(sx,sy),(mid,ey),(ex,ey)]
        if abs(mid-ex)<.01:pts=pts[:2]
        if pc<1:pts.insert(1,((sx+mid)/2,(sy+ey)/2-46*slide))
        d.path([(px,py+h*.25) for px,py in pts],base[0],h*.92,pc)
        d.path(pts,base[1],h*.76,pc)
        d.path([(px,py-h*.24) for px,py in pts],base[2],max(1.45,h*.23),pc*.92)
        if mark:
            d.path(pts,'FFF3A0',h*.89,focus)
            d.dot(mid,ey,10,'E9614C',focus)
            d.dot(mid,ey,4,'FFF0B5',focus)
        if pc<1:d.dot(ex,ey,10,W,.75*pc)
    for s in (-1,1):
        spine(d,x+s*span/2,y,n*h,scale,s)
    steep=y-(2*n-1)*h*.5
    low=y-(n-1)*h*.5
    if press:
        for s in (-1,1):
            d.arrow(x+s*span/2,y-n*h*.5-91,x+s*(span/2+100*scale),y-n*h*.5-91,W,9,press,press)
    return left,start,end,right,low,steep

def bracket(d,x,a,b,c,alpha=1):
    d.l(x,a,x,b,c,3,alpha)
    d.l(x-12,a,x+12,a,c,4,alpha)
    d.l(x-12,b,x+12,b,c,4,alpha)

def sheet_under_book(d):
    t=d.t
    z=sm(t,3.3,4.6)
    u=sm(t,.65,1.9)*156*(1-sm(t,2.48,3.32))+sm(t,5.4,7)*26
    with vector_layer(d.img) as p:
        p.oval('0E0B1D',514,1156,586,140,.66,k=3)
        p.rect('59506F',-2,1144,1086,16)
        p.rect('F5AF46',102-u,1128,777,16)
        p.shape('FFDD82',(102-u,1128),(170-u,1058),(949-u,1058),(879-u,1128))
        for j in range(7):p.line('D18D47',2,(173-u,1060+10*j),(854-u,1060+10*j))
        box(p,'265373',285,896,498,232,16)
        box(p,'EDE3CA/B6A98F',306,913,469,196,10)
        for j in range(14):p.line('998D82',2,(334,934+j*12),(772,934+j*12),a=.53)
        p.shape('369FB2/204F75',(286,904),(367,819),(844,819),(788,904))
        p.line('87F4EB',4,(291,903),(781,903))
        box(p,'277994/24536C',282,899,57,224,11,k=1)
        p.line('F5BC56',5,(291,946),(330,946));p.line('F5BC56',5,(291,1062),(330,1062))
        # Pressing fingertip with nail viewed from the side.
        with p.group(y=-180*(1-z)):
            p.shape('FFCE9E/DE9168',(415,841),(421,760,469,724,535,729),(697,727),(984,723),
                    (1183,706),(1164,868),(847,838),(709,848),(520,863),(439,879,415,841),a=z)
            for j in range(3):box(p,'FFC59D/D97B5C',407+69*j,765,85,103,35,z)
            box(p,'A05965/713554',772,692,335,164,16,z)
    for j in range(3):
        xx=402+j*128
        d.arrow(xx,949,xx,1100,RED,9,z,z)
    d.arrow(743+u*.65,1240,580,1240,SUN,12)
    d.tag("Lực ép",323,726,39,PINK,z)

def rope(d):
    t=d.t
    pull=sm(t,6.55,8.1)
    h=974
    with vector_layer(d.img) as p:
        p.oval('100E1D',524,1260,511,85,.65,k=3)
        p.shape('FFE1A2/F0AF61',(326,h),(400,914),(792,914),(719,h))
        p.shape('CB7942/955337',(719,h),(792,914),(792,1182),(719,1244))
        p.rect('CAA06C/DA8443',326,h,393,270)
        p.rect('FADF97',477,h,78,270,.65)
        p.line('AE6836',3,(515,h),(515,1242))
        p.line('FFE6B7',5,(326,h),(719,h))
        box(p,'FCEDCB',350,1128,102,70,7)
        for j in range(13):p.rect('44404A',361+6*j,1141,2+j%3,36)
        box(p,'9F562E',583,1114,103,92,10)
    for x in [617,654]:
        d.arrow(x,1187,x,1132,PAPER,5)
    for s in (-1,1):
        start=521+s*201
        end=521+s*391
        drop=mix(20,210,pull)
        d.l(start,h-6,end,h-6+drop,SUN,15)
        d.l(start,h-10,end,h-10+drop,PAPER,4)
        d.arrow(end-s*66,h+drop+34,end,h+drop+102,SUN,9,pull,pull)
        d.arrow(start-s*40,h+19,start-s*40,h+137,RED,11,pull,pull)
    d.l(320,h-6,722,h-6,SUN,15)
    d.l(320,h-10,722,h-10,PAPER,4)

def slope_zoom(d,x,y,w,drop,alpha):
    if alpha<=0:return
    for i in range(5):
        yy=y+i*32
        pts=[(x,yy+drop-i*11),(x+w,yy),(929,yy)]
        d.path(pts,'875539' if i%2==0 else '317589',31,alpha)
        d.path(pts,SUN if i%2==0 else SKY,24,alpha)
        d.path([(a,b-8) for a,b in pts],('FFF9C4' if not i%2 else 'D3FAFF'),4,alpha*.87)
    d.dot(x+w,y,13,RED,alpha)
    d.dot(x+w,y,5,W,alpha)

def draw(d):
    t=d.t;k=d.k
    d.glow(518,992,850,700,'7258A7',.18)
    for j in range(14):
        x=41+77*j
        d.l(x,528,x,1447,'EACBFF',1.6,.07)
    for j in range(12):
        y=562+77*j
        d.l(0,y,1080,y,'DBBAF9',1.6,.07)
    if k==1:
        if t<8.05: face(d)
        else:
            phase=sm(t,8.1,15.05)
            seq=mix(.085,1,phase)
            stack(d,1082,span=700,length=544,h=19,n=6,seq=seq)
            for i in (-1,1):
                w=i*355+510
                d.tag("A" if i<0 else "B",w,1260,43,SUN if i<0 else SKY)
            d.tag("Nhìn từ mép vở",514,658,41,PAPER,sm(t,8.08,8.5))
            d.arrow(498,717,498,882,W,9,sin(pi*phase))
    elif k==2:
        pull=sm(t,3.15,5)
        zoom=sm(t,8,11.6)
        v=14*pull+3*pull*sin(t*11)*(1-zoom)
        stack(d,970,span=693+v,length=542,h=14+10*zoom,n=6,press=.1+.9*pull)
        for i in range(6):
            q=sm(t,9+i*.46,9.6+i*.46)
            y=970+(-5+i*2)*(14+10*zoom)
            d.l(437,y,612,y,W,5,q*.7)
            d.dot(437+175*q,y,6,W,q)
        d.tag("Ma sát",517,1249,49,PAPER,sm(t,11,12.5))
    elif k==3:
        if t<9.5: sheet_under_book(d)
        else:
            stack(d,985,span=661,length=521,h=16,n=7)
            for i in range(2):
                a=sm(t,10.6+1.6*i,11.4+1.6*i)
                s=2*i-1
                d.arrow(514+s*238,794,514+s*412,794,SUN if not i else SKY,13,a,a)
            d.tag("?",510,666,84,RED,sm(t,13.5,14.7))
            d.arrow(510,736,510,826,RED,11,sm(t,13.4,14.7))
    elif k==4:
        sc=sm(t,1.6,3.3)
        w=14+17*sc
        left,start,end,right,y0,y1=stack(d,970,span=738,length=518,h=w,n=5,scale=1.35,focus=sm(t,13.0,14))
        one=sm(t,3.5,4.6)
        both=sm(t,7.9,10)
        bracket(d,left-49,970-w*2.5,970+w*2.5,SUN,one)
        bracket(d,512,970-5*w,970+5*w,W,both)
        d.tag("Một cuốn",238,1226,38,SUN,one)
        d.tag("Hai cuốn",619,1226,38,SKY,both)
        x=mix(left,start,sm(t,13.05,15.5))
        y=mix(y0,y1,sm(t,13.05,15.5))
        d.arrow(x-15,y-125,x,y-25,PAPER,10,sm(t,12.8,13.2))
    elif k==5:
        if 4.1<=t<12.28:
            rope(d)
            return
        show=sm(t,.35,2.8) if t<4.1 else 1
        slope_zoom(d,132,849,370,183,1)
        u=show
        x=132+370*u; y=1032-183*u
        d.l(132,1032,x,y,W,7,show)
        d.dot(x,y,16,RED,show)
        d.arrow(502,851,502,1104,RED,15,sm(t,12.8,14.9))
        d.tag("Gáy vở",173,1222,42,SUN)
        d.tag("Vùng lồng",715,1222,42,SKY)
    elif k==6:
        if t<8.25:
            slope_zoom(d,159,925,364,180,1)
            # Move the magnified triangle above the sheets; the vector is parallel to the sheet.
            tension=sm(t,.34,2.7);side=sm(t,4.5,6.25);down=sm(t,6.25,7.5)
            d.l(523,921,523,648,W,2,.42*tension)
            d.arrow(523,650,159,830,SUN,12,tension,tension)
            d.arrow(523,650,159,650,W,10,side,side)
            d.arrow(159,650,159,830,RED,11,down,down)
            d.tag("Lực kéo",718,663,41,SUN,tension)
            d.tag("Lực ép",710,796,41,PINK,down)
        else:
            pull=sm(t,11.9,14.65)
            _,a,b,_,_,y=stack(d,972,span=668+20*pull,length=529,h=21,n=6,focus=.72,press=pull)
            for i,x in enumerate([a,b]):
                s=2*i-1;on=sm(t,8.3+.7*i,9.5+.7*i)
                d.arrow(x,972+s*244,x,972+s*(135-66*pull),RED,13,on,on)
            d.tag("Kẹp chặt hơn",509,1341,44,W,sm(t,12.6,14.3))
    elif k==7:
        # Track force propagation from both surfaces inwards.
        n=7; h=24
        _,a,b,_,_,_=stack(d,995,span=714,length=550,h=h,n=n,focus=sm(t,1.2,2.2))
        for j in range(n):
            on=sm(t,1.86+j*1.94,2.9+j*1.94)
            pulse=on*(1-sm(t,3.6+j*1.94,4.35+j*1.94))
            if on<=.01:continue
            for s in (-1,1):
                y=995+s*(n-j-.5)*h
                x=(a+58 if s<0 else b-58)
                d.l(x,y,x-s*146,y,RED,8+1.35*j,.52*on)
                d.l(x,y,x-s*146,y,'FFFAD9',13,pulse)
                d.arrow(x,y+s*132,x,y+s*9,'FF775E',13,pulse,pulse)
                d.dot(x,y,8,PAPER,pulse)
        pull=sm(t,5.8,7.3)
        d.arrow(273,712,113,712,SUN,10,pull,pull)
        d.arrow(747,1278,907,1278,SKY,10,pull,pull)
        d.tag("Lớp ngoài",511,698,41,PAPER,1-sm(t,6,7.25))
        d.tag("Các lớp giữa",504,696,41,PAPER,sm(t,9.25,11.5))
    else:
        short=sm(t,1.64,4.35);pull=sm(t,15.18,17.66)
        for j,y in enumerate((808,1210)):
            span=506+((232*short+188*pull) if j else 0)
            left,start,end,right,low,high=stack(d,y,span=span,length=423,h=16,n=5,scale=.93,focus=sm(t,6.6,8)*(1-pull))
            d.tag("Lồng nông" if j else "Lồng sâu",504,y-185,38,SKY if j else SUN,short)
            on=sm(t,6.35,8.3)*(1-sm(t,14.9,15.6))
            d.l(left,low,start,low,W,3,on)
            d.l(start,low,start,high,W,3,on)
            d.l(left,low,start,high,PAPER,7,on)
            if on>0:
                along=sm(t,7.7,10.75)
                d.dot(mix(left,start,along),mix(low,high,along),10,RED,on)
            for s in (-1,1):
                d.arrow(510+s*59,y+124,510+s*179,y+124,PAPER,8,pull*j)
        d.tag("Cùng số tờ",510,1412,37,PAPER,1-sm(t,14.8,16.1))
