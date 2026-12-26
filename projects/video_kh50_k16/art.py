"""Meniscus and cereal. Two complementary views of the same floating pair."""
from math import pi, cos,sin,exp
from core.minh_hoa import sm,mix,A,W,C
THEME=('FFBF79','142631')
ACCENTS={1:['một khe nước'],2:['phẳng lì'],3:['con dốc nhỏ'],4:['cân bằng'],5:['ngang'],6:['gặp nhau'],7:['thành cốc'],8:['đẩy nhau']}
SFX=[dict(khung=k,t=t,am='tick',muc=-31,ly_do=note) for k,t,note in [
(1,4.86,'Thìa gạt hai vòng ra'),(3,7.51,'Vạch bị cong ở mép'),(5,11.55,'Đổi chiều theo dốc nước'),(8,14.55,'Thìa vừa đến đón vòng')]]
MINT='83F1EB';OCEAN='1E5874';MILK='F5EFE0';RED='E97655';DARK='123347';T='FFD789'
def ellipse(d,x,y,w,h,c,a=1):
    d.poly([(x+w*cos(i*pi/20),y+h*sin(i*pi/20)) for i in range(40)],c,a)
def grain(d,x,y,r,g):
    d.dot(x+3,y+10,r+6,'988260',.32)
    d.dot(x,y,r+1,'8C522B')
    for i in range(15):
        a=i*pi*2/15+g
        d.dot(x+r*.76*cos(a),y+r*.76*sin(a),.26*r,'C37D38')
    d.dot(x,y-4,r*.96,'E39239')
    d.dot(x,y-7,r*.91,'F3BB57')
    d.dot(x,y-14,r*.63,'FCDC83')
    d.dot(x,y-5,r*.5,'B76C31')
    d.dot(x,y-2,r*.4,'975028')
    d.dot(x,y+3,r*.36,MILK)
    for i in range(26):
        a=i*2.399+g; z=r*(.59+.22*(i*.57%1))
        d.dot(x+z*cos(a),y-5+z*sin(a),r*(.02+(i%5)*.012),'B86627' if i%2 else 'FFF1AF',.8)
def spoon(d,x,y,a):
    d.l(x+72,y+68,x+284,y+278,'4C7379',48,a)
    d.l(x+74,y+65,x+280,y+268,'AFD0D1',36,a)
    d.l(x+74,y+59,x+282,y+262,'F4F9EC',9,a)
    for w,h,c in [(80,107,'698589'),(76,104,'DBE6DF'),(69,94,'8CA3A4'),(53,77,'A9C4C5')]:
        d.poly([(x+w*cos(i*pi/20)*.78-h*sin(i*pi/20)*.63,y+w*cos(i*pi/20)*.63+h*sin(i*pi/20)*.78) for i in range(40)],c,a)
    d.path([(x-50+30*(1-i/15)**2,y+20-i*5) for i in range(16)],'F3FFF4',9,a*.89)
def breakfast(d,final=False):
    t=d.t; x,y=536,987
    for r,c,dy in [(454,'061B24',25),(452,'E18D47',9),(449,'FBD8A7',0),(433,'59969E',0),(422,'C7E0DC',0),(392,'DEE1CE',3),(381,MILK,5)]:
        d.dot(x,y+dy,r,c)
    for j in range(45):
        angle=j*pi*2/45
        d.l(x+425*cos(angle),y+425*sin(angle),x+431*cos(angle),y+431*sin(angle),'286B76',5)
    for i in range(24):
        a=i*pi/12
        d.dot(x+(357-i%4*7)*cos(a),y+(357-i%4*7)*sin(a),2+i%4,'B7BCAB',.65,2)
    if final:
        g=sm(t,6.43,13.52)
        X=x+267*g;Y=960-86*g+sin(1.5*t)*7
        d.path([(x+245*cos(a*.013),y-245*sin(a*.013)) for a in range(10,43)],'D8D7C4',5,.69)
        a=sm(t,12.86,15.01)
        spoon(d,891-108*a,1160-282*a,a)
        grain(d,X,Y,73,g*1.96)
        return
    b=sm(t,3.89,5.29);m=sm(t,6.95,15.66)
    h=78+b*(137-126*m)
    for i in [-1,1]:
        X=x+i*h;Y=y+12*i*cos(t*1.2)
        d.dot(X,Y,75+30*(t*.67%1),'BCBDAB',.48*(1-t*.67%1),4)
        grain(d,X,Y,75,1.2*i*b-.84*i*m)
        d.arrow(x+i*234,776,x+i*65,776,'7C482E',8,sm(t,6.9,8.4),.86+.14*sin(t*3))
    a=sm(t,2.35,4.1)*(1-sm(t,5.55,6.28))
    spoon(d,x+189*(1-a),y+310*(1-a),a)
    d.arrow(543,1237,543,1077,'9B4722',8,sm(t,11.1,13.58))
    d.tag('Vẫn còn khe',543,1281,35,DARK,sm(t,13.24,14.86))
