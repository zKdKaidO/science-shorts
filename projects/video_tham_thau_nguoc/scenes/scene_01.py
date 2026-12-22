from core.khung_doc import *
B='85faff'
Y='ffd66f'
D='031a31'
S='5487fa'
metal='557681/f1f9ff/597483'
def shell(d):
    d.rect('a4e6ff/559bbd/113962',101,650,831,462,.16)
    d.rect(metal,94,642,14,479,k=1)
    d.rect(metal,928,642,14,479,k=1)
    d.rect('94c1d9/2d5168',94,1116,848,16)
    for x in (107,931):
        for j in range(18):
            d.rect('c4e9f3',x-(20 if x==931 else 0),682+j*24,20 if j%4==0 else 11,2,.7)
    for j in range(41):
        d.oval('35769a/e3ffff',517,646+j*11.54,11,5,.86)
def water(d,x,y,w,h,salt,t):
    c='2281ec/0b4292/0a234d' if salt else '58d1eb/167cad/084771'
    d.rect(c,x,y,w,h)
    d.rect('d6fcff/4bb7ec',x,y,w,11,.98)
    d.rect('defbff',x+16,y+4,13,h-6,.16)
    d.rect('defbff',x+w-28,y+4,5,h-9,.19)
    for j in range(18):
        u=x+32+((j*58.17+sin(t+j)*14)%(w-64))
        v=y+12+max(1,h-22)*((j*.38-t*.21)%1)
        d.oval('9fe6f4',u,v,3+j%4,2+j%5,.31)
def chamber(p):
    k,t,q=p.k,p.t,p.q
    fresh=k==3
    power=sm(t,8.45,12.67)
    dz={1:sm(t,2.34,5.4),2:0,3:0,4:sm(t,4.7,8)*.29,5:.23+.77*sm(t,1,5),6:1,7:1-1.75*power}[k]
    left=801+78*dz
    right=801-78*dz
    p.glow(533,1103,1110,352,'3398f1',.41)
    with vector_layer(p.img) as d:
        water(d,107,left,398,1116-left,False,t)
        water(d,529,right,399,1116-right,not fresh,t)
        stamp(d,shell,0,0)
        if k not in (3,5):
            for j in range(27):
                x=576+(j*67.97)%301+11*cos(j+t)
                y=right+26+((j*13.66)%1)*(1080-right)+7*sin(1.2*t+j)
                d.oval('fff9cb/f5ad45',x,y,9,9)
        if k in (1,5,6,2,7):
            for j in range(25):d.rect('fbf4cf',126+j*32,799,19,2,.6)
        if k==7:
            a=sm(t,3.94,5.91)
            y=right-260*(1-a)
            d.rect(metal,697,y-149,59,128,a,k=1)
            d.rect(metal,532,y-33,391,31,a)
    if k in (2,3,4,6,7):
        for j in (0,1):
            direction=1 if j==0 else -1
            v=.66 if k!=4 or j==0 else .33
            if k==7 and j==1:v+=.46*q
            if k==7 and j==0:v-=.24*q
            y=939+j*91
            p.l(318,y,717,y,'072944',12,.7)
            for h in range(3):
                f=(h/3+t*v)%1
                x=517+(f-.5)*386*direction
                p.ball(x,y,13,'c6ffff')
            arrow(p,517+float(direction)*113,y,517+float(direction)*189,y,W,w=6)
    if k in (3,4):
        for j,x in enumerate((309,723)):
            n=int(.5+t*(.99 if k==4 and j==1 else 1.98))
            p.tag(('→  ' if j==0 else '←  ')+str(n),x,709,57,W,1,281,D)
        if k==4:arrow(p,329,847,702,847,Y,q)
        model(p,'Đếm minh họa',216)
    elif k==7:
        arrow(p,593,602,593,right-43,Y,sm(t,5.45,7.21))
        arrow(p,850,602,850,right-43,Y,sm(t,5.45,7.21))
        arrow(p,730,1147,302,1147,B,q)
        p.tag('Ép bên mặn',308,708,39,Y,sm(t,4.4,5.97),322,D)
        model(p)
    else:
        if k in (1,5):
            arrow(p,170,737,170,898,Y,sm(t,2.2,4.29))
            arrow(p,864,819,864,682,Y,sm(t,3.29,5.13))
            arrow(p,318,990,713,990,W,sm(t,3.6,5.54))
        if k==2:
            p.tag('Nước',298,854,37,W,1,221,D)
            p.tag('Ion muối',751,854,37,Y,sm(t,4.11,4.9),243,D)
            p.tag('Màng',521,619,37,W,1,203,D)
        if k==6:
            arrow(p,854,765,854,1048,Y,sm(t,.23,3.33))
            p.tag('Dòng ròng = 0',350,729,43,B,q,406,D)
        if k in (1,5):p.tag('Ngọt',329,699,43,B);p.tag('Mặn',691,643,43,Y)
        if k==2:model(p,'Mô phỏng',169)
        else:model(p,'Mô hình · Muối loãng',249,584)
