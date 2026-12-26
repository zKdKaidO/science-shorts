"""Bảng Galton bốn tầng, quỹ đạo rẽ qua từng chốt và đếm số đường."""
from itertools import product
from random import Random
from math import sin,cos,floor,pi
from core.minh_hoa import sm,mix,along,W,C,A,R
from functools import lru_cache

THEME=('53CABD','112536')
ACCENTS={1:['hộp giữa'],2:['hai hướng'],3:['cùng một chỗ'],4:['bốn lần'],5:['sáu cách'],6:['mười sáu đường'],7:['bảng thật'],8:['ngọn đồi']}
SFX=[dict(khung=k,t=t,am='tick',muc=-29,ly_do=s) for k,t,s in [
(1,5.14,'Viên thứ nhất chạm đáy'),(1,7.53,'Viên thứ hai vào giữa'),(2,1.63,'Gắn chốt giữa'),(2,14.65,'Thêm hai chốt'),(3,8.54,'Hai nhánh gặp nhau'),(4,2.73,'Hoàn thiện hàng cuối'),(5,10.67,'Đổi vị trí thẻ'),(5,12.35,'Đổi tiếp thẻ'),(8,4.49,'Hoàn chỉnh dãy dự đoán')]]
BG='092035';BOARD='153B50';RIM='B87942';SHINE='F0CA86';ICE='8BD9D0';BLUE='59CBFA';GOLD='FFBE5A';PINK='F79089'
X=540;Y=774;DX=72;DY=100;BOTTOM=1380;BTOP=1162
COLS=[X+(2*j-4)*DX for j in range(5)]
FULL=list(product((-1,1),repeat=4))
MID=[s for s in FULL if sum(s)==0]
_rng=Random(311)
RUN=[tuple(2*_rng.getrandbits(1)-1 for k in range(4)) for j in range(32)]
def idx(path):return 2+sum(path)//2
def counts(paths):return [sum(idx(p)==j for p in paths) for j in range(5)]
def bound(v):return max(0,min(1,v))
def mount(d,x,y):
    d.dot(x,y,12,'704122')
    d.dot(x,y,10,'EED8A4')
    d.l(x-6,y+4,x+6,y-4,'8A4F36',4)
def peg(d,x,y,a):
    if a<=.01:return
    d.dot(x+3,y+6,18,'05162A',a*.57)
    d.dot(x,y,17,'764D2C',a)
    d.dot(x,y,15,'FFC568',a)
    d.dot(x-1,y-2,10,'F9E7B6',a)
    d.dot(x+1,y,6,'B57B46',a)
def frame(d,n=4,header='',peg_times=None,shield=1):
    t=d.t
    d.box(X,1023,917,947,'04152A',1,42)
    d.box(X,1012,904,937,'744622',1,32)
    d.box(X,1003,903,938,RIM,1,35)
    d.box(X,1001,873,911,SHINE,1,30)
    d.box(X,1001,854,890,'795333',1,23)
    d.box(X,1002,837,876,BOARD,1,20)
    d.box(X,991,798,824,BG,.56,17)
    for x in [117,963]:
        for y in [564,1441]:mount(d,x,y)
    for j in range(10):
        y=711+j*65
        d.l(159,y,919,y,ICE,2,.082)
    if header:d.tag(header,540,607,34,W)
    for a in [-1,1]:
        d.poly([(X+122*a,652),(X+37*a,698),(X+37*a,716),(X+28*a,716),(X+28*a,693),(X+109*a,652)],'6989A2')
        d.path([(X+122*a,651),(X+35*a,696),(X+35*a,712)],ICE,9)
        d.l(X+98*a,652,X+129*a,652,W,6)
    for row in range(n):
        a=1
        if peg_times and row in peg_times:a=sm(t,*peg_times[row])
        for j in range(row+1):
            x=X+(2*j-row)*DX;y=Y+DY*row
            peg(d,x,y-32*(1-a),a)
    for j,x in enumerate(COLS):
        a=sm(t,.29*j,.29*j+.69) if d.k==1 else 1
        y=BTOP+(1-a)*43
        for dx in [-DX,DX]:
            d.l(x+dx,y,x+dx,BOTTOM,'628CA0',10,a)
            d.l(x+dx-2,y,x+dx-2,BOTTOM,ICE,4,a)
        d.l(x-DX,y,x+DX,y,ICE,3,.51*a)
        d.l(x-DX,BOTTOM,x+DX,BOTTOM,'ACC1C6',11,a)
        d.l(x-DX+8,BOTTOM-1,x+DX-8,BOTTOM-1,'D7EFE3',4,a)
    if shield>.01:
        s=44*(1-shield)
        d.box(X+s,1021,810,758,ICE,.042*shield,16)
        d.l(138+s,675,138+s,1360,'C8F4F2',5,.51*shield)
        d.l(938+s,675,938+s,1360,'C8F4F2',5,.51*shield)
        for x,y in [(185,817),(825,827)]:
            for q in [0,26]:
                d.l(x+q+s,y+13,x+q+s+64,y-102,W,9,.12*shield)
