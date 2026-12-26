"""Drive with a single closed 94-link chain, fixed crank and rear axle.
Radii are nominal pitch circles, guides travel on a spring loaded slide.
"""
from core.minh_hoa import sm,mix,W,C,A
from core.visual import vector_layer
THEME=('FFA74F','0C1528')
INK='FFE090'
ACCENTS={1:['cờ vàng','cờ đỏ'],2:['hai mươi bước'],3:['Một, hai'],4:['sức cản'],5:['xa tâm trục'],6:['lò xo'],7:['thêm một vòng'],8:['đường bằng']}
GOLD='FFD12C'
RED='FF574D'
ICE='8FDEFF'
METAL='99B9C9'
DARK='0D2138'
from math import sin,cos,pi,tau,atan2,acos,hypot
from functools import lru_cache
A0=317
B0=785
Y=947
PITCH=18
LINKS=94
M=(A0+B0)/2
def radius(n):return n*PITCH/tau
def tangent(a,b):
    x,y,r=a
    xx,yy,s=b
    dx,dy=xx-x,yy-y
    h=atan2(dy,dx)-acos((r-s)/hypot(dx,dy))
    c,f=cos(h),sin(h)
    return x+r*c,y+r*f,xx+s*c,yy+s*f,h
def route(a,b,y):
    circles=((A0,Y,radius(a)),(B0,Y,radius(b)),(M,y,radius(10)))
    lines=[tangent(circles[i],circles[(i+1)%3]) for i in range(3)]
    path=[]
    total=0
    for i,(x1,y1,x2,y2,h) in enumerate(lines):
        length=hypot(x2-x1,y2-y1)
        path.append((total,length,x1,y1,(x2-x1)/length,(y2-y1)/length))
        total+=length
        x,y,r=circles[(i+1)%3]
        angle=(lines[(i+1)%3][-1]-h)%tau
        length=r*angle
        path.append((total,length,x,y,r,h,angle))
        total+=length
    return total,path
@lru_cache(400)
def transmission(a,b):
    lo,hi=Y+max(radius(a),radius(b)),Y+560
    for _ in range(21):
        m=.5*(lo+hi)
        total,path=route(a,b,m)
        if total<PITCH*LINKS:lo=m
        else:hi=m
    return m,total,path
def sample(path,t):
    for row in reversed(path):
        if t>=row[0]:
            d=t-row[0]
            _,_,x,y,w,h,*arc=row
            if arc:
                q=h+d/w
                return x+w*cos(q),y+w*sin(q)
            return x+d*w,y+d*h

def shop(d):
    with vector_layer(d.img) as v:
        v.rect('061629/193654/091B33',0,0,1080,1920)
        v.rect('314D61/091C32/030E1D',0,1434,1080,525)
        for j in range(7):
            v.line('83BCD6',3,(-110+206*j,1434),(-350+303*j,1905),a=.15)
    for j in range(7):
        for i in range(8):
            d.dot(43+143*i,626+124*j,2,METAL,.23)
    d.glow(676,810,546,536,ICE,.16)
def at(x,y,r,h):return x+r*cos(h),y+r*sin(h)
def wheel(d,turn):
    h=tau*turn
    x=A0
    for radius,width,c in [(254,10,'7196B4'),(249,35,'060D19'),(243,8,'363B4D'),(228,6,'A96D3D'),(220,15,'BAE4EA'),(216,9,'4F7D94')]:
        d.dot(x,Y,radius,c,1,width)
    for j in range(24):
        a=h+j*tau/24
        q=at(x,Y,208,a)
        d.l(*at(x,Y,42,a+(-1)**j*.68),*q,'A4CAD8',3,.66)
        d.dot(*q,4,W)
        d.l(*at(x,Y,249,a+.03),*at(x,Y,235,a),'515F72',5,.68)
    d.dot(x,Y,44,'87ABB9')
    d.dot(x,Y,39,'375268')
    d.dot(x,Y,26,'9BB8CA')
    d.dot(x,Y,17,DARK)
