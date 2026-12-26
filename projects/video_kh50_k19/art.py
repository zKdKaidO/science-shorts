"""Toy impact demo, marked woodpecker, paired predictions and pressure comparison."""
from math import sin,cos,pi,exp
from core.minh_hoa import sm,mix,along,A,C,W,R
THEME=('79CEAB','102721')
ACCENTS={1:['đầu cứng'],2:['xẹp xuống'],3:['biến dạng'],4:['chấm phía sau'],5:['cùng khựng lại'],6:['giảm chấn'],7:['áp suất'],8:['hai chấm màu']}
SFX=[dict(khung=k,t=t,am='tick',muc=-25,ly_do=s) for k,t,s in [
(1,15.41,'Mỏ gặp vỏ cây'),(3,4.93,'Hai búa chạm chốt'),(4,11.06,'Chấm mỏ dừng'),(6,4.25,'Mỏ gõ'),(8,12.92,'Hai mốc dừng')]]
D='10202C'; RED='F24B48';IV='F7EDCC'; GOLD='FFD477';TEAL='70F4DD';WOOD='AB7047'
def oval(d,x,y,w,h,c,a=1):
    d.poly([(x+w*cos(i*pi/18),y+h*sin(i*pi/18)) for i in range(36)],c,a)
def wood(d):
    d.box(898,1004,178,856,'704130',1,32)
    d.box(899,996,161,838,WOOD,1,37)
    for i in range(7):
        p=[(828+23*i+7*sin(j*.73+2*i),623+j*27) for j in range(29)]
        d.path(p,'754031' if i%2 else 'CD8852',5+i%4,.74)
    for i in range(7):
        x=865+i*13%85;y=646+112*i
        oval(d,x,y,21,30,'D89461')
        oval(d,x,y-3,17,24,'724531')
        oval(d,x,y-4,13,19,'3E2A20')
    d.l(819,628,819,1387,'D59565',6)
def chick(d,tip=813,y=874,m1=0,m2=0,brain=0,marks=True):
    # Beak and rear mark retain the same rigid separation during the strike.
    wood(d)
    x=tip-278
    b=400+(x-451)*.38
    d.poly([(b-93,y+177),(b+32,y+280),(b-136,y+519),(b-228,y+536)],D)
    d.l(b-192,y+524,b-38,y+343,'516076',9)
    oval(d,b+23,y+264,179,231,'111C24')
    oval(d,b+85,y+279,122,174,IV)
    d.poly([(b+16,y+424),(b+123,y+435),(b+195,y+285)],IV)
    oval(d,b-26,y+253,136,201,'263440')
    for i in range(5):
        p=[(b-136+j*21+i*2,y+235+i*45-37*sin(j*pi/9)-7*j) for j in range(9-i)]
        d.path(p,'47576B',16)
        d.path(p[2:4],IV,15)
        if i%2:d.l(*p[0],*p[1],IV,11)
    d.path([(b+148,y+381),(b+257,y+333),(796,y+362)],'916F4B',22)
    d.path([(775,y+363),(809,y+332),(826,y+354)],'E6B776',10)
    d.path([(775,y+363),(809,y+382),(825,y+370)],'E6B776',10)
    # scapular mantle and the white neck stripe
    d.l(x-40,y+38,b+17,y+184,'131F27',208)
    d.l(x+62,y+66,b+113,y+155,IV,59)
    d.poly([(x+86,y-41),(tip,y),(x+102,y+44)],'EEE1C9')
    d.poly([(x+102,y+1),(tip,y),(x+126,y+50)],'A88D71')
    d.l(x+120,y+1,tip-8,y,'644B45',5)
    oval(d,x,y,157,137,D)
    oval(d,x+25,y-3,133,104,'182933')
    d.poly([(x-166,y-88),(x-94,y-154),(x+67,y-107),(x+125,y-68),(x-19,y-84)],RED)
    d.poly([(x-95,y-146),(x-176,y-191),(x+92,y-95)],'D43538')
    d.poly([(x-110,y-137),(x-194,y-158),(x-116,y-104)],'FF6558')
    d.path([(x-109,y+48),(x-60,y+5),(x+14,y-29),(x+131,y-34)],IV,29)
    d.l(x-91,y+44,x-32,y+124,IV,23)
    d.l(x+26,y+49,x+125,y+28,RED,25)
    d.dot(x+43,y-13,28,'DEBA78')
    d.dot(x+43,y-13,18,'101825')
    d.dot(x+38,y-19,6,W)
    d.l(x+114,y-13,x+139,y-4,'755948',6)
    if brain>.001:
        oval(d,x-44,y-46,76,58,'F9B9A5',brain)
        for j in range(4):
            oval(d,x-85+27*j,y-58,27,39,'F49B97',brain)
            d.path([(x-95+27*j+11*sin(i*pi/6),y-80+i*7) for i in range(9)],'BB6A68',5,brain)
    if marks:
        for X,Y,c,a in [(x+198,y-2,TEAL,m1),(x-83,y-16,GOLD,m2)]:
            d.dot(X,Y,24,D,a)
            d.dot(X,Y,17,c,a)
            d.dot(X,Y,36+3*sin(d.t*4),c,.76*a,4)
    return x+198,x-83