def bead(d,x,y,c=GOLD,r=19,a=1):
    d.dot(x+2,y+4,r,'000F1E',.5*a)
    d.ball(x,y,r,c,a)
    d.dot(x-r*.32,y-r*.36,r*.23,'FCF5E3',.77*a)
@lru_cache(None)
def route(s,drop=0,half=False):
    # The ball starts above a peg at a centre distance of 36 px.
    # An initial side impulse sends it past the peg before gravity takes over.
    pts=[(X,667),(X,688),(X,711),(X,Y-36)]
    x=X;y=Y-36
    for step in s:
        for j in range(1,16):
            f=j/15
            pts.append((x+step*DX*f,y+(DY+18)*f*f-18*f))
        x+=DX*step;y+=DY
    if not half:
        start=y
        for j in range(1,12):
            f=j/11
            pts.append((x,start+(BOTTOM-24-start-drop)*f*(.4+.6*f)))
    return pts
def guide(d,s,f,c,a=1,b=True,half=False,w=6,drop=0):
    path=route(s,drop,half)
    f=bound(f)
    if a<=.01 or f<=0:return
    n=int(f*(len(path)-1))
    x,y=along(path,f)
    d.path(path[:n+1],c,w,a*.86)
    if n<len(path)-1:d.l(*path[n],x,y,c,w,a*.86)
    if b:bead(d,x,y,c,18,a)
def cards(d,s,a=1,prev=None,progress=1):
    for j,step in enumerate(s):
        u=j
        if prev is not None:
            ordnum=s[:j].count(step)
            u=[n for n,old in enumerate(prev) if old==step][ordnum]
        x=540+109*(mix(u,j,progress)-1.5)
        y=610+(1 if j>u else -1 if j<u else 0)*33*sin(pi*progress)
        c=BLUE if step<0 else GOLD
        d.box(x,y,96,57,c,a,13)
        d.arrow(x-18*step,y,x+18*step,y,BG,7,a)
def countbox(d,j,v,a=1,c=W):
    d.tag(str(v),COLS[j],1417,41,c,a)
def first(d):
    t=d.t;frame(d,0,shield=0)
    for i,start in enumerate([3.48,6.24]):
        z=bound((t-start)/(1.66 if i==0 else 1.29))
        y=658+z*z*(BOTTOM-25-40*i-658)
        if t>start+1.66-i*.37:
            y-=18*max(0,sin((t-start-1.66+i*.37)*12))*(1-sm(t,start+1.66-i*.37,start+1.98-i*.37))
        bead(d,540,y,GOLD if i==0 else BLUE,19,sm(t,start-.4,start))
    h=sm(t,7.51,8.39)
    d.tag('2 viên',540,1260,37,W,h)
    z=sm(t,10.29,11.53)
    for s,c in [(-1,BLUE),(1,GOLD)]:
        d.arrow(540,824,540+s*179,1008,c,9,z)
        d.tag('Trái' if s<0 else 'Phải',540+s*209,1065,36,c,z)
    if t<3.47:
        for j,x in enumerate(COLS):countbox(d,j,j+1,sm(t,j*.28+.26,j*.28+.66)*(1-sm(t,2.24,3.44)),ICE)
