"""Máy ghi địa chấn — lấy trực tiếp vệt mực từ độ lệch ngòi bút so với khay."""
from core.minh_hoa import *

THEME=('68CABD','0B2430')
ACCENTS={1:['một chấm mực'],2:['Có nét rồi'],3:['Nó chưa theo kịp'],4:['Do quán tính','chạy về bên trái'],5:['một đoạn giấy mới'],6:['hai cụm ngoằn ngoèo','đoạn gần thẳng'],7:['như con lắc','lá cản'],8:['chậm đi một nhịp']}
PAPER='FFF2D6'
GRID='CCA882'
EDGE='DE874B'
WOOD='A95B37'
DARKWOOD='5C3029'
INK_DARK='0D2A3C'
STEEL='9FCFD6'
PATINA='2C6474'
LIGHT='FED692'
LEFT='F9534F'
X=510
TIP=1010
RATE=180

def burst(t,start,duration,amplitude,cycles):
    u=(t-start)/duration
    if not 0<u<1:return 0.
    taper=sm(u,0,.145)*sm(1-u,0,.145)
    return amplitude*taper*sin(2*pi*u*cycles)

@lru_cache(32)
def motion(k,p,q,end):
    """Khay x kéo chân giá. Túi m chịu lực phục hồi và lực cản theo vận tốc tương đối."""
    dt=1/RATE
    result=[]
    m=velocity=previous=0.
    freq=4.7
    for j in range(ceil((end+1)*RATE)):
        t=j*dt
        zeta=.24
        if k==1:
            x=burst(t,p,1.6,86,2.6)
        elif k==2:
            x=burst(t,1.2,2.4,85,3.25)+burst(t,p,1.55,89,2.4)
        elif k==3:
            x=99*sm(t,p,p+.23)
            zeta=.07
        elif k==4:
            x=99*sm(t,p,p+.23)*(1-sm(t,p+.4,p+1.05))+burst(t,q,2.58,80,4.5)
            zeta=.12
        elif k==5:
            x=burst(t,0,1.74,70,2.6)+burst(t,p,5.7,68,7.4)
        elif k==6:
            x=burst(t,p,.99,85,2.5)+burst(t,q,.82,66,2)
        elif k==7:
            x=burst(t,.01,.92,81,1.25)+burst(t,8.2,1.35,53,2.55)+burst(t,12.4,2.2,59,3.8)
            zeta=.086+.52*sm(t,6.5,7.78)+2.1*sm(t,11.5,12.75)
        else:
            x=burst(t,p,.78,59,1.85)+burst(t,q,.57,55,1.2)+burst(t,12.7,2.64,53,4.45)
            zeta=.52
        if k<=2:
            m=x if k==1 or t<p else 0.
        else:
            acc=-freq*freq*(m-x)-2*freq*zeta*(velocity-(x-previous)/dt)
            velocity+=acc*dt
            m+=velocity*dt
        result.append((x,m,m-x))
        previous=x
    return result

def bolt(d,x,y,a=1):
    d.dot(x,y,12,'2F3B4A',a)
    d.ball(x,y,9,STEEL,a)
    d.l(x-4,y+4,x+4,y-4,PATINA,3,a)

def tray(d,x):
    d.glow(x,1412,473,62,'061321',.7)
    for s in (-1,1):
        d.box(x+s*247,1405,88,43,PATINA,1,10)
        d.l(x+s*247-25,1420,x+s*247+25,1420,STEEL,6)
    d.box(x,1140,641,532,DARKWOOD,1,29)
    d.box(x,1110,640,518,'C16945',1,29)
    d.box(x,1106,620,501,'F2AB6B',1,23)
    d.box(x,1106,577,446,WOOD,1,19)
    d.box(x,1118,566,419,'DE8B50',1,14)
    for s in (-1,1):
        for y in (879,1341):
            bolt(d,x+s*278,y)
        for i in range(4):
            g=x+s*(225+i*17)
            d.l(g,942+11*i,g,1258-21*i,'A2482E',4,.48)
            d.l(g+6,1058-13*i,g+6,1230-38*i,LIGHT,3,.4)
    d.l(x-296,1362,x+296,1362,LIGHT,6)
    d.l(x-157,1381,x+134,1381,'A45A38',5)