def frame(d):
    lines=[(A0,Y,641,649),(641,649,B0,Y),(A0,Y,B0,Y),(B0,Y,982,647),(641,649,971,649)]
    for x,y,b,c in lines:
        d.l(x,y,b,c,'0A1C34',34)
        d.l(x,y,b,c,'217E8D',24)
        d.l(x,y-8,b,c-8,'7BC8CA',4)
    d.l(641,649,608,582,'B7CBDC',21)
    d.l(542,579,707,579,'070F24',39)
    d.l(535,565,705,565,'9EBCCA',5)
    d.l(969,610,982,695,'A2BCCC',23)
def sprocket(d,x,n,angle,opacity=1,base='BEC9D0'):
    if opacity<=0:return
    r=radius(n)
    for j in range(n):
        theta=angle+(j+.5)*tau/n
        d.l(*at(x,Y,r-16,theta),*at(x,Y,r+5,theta),base,10,opacity)
    d.dot(x,Y,r-3,base,opacity)
    d.dot(x,Y,r-9,'385871',opacity)
    d.dot(x,Y,r-17,'14293F',opacity)
    for j in range(5):
        h=angle+j*tau/5
        d.l(x,Y,*at(x,Y,r-11,h),base,13 if n<30 else 24,opacity)
        d.dot(*at(x,Y,.67*r,h),5,DARK,opacity)
    d.dot(x,Y,22,'BDC9C8',opacity)
    d.dot(x,Y,16,DARK,opacity)
def flag(d,x,r,a,c,opacity):
    if not opacity:return
    xx,yy=at(x,Y,r,a)
    d.glow(xx,yy,75,71,c,.76*opacity)
    with vector_layer(d.img) as v:
        with v.group(xx,yy,a+pi/2):
            v.line('EBF2F3',7,(0,25),(0,-39),a=opacity)
            v.shape(c,(0,-40),(75,-25),(0,18),a=opacity)
            v.line('FFF4BE',3,(3,-38),(69,-26),a=opacity*.8)
            v.line('9E4137' if c==RED else 'D77B18',5,(0,16),(66,-22),a=opacity*.61)
def crank(d,q,opacity=1):
    h=tau*q-pi/2
    X,U=at(B0,Y,156,h)
    d.l(B0,Y,X,U,'0B1520',37)
    d.l(B0,Y,X,U,'7191A1',27)
    d.l(B0-5,Y-4,X-5,U-4,'CEE4E9',10)
    d.dot(B0,Y,21,'BDD3DC')
    d.dot(B0,Y,15,DARK)
    d.dot(B0,Y,7,W)
    d.box(X,U,98,38,'020B1B',r=9)
    d.box(X,U,88,29,'52758B',r=5)
    d.l(X-32,U,X+31,U,'F29A51',11)
    flag(d,B0,165,h,RED,opacity)
def idler(d,y,shift,opacity):
    if not opacity:return
    d.l(M,Y,M,994,'6A8B9A',24,opacity)
    d.l(M,994,M,y,'172B44',31,opacity)
    d.l(M,994,M,y,'6A8B9A',18,opacity)
    coil=[(M+(-1)**n*14,mix(1003,y-33,n/14)) for n in range(15)]
    d.path(coil,GOLD,6,opacity)
    d.dot(M,990,21,DARK,opacity)
    d.dot(M,990,15,ICE,opacity)
    d.dot(M,y,radius(10)-4,'CCE6E9',opacity)
    d.dot(M,y,19,'355774',opacity)
    d.l(*at(M,y,16,shift),*at(M,y,-16,shift),ICE,6,opacity)
    d.dot(M,y,7,W,opacity)