def second(d):
    t=d.t
    g=sm(t,6.48,8.81)
    frame(d,2,peg_times={0:(.61,1.76),1:(13.21,15.05)},shield=g)
    q=sm(t,3.36,5.46)
    if t<3.72:bead(d,540,667+71*sm(t,2.1,3.58))
    for s,c in [(-1,BLUE),(1,GOLD)]:
        guide(d,(s,),q,c,1,True,True)
        d.tag('Trái' if s<0 else 'Phải',540+s*192,837,36,c,sm(t,4.55,5.86))
    if 6.19<t<10.86:
        d.tag('Mặt chắn',542,1028,39,ICE,sm(t,6.22,7.36)-sm(t,9.35,10.6))
def third(d):
    t=d.t;frame(d,2)
    for s,begin,c in [((-1,-1),.3,BLUE),((-1,1),2.25,PINK),((1,1),4.48,GOLD),((1,-1),7.58,ICE)]:
        q=sm(t,begin,begin+1.88)
        guide(d,s,q,c,1,True,True)
    z=sm(t,9.11,10.67)
    d.dot(540,Y+2*DY-36,33+3*sin(4*t),W,z,4)
    for j,qty in enumerate([1,2,1]):
        a=sm(t,11.45 if j==1 else 14.88,13.31 if j==1 else 16.14)
        x=COLS[1+j]
        d.tag(str(qty),x,1035,54,GOLD if j==1 else W,a)
    d.tag('Số đường tới',540,1123,34,W,sm(t,10,11.48))
def fourth(d):
    t=d.t;frame(d,4,peg_times={2:(.05,1.43),3:(1.31,2.84)})
    f=sm(t,3.33,7.04)
    for j in range(4):d.tag(str(j+1),218,Y+j*DY,35,ICE,sm(f,.19*j,.19*j+.15))
    guide(d,FULL[0],f,BLUE)
    q=sm(t,11.87,12.59)
    d.tag('0 lần phải',X,608,36,BLUE,q*(1-sm(t,13.18,13.64)))
    p=sm(t,13.39,16.39)
    guide(d,(-1,1,-1,-1),p,GOLD)
    d.tag('1 lần phải',X,608,36,GOLD,sm(t,13.67,14.14))
    d.l(COLS[0]-51,1414,COLS[0]+51,1414,BLUE,6,q)
    d.l(COLS[1]-51,1414,COLS[1]+51,1414,GOLD,6,sm(p,.82,1))
def fifth(d):
    t=d.t
    steps=[.23,10.43,12.07,13.12,14.1,15.02]
    frame(d)
    j=max([n for n,s in enumerate(steps) if s<=t]+[0])
    for i in range(j):
        guide(d,MID[i],1,ICE,.31,False,w=4)
    c=GOLD if j%2==0 else BLUE
    cards(d,MID[j],sm(t,4.52,6.04),MID[j-1] if j>0 else None,sm(t,steps[j],steps[j]+.5))
    if j==0:q=sm(t,.39,4.03)
    else:q=sm(t,steps[j],steps[j]+.84)
    guide(d,MID[j],q,c)
    for i in range(6):
        x=241 if i<3 else 838;y=729+i%3*82
        if i<=j:
            d.box(x,y,160,59,INK if i!=j else '375266',sm(t,6,6.83),11)
            for col,s in enumerate(MID[i]):
                xx=x+(col-1.5)*36
                d.arrow(xx-s*12,y,xx+s*12,y,BLUE if s<0 else GOLD,5,sm(t,6,6.83))
    if t>5.88:
        d.tag(str(j+int(q>.999))+' cách',540,1223,34,W,sm(t,6.02,6.83),bg=BG)