def topview(d):
    t=d.t;f=sm(t,13.08,15.86)
    x,y=540,980
    ry=332-266*f
    ellipse(d,x,y+154,439,ry,'184459')
    d.rect(x,y+77,871,154,'184459')
    ellipse(d,x,y,439,ry,'78CFD4')
    ellipse(d,x,y,427,ry*.97,'266A87')
    ellipse(d,x,y,402,ry*.915,'28617D')
    d.orbit(x,y,393,ry*.89,'77CACD',.5,5)
    for i in [-1,1]:
        X=x+i*(161-sm(t,9,16)*34)
        z=sm(t,4.87,6.7);Y=y+sin(t*2)*3-137*(1-z)
        ellipse(d,X,y+10,90,ry*.27,'122F46',.8)
        for j in [0,1,2]:
            g=(t-6.28-j*.49)/3.3
            if 0<g<1:d.orbit(X,y,(90+110*g),ry*(.27+.3*g),MINT,(1-g)*.83,4)
        for dy,c in [(5,'A35132'),(-5,'CC6937'),(-21,'FFC479'),(-25,'FCA362')]:
            ellipse(d,X,Y+dy,84,ry*.248,c)
        d.orbit(X,Y-25,69,ry*.207,'FFDF9C',.8,5)
    d.tag('Ngang mặt nước',540,1285,35,MINT,f)
def reflection(d):
    t=d.t
    x=729-68*sm(t,7.8,14.5)
    d.box(529,781,738,300,'EFE9D3',1,11)
    for j in range(6):
        d.l(169,660+44*j,890,660+44*j,'206079' if j!=2 else 'DA7838',12)
    d.box(532,1123,875,438,'174B67',1,28)
    d.l(104,908,961,908,'77CBCF',6)
    for j in range(6):
        X0=182;Y=981+j*53
        points=[(X0+i*9,Y-(54+5*j)*exp(-((X0+i*9-x)/144)**2)) for i in range(78)]
        d.path(points,'74CAD8' if j!=3 else 'FFC878',7,.4 if j!=3 else .93)
        if j==3:
            X=mix(204,x-121,sm(t,3.7,7.55))
            Y-=69*exp(-((X-x)/144)**2)
            d.dot(X,Y,12,T)
            d.dot(X,Y,42+4*sin(t*4),T,.87,4)
    ellipse(d,x,1101,100,64,'843F2A')
    ellipse(d,x,1084,100,64,'F69E53')
    ellipse(d,x,1075,93,58,'FFBE73')
    d.orbit(x,1072,76,45,'FFE1AA',.8,5)
    d.tag('Cong lên ở mép',536,1415,42,T,sm(t,7.1,8.41))
    d.arrow(411,1314,x-117,1180,T,7,sm(t,8.33,10.1))

def disk(d,x,y,c=RED,co='FFD190'):
    d.box(x,y+15,139,114,'823D30',1,20)
    d.box(x,y+7,140,110,c,1,17)
    d.box(x,y-40,135,32,co,1,15)
    d.l(x-50,y-44,x+50,y-44,'FFF0BC',6)
    d.l(x-50,y+38,x+50,y+38,'9B4730',7,.72)