def chain(d,path,total,delta,progress=1):
    links=[sample(path,(delta+i*PITCH)%total) for i in range(LINKS)]
    for j,(start,end) in enumerate(zip(links,links[1:]+links[:1])):
        if j>=progress*LINKS:break
        d.l(*start,*end,'06101E',17)
        d.l(*start,*end,'BDA472' if j%2 else 'E7CC8A',11)
    for j,pt in enumerate(links):
        if j>=progress*LINKS:break
        d.dot(*pt,6,'433935')
        d.dot(*pt,3,'FFF4CF' if j else GOLD)
    if progress:d.dot(*links[0],9,GOLD)
def rig(d,a,b,q,front=1,rear=1,amount=1,guide=0,multi=0,fy=1,fr=1,offset=0):
    y,total,p=transmission(round(a,3),round(b,3))
    travel=(q*b+offset)*PITCH
    rear_angle=tau*q*b/a
    frame(d)
    wheel(d,rear_angle/tau)
    if amount:
        if guide<1:
            d.l(M,y,M+66,y+40,'607A8D',11,1-guide)
            d.dot(M+66,y+40,10,'B7C5CE',1-guide)
            d.dot(M,y,26,'64889C',1-guide)
            d.dot(M,y,14,DARK,1-guide)
        idler(d,y,travel/radius(10),guide)
    h=p[1][5]
    bright='FFE2A8' if a>32 else 'B8DBF1'
    back=h+rear_angle
    if multi:
        sprocket(d,A0,40,back,multi,'67778A')
    if a>20:sprocket(d,A0,40,back,(a-20)/20,'D3DEE8')
    sprocket(d,A0,20,back,rear*(1-.87*(a-20)/20),bright)
    if front:
        z=(b-20)/20
        for n,alp in [(20,1-z),(40,z)]:
            sprocket(d,B0,n,h+tau*q-p[0][1]/radius(n),front*alp,'E4EAF4')
    if amount:chain(d,p,total,travel,amount)
    flag(d,A0,231,rear_angle-pi/2,GOLD,fy)
    crank(d,q,fr)
    return p[0],y
def brake(d,amt,angle):
    if amt<=0:return
    x=A0
    y=Y+253+64+111*(1-amt)
    d.l(x,y,x,1421,'678AA0',41,amt)
    d.l(x-9,y,x-9,1421,ICE,8,amt)
    for radius,c in [(64,'3C5666'),(57,'071527'),(47,'D66243'),(23,'CBD5DD'),(12,DARK)]:
        d.dot(x,y,radius,c,amt)
    for j in range(9):
        theta=-angle*tau*253/64+j*tau/9
        d.l(*at(x,y,29,theta),*at(x,y,43,theta),W,4,amt)
    d.box(A0,1414,232,31,'5B778A',amt,11)
    d.l(A0-111,1399,A0+111,1399,'BDC9D1',5,amt)
    d.l(A0,1346,A0-130,1346,'E7E8E3',15,amt)
    d.l(A0-131,1315,A0-131,1377,'D85E3C',36,amt)
    d.glow(x,y-64,99,55,'FF7E3D',.6*amt)
def numbers(d,a,b,rq,fq,alpha=1):
    d.tag(str(int(a))+' răng',233,596,38,GOLD,alpha,bg=DARK)
    d.tag(str(int(b))+' răng',856,596,38,'FF9C8C',alpha,bg=DARK)
    if rq is not None:
        d.tag((str(int(rq+1e-5))+' vòng') if rq>=.999999 else 'Bánh sau',211,1269,43,GOLD,alpha,bg=DARK)
        d.tag((str(int(fq+1e-5))+' vòng') if fq>=.999999 else 'Tay đạp',831,1241,43,'FF9C8C',alpha,bg=DARK)
def measure(d,top,f):
    if not f:return
    _,_,x,y,dx,dy=top
    d.arrow(x+dx*6,y+dy*6,x+230*dx,y+230*dy,GOLD,12,f)
    d.l(A0,Y,x,y,ICE,8,f)
    for a,b in [(x,y),(A0,Y)]:
        d.dot(a,b,10,W,f)