def hammer(d,x,y,foam=0,add=1,small=1):
    s=small
    # y is the striking face, so both heads start from equal working height.
    v=y-s*(56+foam)
    d.l(x-240*s,v,x+39*s,v,'7D482A',48*s)
    d.l(x-232*s,v-5*s,x+42*s,v-5*s,'DC904C',37*s)
    d.l(x-221*s,v-14*s,x+28*s,v-14*s,'FFC97D',6*s)
    for j in range(5):d.l(x-(230-19*j)*s,v-21*s,x-(227-19*j)*s,v+16*s,'9A5433',6*s)
    d.box(x,v,123*s,114*s,'32394C',1,14*s)
    d.box(x,v-6*s,108*s,110*s,'8796A6',1,12*s)
    d.box(x,v-18*s,77*s,63*s,'526076',1,7*s)
    d.l(x-38*s,v-43*s,x+35*s,v-43*s,'D8E8F2',7*s)
    d.box(x,v+33*s,135*s,32*s,'CBD5D0',1,8*s)
    if foam>1:
        h=s*foam
        d.box(x,y-h/2,133*s,h,'CE7541',add,10*s)
        d.box(x,y-h*.58,130*s,h*.83,'F8B94F',add,9*s)
        for i in range(7):
            d.dot(x+((-49+i*37%96)*s),y-h*(.3+.42*(i*.51%1)),min(5*s,h*.1),'AA5A31',.59*add)
def pins(d,trial=False):
    t=d.t
    for i,x in enumerate((350,796)):
        f=sm(t,4.91,5.44) if trial else 0
        h=(42 if i else 112)*f
        y=1049+h
        d.box(x,1283,347,214,'603E38',1,52)
        d.box(x,1272,340,205,'B66852',1,52)
        d.l(x-107,1191,x+109,1191,'DF8E64',13)
        d.l(x,y,x,1272,'5B3831',58)
        d.l(x,y,x,1264,'DEA163',44)
        d.l(x-10,y+8,x-10,1251,'FFE09D',5)
        d.box(x,y,104,32,IV,1,8)
        z=sm(t,1.89,4.98)**2 if trial else 0
        pad=64*(1-.72*f) if trial else sm(t,4.57,6.65)*64
        v=788+244*z+h
        hammer(d,x,v,pad if i else 0)
        d.tag('Có mút' if i else 'Đầu cứng',x,588,40,GOLD if i else TEAL,1 if trial else sm(t,2+i*2,3.6+i*2))
        if trial and t>6:
            d.arrow(x+118,1042,x+118,y,GOLD if i else TEAL,8,sm(t,6,7.24))
        if not trial and i==0:d.dot(x,754,104,TEAL,sm(t,6.8,8.5),5)
    if trial:
        for i in range(9):d.l(235+73*i,1049,261+73*i,1049,IV,3,sm(t,6,7.6)*.7)

def cushion(d):
    t=d.t
    if t<7.86:
        q=sm(t,.61,2.68); g=sm(t,3.26,6.33)
        x=558+164*q
        d.box(856,984,113,513,WOOD,1,25)
        for i in [805,833,873]:d.l(i,779,i+11,1186,'683F2D',9)
        d.poly([(x-94,883),(x+78,987),(x-94,1056)],IV)
        m=188-132*g
        d.box(x-96-m*.5,968,m,169,'FFB549',1,16)
        for j in range(6):
            d.l(x-106-j*m*.153,899,x-110-j*m*.153,1032,'C96E3A',7)
        d.box(x-199-m,967,210,219,'B7C3C6',1,51)
        d.tag('Nếu có đệm',527,673,46,GOLD)
        d.arrow(x-280-m,1152,x-135-m,1152,TEAL,9,1-g)
        d.tag('Đệm xẹp',525,1290,39,GOLD,sm(t,3.77,5.84))
    else:
        z=sm(t,7.86,9.65); h=sm(t,9.65,12.01)
        x=180+369*z+158*h
        d.ball(x,968,104,'EF9261')
        d.dot(x,968,101,'F3C97F',1,7)
        d.orbit(x,968,55,98,'6B3931',.71,6)
        d.l(x-96,968,x+96,968,'6B3931',6)
        for j in [-1,1]:
            q=548+158*h
            d.path([(971,963+j*199),(q+102,963+j*118),(q+29,963+j*125)],'E1AC85',63)
            d.l(q+20,963+j*124,q-44,963+j*118,'FFD6AB',39)
            d.l(q+100,963+j*119,q+86,963+j*72,'FFD6AB',38)
        d.arrow(508,1250,731,1250,TEAL,9,z,h)
        d.tag('Lùi theo bóng',554,1344,39,TEAL,h)