def meniscus(d):
    k,t=d.k,d.t
    floor=1058; left=93;right=972
    wall=k==7
    if k==4:xs=[540]
    elif k==5:
        a=sm(t,0,3.1);b=sm(t,11.5,16.15)
        xs=[340+112*b,879-199*a-74*b]
    elif k==6:
        h=170+137*sm(t,3.5,6.57)-222*sm(t,8.5,15.96)
        xs=[540-h,540+h]
    elif wall:
        xs=[667+160*sm(t,1.65,6.44)+33*sm(t,8.64,14.76)]
        right=938
    else:
        h=113+178*sm(t,4.45,6.78)
        xs=[538-h,538+h]
    L=88; m=65
    def H(x):
        v=0
        for i,x0 in enumerate(xs):
            sign=-1 if k==8 and i==0 else 1
            v+=sign*m*exp(-max(0,abs(x-x0)-70)/L)
        if wall:v+=79*exp(-(right-x)/78)
        return floor-v
    # layer depth and free surface with visibly different slopes
    water=[(i,H(i)) for i in range(left,right+1,8)]
    water.append((right,H(right)))
    d.box((left+right)/2,1250,right-left,188,'18455F',1,30)
    for (x,y),(X,Y) in zip(water,water[1:]):
        d.poly([(x,y),(X,Y),(X,1225),(x,1225)],OCEAN)
        d.poly([(x,y),(X,Y),(X,Y+29),(x,y+29)],'2F87A4')
    d.path(water,MINT,7)
    for j in range(12):
        z=136+68*j
        d.l(z,floor,z+35,floor,'BAE8EE',3,.41)
    if wall:
        d.box(953,994,30,706,'C3F4FD',.83,12)
        d.l(946,657,946,1311,'FCFBF4',4)
        d.l(924,1335,775,1335,'BDFFF2',11)
        lift=sm(t,.35,2.3)
        if lift<1:
            X=354-425*lift;Y=993-308*lift
            d.l(X-290,Y-168,X-73,Y+26,'6D929B',40)
            d.l(X-290,Y-176,X-73,Y+17,'CFE6DB',26)
            ellipse(d,X,Y+32,108,48,'97B5B3')
            disk(d,X,Y)
        d.arrow(387,898,387,680,A,9,1-lift)
        d.dot(931,H(931),32+3*sin(t*4),T,sm(t,7,8.2),5)
        d.arrow(710,731,903,H(931)-55,T,8,sm(t,9.14,10.56))
        d.tag('Nước men lên kính',544,661,42,T,sm(t,9.14,10.56))
    for i,x in enumerate(xs):
        y=H(x)
        disk(d,x,y)
        d.box(x,y+45,140,48,OCEAN,.31,10)
        for j in (-1,1):
            Y=H(x+70*j)
            d.dot(x+70*j,Y,6,MINT)
    if k==4:
        # Tension pulls down along both facets. Buoyancy balances tension and weight.
        d.tag('Sức căng bề mặt',534,648,39,T,sm(t,5.86,7.34))
        y=H(540)
        for i in [-1,1]:
            d.arrow(540+70*i,y,540+190*i,y+86,T,8,sm(t,6,7.37))
            d.arrow(540+267*i,852,540+90*i,y-18,MINT,8,sm(t,2,4.1)*(1-sm(t,5.86,7)))
        d.arrow(540,y+27,540,y+157,'FF987B',9,sm(t,9.13,11.64))
        d.tag('Sức nặng',541,1203,37,'FFB696',sm(t,9.13,11.64))
        d.arrow(540,y-24,540,y-217,MINT,9,sm(t,11.4,12.81))
        d.tag('Lực đẩy',679,787,37,MINT,sm(t,11.4,12.81))
        d.tag('Cân bằng',529,1410,43,W,sm(t,13.1,15.52))
    elif k==5:
        a,b=xs; y=H(b)
        q=sm(t,3,5.05)*(1-sm(t,10,11.62))
        d.arrow(a+138,811,a+104,H(a+104)-14,MINT,8,q)
        d.arrow(888,858,905,1031,MINT,8,sm(t,5.5,7)*q)
        d.tag('Dốc',a+116,768,37,MINT,q)
        d.tag('Gần phẳng',840,810,37,MINT,sm(t,5.5,7)*q)
        for x,i in [(a,1),(b,-1)]:
            d.arrow(x-62*i,807,x+66*i,807,T,9,sm(t,10.4,11.7))
        d.tag('Hút nhau',537,666,46,T,sm(t,11.4,13.63))
    elif k==6:
        for i,x in enumerate(xs):
            d.dot(x,H(x)-17,123+5*sin(t*2),T,.6*(1-sm(t,6,9)),3)
        d.tag('Xa nhau',540,756,44,T,sm(t,3.04,4.4)*(1-sm(t,8.45,9.8)))
        d.tag('Hai vùng cong gặp nhau',540,711,42,MINT,sm(t,9.18,10.7))
        d.arrow(540,766,540,H(540)-25,MINT,8,sm(t,9.18,10.7))
        d.tag('Vẫn còn khe',540,1240,37,T,sm(t,12.8,15.6))
    elif k==8:
        for x,i,s in [(xs[0],-1,'Lõm xuống'),(xs[1],1,'Nhô lên')]:
            d.tag(s,x,720,37,T,sm(t,.34+(i+1)*.85,1.3+(i+1)*.85))
            d.arrow(x-60*i,813,x+85*i,813,T,8,sm(t,3.4,4.7))
def draw(d):
    if d.k==1:breakfast(d)
    elif d.k==2:topview(d)
    elif d.k==3:reflection(d)
    elif d.k==8 and d.t>6.49:breakfast(d,True)
    else:meniscus(d)