def road(d,rise,progress):
    # Independent distance marker. It never moves the wheel relative to its stand.
    def pos(u):return 144+768*u,1414-163*rise*max(0,u-.36)
    d.path([pos(u) for u in (0,.36,1)],'638CA9',14)
    for j in range(12):
        d.l(*pos(j/12),*pos((j+.46)/12),W,5)
    d.dot(*pos(progress),19,GOLD)
    d.dot(*pos(progress),9,DARK)

def door(d,t):
    f=sm(t,8.05,8.79)*(1-sm(t,12.75,13.44))
    if not f:return
    y=1394
    x=188
    d.box(518,1361,868,256,'0A1B32',f,r=21)
    switch=sm(t,10.94,11.81)
    h=-.154*sm(t,8.8,10.38)*(1-switch)
    h-=.027*sm(t,11.86,12.42)
    with vector_layer(d.img) as v:
        with v.group(x,y,h):
            v.rect('CE8444/FFBF78/915443',0,-19,593,38,a=f)
            v.oval('E5EEF3/8AB1C4',516,-7,25,25,a=f)
            v.oval('3E3C55',516,-10,11,11,a=f)
    d.dot(x,y,25,METAL,f)
    d.dot(x,y,13,DARK,f)
    dx=mix(516,87,switch)
    X,U=at(x,y,dx,h)
    d.arrow(X,U+70,X,U-23,GOLD,11,f)
    d.tag('Bản lề',x+4,y-73,34,ICE,f)
    d.tag('Tay nắm',833,1304,33,W,f)
def beads(d,steps,alpha=1):
    x=527
    d.tag(str(int(steps+1e-5))+' bước xích',x,1440,39,W,alpha,bg=DARK)
def running(d,angle,rev):
    for x,r,h,c in [(A0,274,angle,GOLD),(B0,193,rev,RED)]:
        stop=h%1
        if 0<stop<1:
            pts=[at(x,Y,r,tau*stop*j/37-pi/2) for j in range(38)]
            d.path(pts,c,6,.73)
        d.dot(x,Y-r,9,c)