def predictions(d):
    t=d.t
    for i in [0,1]:
        y=834+i*405; f=sm(t,0 if not i else 5,3.95 if not i else 10.12)
        d.tag('Dự đoán khi có đệm' if i==0 else 'Dự đoán khi đầu cứng',560,y-203,40,W,1 if i==0 else sm(t,5,6.06))
        d.l(167,y-146,167,y+104,'859F95',4)
        d.l(167,y+104,907,y+104,'859F95',4)
        for j in range(7):d.l(501,y-123+33*j,501,y-111+33*j,'81AC9E',4)
        for part,c in [(1,GOLD),(0,TEAL)]:
            def v(x):
                a=.183 if part and not i else .037
                return 1-sm(x,.45 if part else .44,.45+2*a)
            pts=[(177+715*j/68,y+76-169*v(j/68)) for j in range(69)]
            g=f if i or not part else sm(t,2.8,5.11)
            n=int(68*g)
            if n>0:d.path(pts[:n+1],c,16 if part else 7)
            d.dot(*along(pts,g),13 if part else 9,c,sm(g,0,.12))
    d.tag('Mỏ',230,1420,37,TEAL)
    d.tag('Hộp sọ',509,1420,37,GOLD)
    d.tag('Tốc độ',169,616,30,'BFDFD4')
    d.tag('Thời gian',835,1375,29,'BFDFD4')
def pressure(d):
    t=d.t
    for i in [0,1]:
        a=sm(t,6.7,8.61) if i else 1
        y=786+393*i
        n=6 if i else 12
        x=743+132*sm(t,.23,3.73)
        d.box(x-28*n,y,56*n+46,148,'95D4D3',a,28)
        d.box(x-28*n,y,56*n+26,122,'205976',a,20)
        h=sm(t,3.25,6.41)
        for j in range(n):
            q=h*(j+1)/12
            X=x-56*n+28+56*j
            d.ball(X,y,25,'65DBDA',a)
            d.dot(X,y,24,'F77541',a*q)
        d.box(907,y,26,212,'9DAEAF',a,10)
        d.arrow(418,y-129,808,y-129,GOLD,9,(1-sm(t,3.04,4.34))*a)
        d.tag('Khoang ngắn' if i else 'Khoang dài',500,y+128,39,W,a*h)
        d.arrow(899,y-102,899-27*n,y-102,R,8,h*a*sm(t,7.88,9.05))
    d.tag('Cùng mức giảm tốc',535,593,42,TEAL,sm(t,6.25,8.53))
    d.tag('Chênh áp lớn hơn ở khoang dài',533,1420,37,GOLD,sm(t,10.16,12.63))
def draw(d):
    t=d.t;k=d.k
    if k==1:
        if t<9.65:pins(d)
        elif t<13.76:d.photo("pileated","Grayson Smith / USFWS",x=540,y=1001,w=950,h=904,zoom=.048)
        else:
            q=sm(t,13.75,15.44)
            chick(d,668+144*q)
    elif k==2:cushion(d)
    elif k==3:pins(d,True)
    elif k==4:
        q=sm(t,8.12,11.07)
        a,b=sm(t,3.36,4.16),sm(t,4.75,6.54)
        u,v=chick(d,694+118*q,874,a,b)
        d.tag('Mỏ',u+18,631,38,TEAL,a)
        d.tag('Hộp sọ',v-1,587,40,GOLD,b)
        d.l(u+18,671,u,821,TEAL,4,a)
        d.l(v,629,v,807,GOLD,4,b)
    elif k==5:predictions(d)
    elif k==6:
        q=sm(t,.08,4.26)-sm(t,6.04,7.37)+sm(t,7.42,8.99)
        u,v=chick(d,658+154*q,874,1,1)
        d.l(v,631,u,631,IV,5)
        for x,c in [(v,GOLD),(u,TEAL)]:
            d.dot(x,631,11,c)
            for j in range(5):d.l(x,667+33*j,x,678+33*j,c,4,.82)
        d.tag('Cùng khựng lại',569,1402,39,IV,sm(t,4.26,6.64),bg='133330')
    elif k==7:pressure(d)
    elif k==8:
        h=sm(t,8.78,10.88)
        q=sm(t,11.26,12.97)
        chick(d,677+136*q,874,h,h,1-h)
        if t<8.78:
            d.tag('Tính toán về não',436,583,43,IV)
            d.arrow(419,638,355,746,IV,8)
        else:
            d.tag('Theo dõi hai điểm',436,583,41,IV,1-sm(t,13.42,14.27))
        if t>=14.4:
            d.box(518,1339,625,188,'0A211F',.97,35)
            hammer(d,430,1386,0,1,.73)
            hammer(d,739,1386,49,1,.73)
            d.dot(430,1345,73,TEAL,sm(t,15.02,16.34),5)