INK='102D42'
def histogram(d,qs,step=31,quantity=True,bars=False,marked=False):
    for j,(v,x) in enumerate(zip(qs,COLS)):
        c=GOLD if j==2 else ICE
        if bars and v>0:
            d.box(x,BOTTOM-4-step*v/2,105,step*v,c,1,5)
            for i in range(1,v):d.l(x-50,BOTTOM-4-i*step,x+50,BOTTOM-4-i*step,INK,2,.55)
        elif v>0:
            for i in range(v):
                d.box(x,BOTTOM-4-(i+.5)*step,103,step-4,c,1,6)
                d.l(x-41,BOTTOM-12-i*step,x+41,BOTTOM-12-i*step,INK,3,.22)
        if quantity:countbox(d,j,v,1,c)
        if marked:
            y=BOTTOM-4-step*2*[1,4,6,4,1][j]
            for n in range(4):d.l(x-54+29*n,y,x-38+29*n,y,W,5,.94)
def sixth(d):
    t=d.t
    f=bound((t-.8)/8.6)*16
    n=int(f)
    frame(d,4,'Dự đoán  ·  '+str(n)+' / 16 đường')
    histogram(d,counts(FULL[:n]),quantity=t<10.32)
    for i,p in enumerate(FULL):
        if i>=n:break
        guide(d,p,1,ICE,.122,False,w=4,half=True)
        # A four-arrow record remains visible after every distinct pass.
        x=228 if i<8 else 852
        y=680+(i%8)*45
        d.box(x,y,146,38,'1F4352',1,9)
        for j,v in enumerate(p):
            xx=x+(j-1.5)*34
            d.arrow(xx-v*11,y,xx+v*11,y,BLUE if v<0 else GOLD,5)
    if n<16:
        s=FULL[n]
        guide(d,s,f-n,GOLD,1,True,w=7,drop=31*counts(FULL[:n])[idx(s)])
    else:
        for j,x in enumerate(COLS):
            if t>=10.32:
                val=[1,4,6,4,1][j]
                d.tag(f'{val}/16',x,1417,34,GOLD if j==2 else W)
        for i,s in enumerate(MID):
            guide(d,s,1,GOLD,sm(t,10.22,11.91)*(1-sm(t,13.48,14.28))*.27,False,True,6)
        for s in (FULL[0],FULL[-1]):
            guide(d,s,1,GOLD,sm(t,13.94,15.41),False,True,7)
def seventh(d):
    t=d.t
    if t<3.7:
        d.photo('galton','Klaus-Dieter Keller',540,1014,900,909,1,0)
        return
    nfloat=min(32,max(0,(t-3.8)*1.22) if t<7.08 else 4+max(0,(t-7.08)*6.8))
    n=int(nfloat)
    frame(d,4,'Ví dụ  ·  '+str(n)+' lượt')
    qs=counts(RUN[:n])
    histogram(d,qs,step=15,quantity=True,bars=True,marked=n==32)
    if n<32:
        p=RUN[n]
        guide(d,p,nfloat-n,GOLD,1,True,False,6,15*qs[idx(p)])
    else:
        d.tag('Dự đoán',540,1118,26,W,1,bg=INK)
        for x in (431,625):
            for j in range(2):d.l(x+j*26,1118,x+14+j*26,1118,W,5)
        z=sm(t,12.91,14.53)
        d.dot(540,697,49,GOLD,z,4)
        d.dot(540,Y,28,GOLD,z,4)
def last(d):
    t=d.t
    frame(d,4,'Dự đoán  ·  16 đường')
    qs=counts(FULL)
    histogram(d,qs)
    pts=[(x,BOTTOM-8-31*qty) for x,qty in zip(COLS,qs)]
    q=sm(t,3.42,5.79)
    for i,(x,y) in enumerate(pts):
        if i<len(pts)-1:
            u=bound(q*4-i);xx,yy=pts[i+1]
            if u>0:d.l(x,y,mix(x,xx,u),mix(y,yy,u),W,7)
        d.dot(x,y,9,W,sm(q,.225*i,.225*i+.079))
    n=bound((t-6)/8.64)*6
    for i,s in enumerate(MID):
        if n>i:
            f=min(1,n-i)
            guide(d,s,f,BLUE if i%2 else GOLD,.37 if f==1 else 1,f<1,False,7,drop=174)
    d.dot(540,1417,25,GOLD,sm(t,14.04,15.36),4)
def draw(d):
    (first,second,third,fourth,fifth,sixth,seventh,last)[d.k-1](d)