def rack(d,x,a,b):
    if a<=0:return
    for s in [-1,1]:
        r=x+s*248
        d.box(r,866,76,42,'341E22',a,10)
        d.box(r,858,68,34,STEEL,a,9)
        d.l(r,855,r,mix(853,579,a),PATINA,37,a)
        d.l(r-6,855,r-6,mix(853,579,a),STEEL,16,a)
        bolt(d,r,859,a)
    d.box(x,571,556,44,PATINA,b,9)
    d.l(x-264,556,x+264,556,STEEL,13,b)
    for s in (-1,1):
        bolt(d,x+248*s,571,b)
        d.l(x+64*s,587,x+64*s,603,STEEL,15,b)
        d.dot(x+64*s,607,10,A,b,5)

def bag(d,x,m,drop,alpha):
    # Dài hai dây như nhau. Hai điểm treo song song cho túi giữ thăng bằng.
    rise=202-sqrt(max(0,202**2-(m-x)**2))
    y=808-rise
    for s in (-1,1):
        px=x+s*64
        d.l(px,611,mix(px,m+64*s,drop),mix(611,y,drop),DARKWOOD,9,drop)
        d.l(px,611,mix(px,m+64*s,drop),mix(611,y,drop),A,5,drop)
    if alpha<=0:return
    d.box(m,y+16,184,120,'713136',alpha,37)
    d.box(m,y+7,181,115,'DD5E45',alpha,36)
    d.box(m,y-20,168,54,'FF8B55',alpha,20)
    d.l(m-71,y-41,m+69,y-41,'FFC489',7,alpha)
    for s in (-1,1):
        d.box(m+s*64,y+6,17,114,DARKWOOD,alpha,8)
        d.l(m+s*64,y-41,m+s*64,y+51,WOOD,10,alpha)
        bolt(d,m+64*s,y,alpha)
    d.l(m-45,y+45,m+44,y+45,DARKWOOD,4,alpha)
    return y

def pencil(d,m,y,a=1,seat=None):
    d.box(m,y-139,37,237,'8D3626',a,11)
    d.box(m,y-139,32,236,'FFAA32',a,10)
    d.l(m-9,y-240,m-9,y-33,'FFDD84',8,a)
    d.box(m,y-241,38,25,'DE6A59',a,7)
    d.rect(m,y-215,39,24,STEEL,a)
    for j in range(3):
        d.l(m-18,y-221+7*j,m+18,y-221+7*j,PATINA,3,a)
    d.poly([(m-18,y-26),(m+18,y-26),(m,y+1)],'D9A165',a)
    d.poly([(m-9,y-13),(m+9,y-13),(m,y+2)],INK_DARK,a)
    if seat is not None:
        d.box(m,seat,89,31,PATINA,a,10)
        d.l(m-39,seat-10,m+39,seat-10,STEEL,5,a)
        for s in (-1,1):bolt(d,m+32*s,seat,a)

def grip(d,m,a):
    if a<=0:return
    x=m+105-125*a
    d.box(x+127,800,144,97,'D58264',a,36)
    d.box(x+120,791,132,89,'F6B18A',a,34)
    d.box(x+224,799,100,143,'206F88',a,9)
    d.box(x+175,799,32,151,'4CABC4',a,8)
    for j in range(3):
        d.l(x+15,759+32*j,x+75+12*j,771+32*j,'B96043',36,a)
        d.l(x+17,756+32*j,x+73+12*j,767+32*j,'FFCA99',31,a)
    d.l(x+90,753,x+98,823,'D68A64',40,a)
    d.l(x+85,744,x+93,813,'FFB584',35,a)

def cylinder(d,x,y,a,turn,front):
    if a<=0:return
    d.l(x-236,y,x+236,y,'61717A',17,a)
    for s in [-1,1]:
        d.box(x+228*s,y,28,72,PATINA,a,11)
        bolt(d,x+228*s,y,a)
        d.box(x+205*s,y,20,68,'DBC085',a,8)
    d.box(x,y,392,63,'C69268',a,17)
    d.box(x,y-6,392,46,'FAD8A4',a,12)
    d.l(x-188,y-14,x+188,y-14,'FFF5D7',12,a)
    d.l(x-185,y+19,x+185,y+19,'C99772',4,a)
    d.dot(x+230,y,31,PATINA,a)
    d.dot(x+230,y,25,STEEL,a)
    d.dot(x+230+18*cos(turn),y+18*sin(turn),7,'CA5F36',a)
    if front:
        d.l(x+230,y,x+230+47*cos(turn),y+47*sin(turn),PATINA,11,a)
        d.ball(x+230+47*cos(turn),y+47*sin(turn),13,A,a)