def pump(p):
    t,k=p.t,p.k
    lead=sm(t,3,4)
    with vector_layer(p.img) as d:
        d.rect(metal,-9,837,557,62)
        d.rect('244369/6199ad/18365c',160,768,156,246)
        d.oval(metal,238,871,118,118)
        d.oval('33608a/173053',238,871,98,98)
        for j in range(6):
            with d.group(238,871,r=j*pi/3+t*2):
                d.shape('86acc9/375e8b',(8,-8),(11,-27,41,-68,67,-43),(48,-38,36,0,8,8))
        d.oval(metal,238,871,21,21)
        d.rect('6198a9/b1e6ea/274e78',443,737,354,272)
        d.oval(metal,448,873,37,136)
        d.oval('a0c5cd/577685',784,873,49,136)
        for j in range(13):
            r=1-j/14
            d.oval('367497' if j%2 else 'e3f0de',784,873,43*r,126*r)
        d.rect(metal,765,846,296,49)
        d.rect(metal,561,1008,45,77,k=1)
        d.rect(metal,561,1066,490,39)
    p.flow([(319,868),(442,868)],Y,4,7,.43)
    p.flow([(778,870),(1011,870)],B,6,8,.41)
    p.flow([(582,1014),(582,1085),(1031,1085)],Y,8,7,.29)
    p.tag('Bơm',229,714,44,Y,lead,240,D)
    p.tag('Màng cuộn',644,683,41,W,1,355,D)
    p.tag('Ít muối',857,785,35,B,sm(t,6.02,7.08) if k==11 else 1,208,D)
    p.tag('Cô đặc',788,1025,35,Y,sm(t,9.01,9.85) if k==11 else 1,204,D)
    if k==11:
        for x,y,start in [(225,710,3.65),(859,784,6.39),(789,1026,9.32)]:p.dot(x,y,118,Y,sm(t,start,start+.48)*(1-sm(t,start+2,start+2.9)),4)
    if k==8:p.tag('Điện → Bơm',297,1113,45,Y,sm(t,10,11.4))
    model(p,'Sơ đồ',164)
def amounts(p):
    t,k=p.t,p.k
    a=sm(t,3.2,7.4) if k==9 else sm(t,.2,3.8)
    b=sm(t,8.72,12.8) if k==9 else a
    v=(1-.4*a-.6*b,.4*a,.6*b)
    for j,(x,h) in enumerate(zip((211,516,820),v)):
        with vector_layer(p.img) as d:
            d.rect('72abc8/0a416f',x-111,717,222,326,.36)
            if h>.02:water(d,x-109,1040-h*310,217,h*310,j!=1,t)
            d.line('a2d8ea',7,(x-113,707),(x-113,1042),(x+112,1042),(x+112,707))
            for n in range(10):
                y=1040-31*(n+1);d.line('defdff',3,(x-110,y),(x-89,y))
        p.tag(('Đầu vào','Ít muối','Cô đặc')[j],x,664,37,(W,B,Y)[j])
        on=(sm(t,2.49,3.58),sm(t,5.61,6.59),p.q)[j] if k==9 else (1 if j==0 else sm(t,3.55,3.98))
        p.tag(('100 L','40 L','≈ 60 L')[j],x,785,43,W,on,205,D)
    if k==9:
        for j,(x,s,c,at) in enumerate(zip((225,492,782),('100 L','− 40 L','≈ 60 L'),(W,B,Y),(10.1,11.07,12.77))):p.tag(s,x,1134,59,c,sm(t,at,at+.18))
        if 3.21<t<7.4:arrow(p,324,829,406,829,B)
        if 8.72<t<12.81:arrow(p,324,883,713,883,Y)
    else:
        f=sm(t,.2,3.8)
        for j in range(29):
            x=211-71+j%6*28
            y=1013-j//6*43
            X=516 if j==28 else 820-66+j%6*27
            V=1004 if j==28 else 1012-j//6*31
            p.ball(mix(x,X,f),mix(y,V,f)-39*sin(f*pi),10,Y)
        if f<1:p.tag('Muối',498,594,34,Y,1-f)
        p.tag('Gần hết muối → Thể tích nhỏ hơn',527,1132,40,Y,p.q)
    model(p,'Ví dụ',161,585)