def draw(d):
    k,t=d.k,d.t
    shop(d)
    if k==1:
        # A free crank turns before the chain has been fitted.
        y=sm(t,.09,1.39)
        r=sm(t,1.87,3.32)
        q=sm(t,3.6,5.4)
        frame(d)
        wheel(d,0)
        flag(d,A0,231,-pi/2,GOLD,y)
        crank(d,q,r)
        d.tag('2 vòng?',230,590,46,GOLD,sm(t,5.17,6.8),bg=DARK)
        d.tag('1 vòng',848,590,46,'FF9A7A',sm(t,3.68,5.09),bg=DARK)
        if t>7.45:road(d,.55*sm(t,7.35,9.33),sm(t,7.4,11.46))
        if t>11.77:
            # A loose closed loop below both hubs.
            ff=sm(t,11.8,12.56)
            r=43
            w=(LINKS*PITCH-tau*r)/2
            def loose(j):
                s=(j*PITCH)%(LINKS*PITCH)
                sign=1 if s<LINKS*PITCH/2 else -1
                s%=LINKS*PITCH/2
                if s<w:return 534+sign*(s-w/2),1281-sign*r
                return at(534+sign*w/2,1281,r,(s-w)/r-sign*pi/2)
            for i in range(LINKS):
                d.l(*loose(i),*loose(i+1),'D6B681',10,ff)
                d.dot(*loose(i),5,'FFF3C6',ff)
    elif k==2:
        a=sm(t,5.68,7.02)
        b=sm(t,2.61,4.94)
        f=sm(t,7.16,8.66)
        q=sm(t,8.94,14.98)
        rig(d,20,20,q,b,a,f)
        if q:running(d,q,q)
        if a>.99:
            numbers(d,20,20,q,q)
        else:
            d.tag('20 răng',856,596,38,'FF9C8C',b,bg=DARK)
            d.tag('20 răng',233,596,38,GOLD,a,bg=DARK)
        beads(d,20*q,sm(t,9.64,10.23))
    elif k==3:
        change=sm(t,1.72,4.42)
        q=.5*sm(t,5.23,9.51)+.5*sm(t,10.22,12.62)
        # Second turn of the crank is a replay for the spoken count.
        if t>=13.49:q=.5*sm(t,13.56,14.80)+.5*sm(t,14.91,15.5)
        top,y=rig(d,20,20+20*change,q)
        running(d,2*q,q)
        numbers(d,20,20 if change<.5 else 40,2*q,q)
        beads(d,40*q,sm(t,5.14,5.83))
        if 3.5<t<5.3:d.arrow(M+88,y+69,M+88,y-40,GOLD,8)
        if 13.56<t<16.34:d.tag('Đếm lại',537,725,36,W,bg=DARK)
    elif k==4:
        q=.78*sm(t,0,3.8)+.47*sm(t,3.81,9.62)
        top,y=rig(d,20,40,q)
        brake(d,sm(t,.1,2.17),q*2)
        d.arrow(943,739,943,899,RED,11,sm(t,6.74,9.5)*(1-sm(t,11.11,12.53)))
        d.tag('Tăng sức cản',782,1342,41,'FF9775',sm(t,1.36,2.62),bg=DARK)
        measure(d,top,sm(t,11.71,13.62))
    elif k==5:
        f=sm(t,4.24,6.47)
        q=sm(t,2.38,4.12) if t<4.12 else sm(t,13.68,16.07)
        top,y=rig(d,20+20*f,40,q,multi=sm(t,.32,2.13),offset=40 if t>=4.12 else 0)
        d.tag('Líp 20 răng' if f<.5 else 'Líp 40 răng',226,586,38,GOLD,bg=DARK)
        measure(d,top,sm(t,3.89,4.63))
        d.dot(A0,Y,radius(20),ICE,sm(t,5.18,6.54),4)
        door(d,t)
    elif k==6:
        f=1-sm(t,.4,1.8)+sm(t,2.11,4.27)-sm(t,9.37,11.3)+sm(t,12.19,13.98)
        q=sm(t,14.33,17.02)
        top,y=rig(d,20+20*f,40,q,guide=sm(t,4.78,6.76),multi=1)
        d.tag('Líp nhỏ' if f<.5 else 'Líp lớn',232,590,42,GOLD,bg=DARK)
        alpha=sm(t,5.36,5.97)*(1-sm(t,8.89,9.41))
        if alpha:
            d.box(810,1003,382,428,DARK,.97*alpha)
            d.photo('derailleur','Yoleus · Wikimedia Commons',810,1001,361,393,alpha,0)
            d.arrow(675,1112,M+46,y,GOLD,9,alpha)
        if 8.91<t<14.33:
            d.arrow(652,1124 if t<11.72 else 1253,652,1253 if t<11.72 else 1124,GOLD,10)
            d.tag('Thu xích' if t<11.72 else 'Nhả xích',551,1397,42,GOLD,bg=DARK)
        measure(d,top,sm(t,14.1,15.3))
    elif k==7:
        q=sm(t,3.45,6.18)+sm(t,11.73,13.89)
        rig(d,40,40,q,guide=1,multi=1)
        running(d,q,q)
        numbers(d,40,40,q,q)
        road(d,1,q/2)
    else:
        f=sm(t,3.72,4.94)
        q=sm(t,.6,3.43)
        if t>=3.72:q=sm(t,4.97,7.22)
        if t>=9.91:q=sm(t,10.44,16.81)
        a=20+20*f
        top,y=rig(d,a,40,q,guide=1,multi=1)
        numbers(d,20 if f<.5 else 40,40,q*40/a,q)
        running(d,q*40/a,q)
        if t<9.91:road(d,f,q)
        else:
            beads(d,40*q,sm(t,10.05,10.68))
            measure(d,top,sm(t,14.22,15.11))