def paper(d,x,offset,roll,a=1):
    # Trục giấy chạy dọc xuống, hướng khay lắc ngang.
    low,high=934,1306
    d.box(x+6,1126,381,378,'94452C',a,6)
    d.box(x,1120,380,372,PAPER,a,6)
    for r in range(-3,4):
        d.l(x+49*r,low,x+49*r,high,GRID,2 if r!=0 else 3,a*.55)
    for r in range(9):
        y=low+(offset%45)+45*r
        if y>high:break
        d.l(x-184,y,x+184,y,GRID,1.7,a*.7)
        for s in [-1,1]:d.dot(x+175*s,y,4,'C6A783',a)
    for s in (-1,1):
        for j in (-1,1):d.rect(x+s*179,1120+j*177,82,30,'FFE594',a*(1-roll)*.92,ang=-.63*j*s)

def damper(d,x,m,y,alpha,lower,size):
    if alpha<=.01:return
    # Cốc đi cùng khay. Cánh nhúng nối cứng với túi nặng.
    cx=x-169
    blade=m-169
    depth=876+71*lower
    d.box(cx,957,174,128,'16394A',alpha,14)
    d.box(cx,958,162,113,'206283',alpha,14)
    d.l(blade,depth-96,m-80,y,STEEL,13,alpha)
    d.l(blade,depth-96,blade,depth+20,STEEL,10,alpha)
    d.box(blade,depth+18,33+10*size,59,A,alpha,8)
    d.box(cx,969,163,89,'10B9DD',.49*alpha,13)
    d.l(cx-80,923,cx+80,923,'88F4F3',5,alpha)
    d.path([(cx-88,894),(cx-83,1014),(cx+83,1014),(cx+88,894)],STEEL,7,alpha)

def strip(d,motion,now,x,y,speed,width=7,start=0,span=283):
    begin=max(start,now-span/speed)
    z=1 if speed>=100 else 3
    j0=ceil(begin*RATE)
    j1=round(now*RATE)
    pts=[(x+motion[j][2],y+(now-j/RATE)*speed) for j in range(j0,j1,z)]
    pts.append((x+motion[j1][2],y))
    d.path(pts,INK_DARK,width)
    d.dot(*pts[-1],width*.64,INK_DARK)

def examination(d,samples,k,p,q,stop,t):
    if k==6:
        d.box(493,968,512,803,'BA8552')
        d.box(486,961,512,803,PAPER)
        for j in range(17):
            y=600+j*45
            d.l(238,y,729,y,GRID,3,.62)
            d.dot(250,y,5,'AE866D')
        for j in range(7):
            x=493+64*(j-3)
            d.l(x,594,x,1320,GRID,2,.46)
        rate=123
        strip(d,samples,stop,493,605,rate,9,span=708)
        ya=605+(stop-p-.99)*rate
        yb=605+(stop-q)*rate
        labels=sm(t,6.5,7.25)
        for u,s in [(ya+60,'1'),(yb-51,'2')]:
            d.dot(317,u,28,PATINA,labels)
            d.tag(s,317,u-1,39,W,labels)
        for z in (ya,yb):
            d.l(499,z,649,z,'146A89',4,sm(t,8.08,8.8))
        d.l(630,ya,630,yb,'146A89',7,sm(t,8.15,8.91))
        d.tag('Khoảng nghỉ',495,1454,43,C,sm(t,8.3,9.03))
        show=sm(t,10.9,12.16)
        d.box(782,955,88,759,'F1B158',show,8)
        for j in range(28):
            y=605+24.6*j
            d.l(741,y,785 if j%5==0 else 760,y,DARKWOOD,4,show)
        d.tag('1 s',866,663,41,A,show)
        d.l(814,605,814,728,DARKWOOD,5,show)
        for y in (605,728): d.l(805,y,822,y,DARKWOOD,5,show)
        h=sm(t,13.05,13.85)
        for y in (ya,yb):d.l(660,y,750,y,'DA532F',4,h)
        d.arrow(714,yb,714,ya,'DA532F',7,1,h)
        return
    # Đối chiếu hai lần thử trước khi đưa ảnh giấy ghi địa chấn thực.
    d.box(297,790,282,384,PAPER)
    d.box(710,790,282,384,PAPER)
    for x in (297,710):
        for j in range(9):
            y=624+42*j
            d.l(x-126,y,x+126,y,GRID,3,.62)
        d.l(x,621,x,970,GRID,3,.58)
    d.dot(297,789,9,INK_DARK)
    strip(d,samples,stop,710,621,103,7,span=343)
    d.tag('Bút kẹp chặt',297,550,35,W)
    d.tag('Bút treo',710,550,35,A)
    d.tag('Bản ghi địa chấn tại Kevo',510,1074,41,W,sm(t,4.24,4.94))
    d.photo('seismogram','USGS · Kevo',510,1240,815,224,sm(t,4.41,5.04),0)
    if t>7.25:
        for i,z in enumerate((p+.36,q+.26)):
            phase=sm(t,7.25+i*.63,8.01+i*.63)
            y=621+(stop-z)*103
            d.arrow(485,y,614,y,'E46342',9,1,phase)

def draw(d):
    t,k,u=d.t,d.k,d.u
    def at(s,f):
        start=d.when(s)
        return f if start is None else start
    def note(s,h=1):
        d.tag(s,510,1492,42,W,h,820,'1E485A')
    p=q=0.
    now=t
    if k==1:
        p=at('lắc khay',5)-.28
    if k==2:
        p=at('lắc lại',11)-.11
    if k==3:
        p=at('kéo khay',9.85)
        # Giữ khoảnh khắc xung ban đầu trong lúc chỉ vào túi.
        now=min(t,p+.221)
    if k==4:
        p=.5
        q=1.77
        now=min(.715,max(0,(t-3.32)*.33)) + max(0,t-10.15)
    if k==5:
        p=at('lắc khay',11.9)-.4
    if k==6:
        p=at('lắc một đợt',2.2)-.28
        q=at('lắc thêm',3.8)-.22
        stop=min(q+1.24,5.65)
        now=min(t,stop)
    if k==8:
        p=at('lắc theo',1.4)-.2
        q=at('bí mật',2.2)+.04
        stop=min(q+.99,3.3)
    samples=motion(k,p,q,d.end)
    x,m,delta=samples[round(now*RATE)]
    x+=X;m+=X
    if (k==6 and t>max(5.69,stop)) or (k==8 and 3.49<t<10.49):
        examination(d,samples,k,p,q,stop,t)
        return
    tray(d,x)
    if k>=3:
        rack(d,x,sm(t,.16,1.63) if k==3 else 1,sm(t,1.74,2.77) if k==3 else 1)
    roll=sm(t,3.28,5.17) if k==5 else int(k>5)
    front=sm(t,5.22,6.37) if k==5 else int(k>5)
    speed={5:55,6:54,7:49,8:74}.get(k,0)
    start=9.2 if k==5 else 0.
    offset=speed*max(0,now-start)
    paper(d,x,offset,roll,sm(t,.21,1.4) if k==1 else 1)
    if k>=5:
        cylinder(d,x,927,roll,offset/32,False)
        cylinder(d,x,1309,front,offset/32,True)
    if k==1:
        put=at('vừa chạm',3.1)
        down=sm(t,put-.61,put+.64)
        raise_pen=sm(t,at('bút lên',7.8)-.44,at('bút lên',7.8)+.4)
        if down>.99:d.dot(x,TIP,9,INK_DARK)
        clip=sm(t,1.64,2.33)
        y=TIP-114*(1-down)- 90*raise_pen
    if k==2:
        clip=1-sm(t,8.24,9.27)
        y=TIP
        if t<p:
            d.dot(x,TIP,9,INK_DARK)
        else:
            pts=[r[2] for r in samples[:round(now*RATE)+1]]
            d.l(x+min(pts),TIP,x+max(pts),TIP,INK_DARK,10)
    if k<=2:
        d.l(x-258,869,x-254,817,STEEL,24,clip)
        d.l(x-254,817,x,817,PATINA,32,clip)
        d.l(x-254,809,x,809,STEEL,9,clip)
        bolt(d,x-254,817,clip)
        pencil(d,m,y,sm(t,1.38,2.2) if k==1 else 1,817 if clip>.2 else None)
        if k==1:
            d.arrow(x-120,685,x+130,685,A,10,sm(t,p-.5,p)*(1-sm(t,p+1.65,p+2.2)))
            ring=sm(t,8.24,9.35)
            d.dot(x,TIP,43+8*sin(t*4),LEFT,ring,5)
            note('Một chấm mực',ring)
            guide=sm(t,13.8,15.42)
            d.tag('Cú rung đâu rồi?',X,594,52,A,guide)
        else:
            held=sm(t,8.68,9.55)
            grip(d,m,held)
            if held<.05:
                label='Bút và giấy đi cùng nhau'
                d.arrow(x-72,671,x+102,671,A,8,1,sm(t,.91,2.1))
                d.arrow(x-83,671,x-162,671,A,8,1,sm(t,1.56,2.62))
                d.dot(m,TIP,44,R,sm(t,4.2,5.55),6)
            else:
                label='Tay giữ bút, giấy trượt'
                d.arrow(m-99,1107,m+100,1107,WOOD,8,1,sm(t,p,p+.8))
            note(label)
        return
    if k==3:
        drop=sm(t,3.19,4.44)
        load=sm(t,4.37,5.33)
        pen=sm(t,5.49,6.35)
        settle=sm(t,6.47,8.13)
    else:
        drop=load=pen=settle=1
    if k<=4 or (k==5 and t<2.5):
        stop_idx=round(now*RATE)
        positions=[v[2] for v in samples[:stop_idx+1]]
        if k==5:
            positions.extend([-128,121])
        d.l(x+min(positions),TIP,x+max(positions),TIP,INK_DARK,10,settle*(1-sm(t,1.67,2.49)) if k==5 else settle)
        d.dot(m,TIP,6,INK_DARK,settle)
    elif now>=start:
        strip(d,samples,now,x,TIP,speed,start=start,span=265)
    y=bag(d,x,m,drop,load)
    pencil(d,m,TIP-111*(1-settle),pen,y)
    if k>=7:
        damper(d,x,m,y,sm(t,5.19,6.45) if k==7 else 1,sm(t,6.43,7.75) if k==7 else 1,sm(t,11.63,12.39) if k==7 else 0)
    if k==3:
        d.arrow(X,1180,x,1180,'146A89',8,sm(t,p,p+.42))
        d.dot(x,TIP,13,LEFT,sm(t,p,p+.37),5)
        indicate=sm(t,13.47,14.44)
        d.tag('Túi nặng',230,693,41,C,indicate,220,'1E485A')
        d.arrow(257,744,m-91,782,C,8,indicate)
        note('Khay đã sang phải',sm(t,p,p+.62))
    if k==4:
        offset=sm(t,4.6,5.65)*(1-sm(t,10.27,10.8))
        d.arrow(X-120,1193,X+121,1193,PATINA,9,1,offset)
        d.dot(x,TIP,12,LEFT,offset,5)
        d.arrow(x+47,1095,m-36,1095,'CA482B',9,1,sm(t,8.24,9.43)*(1-sm(t,10.27,10.8)))
        if t<10.86:note('Giấy sang phải' if t<8.7 else 'Nét mực sang trái',offset)
        else:note('Có mấy lần lắc?',sm(t,14.01,14.93))
    if k==5:
        d.arrow(x-235,1015,x-235,1221,C,10,1,sm(t,8.91,10.65))
        if t<9:
            note('Cuộn sau' if t<5.98 else 'Hai cuộn trên cùng khay',roll)
        else:note('Giấy trôi dọc, khay lắc ngang')
    if k==6:
        note('Đợt đầu' if t<p+1.1 else 'Nghỉ' if t<q else 'Đợt sau',sm(t,p-.41,p+.13))
    if k==7:
        note('Túi vẫn đu' if t<5.84 else 'Thêm lá cản' if t<11.55 else 'Cản mạnh, vệt hẹp')
    if k==8:
        hidden=sm(t,.2,.88)
        if t<3.5:
            d.box(X,991,857,939,'174758',hidden,56)
            d.box(X,994,824,902,'0D2532',hidden,45)
            d.dot(X,985,154,PATINA,hidden,7)
            d.tag('?',X,964,184,A,hidden)
            note('Nhịp bí mật',hidden)
        else:
            note('Túi chậm hơn khay một nhịp')
