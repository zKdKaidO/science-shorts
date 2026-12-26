"""Watching a timer through a rotating analyzer. Rotation expressed in screen space."""
from math import pi,cos,sin,exp
from core.minh_hoa import sm,mix,W,R,A,C
THEME=('B393FA','16182C')
ACCENTS={1:['biến mất'],2:['nửa màn hình'],3:['đi ngang'],4:['điện trường'],5:['phần ngang'],6:['song song'],7:['vuông góc'],8:['góc xoay']}
SFX=[dict(khung=i,t=t,am='tick',muc=-31,ly_do=s) for i,t,s in [
(1,2.52,'Đếm tới số tám'),(1,7.97,'Số ba sáng lại'),(3,9.58,'Đổi hướng lắc dây'),(6,5.86,'Xuất hiện trục cố định'),(7,13.89,'Hai vạch song song trở lại'),(8,14.55,'Trục bắt chéo')]]
MINT='80FFF0';GOLD='FFE165';BLACK='040A16';MOSS='50EBC9';WHITE='F6EEE1';STEEL='B5B8C8'
# Thicknesses are pixel dimensions in a 1080-wide frame.
def digit(d,x,y,n,s=1):
    for j,(i,k,I,K) in enumerate([(-1,-2,1,-2),(1,-2,1,0),(1,0,1,2),(-1,2,1,2),(-1,0,-1,2),(-1,-2,-1,0),(-1,0,1,0)]):
        q=47*s;gap=8*s
        a=str(j) in ['012345','12','01643','01623','5612','05623','056234','012','0123456','056123'][int(n)%10]
        u=(I-i)*gap/2;v=(K-k)*gap/2
        d.l(x+i*q+u,y+k*q+v,x+I*q-u,y+K*q-v,BLACK if a else '388E82',12*s,1 if a else .26)
def display(d,x,y,n,scale=1,wide=False):
    s=scale
    width=(635 if wide else 464)*s
    for w,h,c in [(width+15,379,'61657D'),(width,371,'C4C6D1'),(width-11,360,'171D32'),(width-52,308,'26374B'),(width-64,294,MOSS)]:
        d.box(x,y,w,h*s,c,1,34*s)
    for i in [-1,1]:
        d.dot(x+i*(width/2-20*s),y,5*s,STEEL)
    if wide:
        for i in [-1,1]:digit(d,x+i*124*s,y,n,s*1.1)
    else:
        digit(d,x-80*s,y,n//10,s)
        digit(d,x+80*s,y,n,s)
def sheet(d,x,y,s=1):
    w=374*s;h=437*s
    d.box(x-8,y+16,w,h,'575A76',1,7)
    d.box(x,y,w,h,WHITE,1,7)
    for j in range(7):
        d.l(x-.39*w,y+(-.35+j*.12)*h,x+(.19 if j in (0,6) else .37)*w,y+(-.35+j*.12)*h,'7D8A95',6*s,.43)
    d.l(x-.2*w,y+.28*h,x+.34*w,y+.28*h,'EF946C',11*s)
def window(d,x,y,r,theta,alpha,mark=0,trim='EBA35F',handle=True):
    def xy(a,b):
        return (x+r*(a*cos(theta)-b*sin(theta)),y+r*(a*sin(theta)+b*cos(theta)))
    d.dot(x,y,r,BLACK,alpha)
    if handle:
        # Pivot, brow and curved bridge. One round eye is seen in close-up.
        pts=[xy( .855+.509*i/22,-.417-.126*sin(i*pi/22)) for i in range(23)]
        d.path(pts,'181632',26)
        d.path(pts,trim,11)
        d.path([xy(1.779-.53*cos(i*.069),-.025-.53*sin(i*.069)) for i in range(-9,12)],trim,11)
        d.l(*xy(-.89,-.41),*xy(-1.11,-.46),'192033',33)
        d.l(*xy(-.89,-.41),*xy(-1.11,-.46),trim,20)
        d.dot(*xy(-1.06,-.45),6,W)
    for rr,c,w in [(1.03,'111221',18),(1,trim,14),(.964,'573D44',7)]:
        d.dot(x,y,r*rr,c,1,w)
    d.path([xy(.907*cos(a*.02),.907*sin(a*.02)) for a in range(171,211)],W,6,.25)
    d.path([xy(.85*cos(a*.02),.85*sin(a*.02)) for a in range(173,194)],W,4,.15)
    for j in [-1,1]:
        d.l(*xy(0,.54*j),*xy(0,.98*j),GOLD,14,mark)
        d.dot(*xy(0,.99*j),12,GOLD,mark)
def example(d,theta,remaining,marker=0,gold=0,ordinary=False):
    x,y=538,1000
    display(d,x,y,remaining)
    for i in [-1,1]:
        d.l(513,y+173*i,513,y+337*i,MINT,12,marker)
        d.dot(513,y+337*i,10,MINT,marker)
    window(d,x,y,278,theta,.48 if ordinary else 1.0-.69*cos(theta)**2,gold,'969EC4' if ordinary else 'EAA969')
def compare(d):
    t=d.t
    slide=sm(t,5.14,7.21)
    display(d,541-251*slide,992,8,.95-.37*slide,True)
    sheet(d,1282-511*slide,991,.94)
    angle=pi*.5*sm(t,2.25,4.48)+2*pi*sm(t,7.85,12.17)
    x=806-44*slide
    alpha=1-.66*cos(angle)**2*(1-slide)-.57*slide
    window(d,x,992,263-40*slide,angle,alpha,handle=False)
    d.tag('Màn hình',293,1347,38,MINT,slide)
    d.tag('Giấy trắng',774,1347,38,WHITE,slide)
def arrow_line(d,x,y,a,r,c,w=8,k=1):
    for j in [-1,1]:
        X=x+r*j*sin(a);Y=y-r*j*cos(a)
        d.arrow(x,y,X,Y,c,w,k)
def wire(d):
    t=d.t;shift=.5*pi*sm(t,9.16,10.67)
    # oblique view along the cord and an end-on view below it
    def point(f):
        z=46*sin(5.32*t-11*f)*sm(t-1.4*f,1.74,3.22)
        return 130+760*f+z*sin(shift),942-255*f+z*cos(shift)
    d.l(130,942,890,687,'ACB3D3',3,.59)
    pts=[point(i/96) for i in range(97)]
    d.path(pts,'766480',25)
    d.path(pts,'FADEB7',15)
    for i in range(0,97,8):
        d.dot(*pts[i],14 if i==48 else 10,'FD7C64' if i==48 else 'AC6B48')
    d.dot(*pts[48],28,R,1,4)
    d.arrow(213,802,721,633,MINT,8,sm(t,3,4.44),.9+.09*sin(t*2))
    d.tag('Hướng truyền',409,652,36,MINT,sm(t,3,4.44))
    d.l(*pts[48],513,1063,'A49CD6',4,.67)
    d.dot(513,1233,167,'14132A')
    d.dot(513,1233,167,'D4C7FB',.63,4)
    arrow_line(d,513,1233,shift,133,'ECA990',7)
    v=99*sin(5.32*t-5.5)*sm(t,2,3)
    d.ball(513+v*sin(shift),1233+v*cos(shift),26,R)
    d.tag('Nhìn dọc dây',829,1259,32,W)
def vectors(d,x,y,a,alpha=1):
    r=103
    d.dot(x,y,153,'1C2943',.91*alpha)
    for i in range(6):
        z=i*pi/6
        arrow_line(d,x,y,z,r*(1+.1*sin(i+d.t*3)),MINT,6,alpha)
def polars(d):
    t=d.t;k=d.k
    if k==4:
        intro=sm(t,3.67,5.1)
        x=528-262*intro
        d.tag('Điện trường',541,655,45,MINT,1-sm(t,7.65,9))
        if intro>0:sheet(d,265,999,.1+.89*intro)
        vectors(d,x,999,0,intro)
        if intro<1:arrow_line(d,x,999,0,151,MINT,12,1-intro)
        a=sm(t,8.32,10.57)
        d.arrow(472,997,541,997,A,8,a)
        if a>.063:window(d,764,993,174*a,0,.32,sm(t,15.45,17.75),handle=False)
        arrow_line(d,764,993,0,117,GOLD,9,sm(t,11.49,14.17))
        d.tag('Giấy',266,1342,36,W,intro)
        d.tag('Mắt kính',764,1342,36,GOLD,a)
    elif t<9.25:
        a=.5*pi*sm(t,1.41,3.8)+pi*sm(t,5.44,8.89)
        sheet(d,276,993)
        vectors(d,276,993,0)
        d.arrow(484,993,559,993,'96DCFA',8)
        window(d,770,993,174,a,.32,1,handle=False)
        arrow_line(d,770,993,a,120,GOLD,9)
        d.tag('Nhiều hướng',275,1340,36,W)
        d.tag('Vẫn sáng',764,1340,36,GOLD,sm(t,5.1,7.58))
    else:
        a=sm(t,9.26,11.8);q=sm(t,13.55,16.52)
        display(d,320,982,8,.81)
        d.box(320,983,344,245,'225DA5',.56*q,19)
        for j in range(11):d.l(167+j*30,879,167+j*30,1086,'4167A8',5,q*.5)
        d.arrow(533,986,673,986,MINT,8,a)
        d.dot(810,987,132,'17253C')
        arrow_line(d,810,987,0,98,MINT,9,q)
        d.tag('Lớp lọc',320,1286,38,MINT,q)
        d.tag('Một hướng',810,1286,38,MINT,q)
def draw(d):
    t=d.t;k=d.k
    if k==1:
        a=pi*.5*(sm(t,3.27,5.29)-sm(t,6.94,8.26))
        n=max(0,10-int(max(0,t-.545)/1.082))
        example(d,a,n)
    elif k==2:compare(d)
    elif k==3:wire(d)
    elif k in (4,5):polars(d)
    elif k==6:
        example(d,.97*sm(t,12.49,16.1),8,sm(t,4.52,6.11),sm(t,7.12,9.47))
        d.tag('Trục màn hình',261,1372,33,MINT,sm(t,4.52,6.2))
        d.tag('Trục kính',849,1435,33,GOLD,sm(t,7.05,8.5))
    elif k==7:
        a=.97+(pi*.5-.97)*sm(t,0,1.44)+pi*.5*sm(t,8.79,14.78)
        example(d,a,8,1,1)
        d.tag('90°',248,1385,50,GOLD,sm(t,1.1,2)*(1-sm(t,8,9)))
        d.tag('180°',783,1390,50,GOLD,sm(t,13.97,14.89))
    else:
        q=t<10.75
        a=pi*sm(t,.5,5.61) if q else pi*.5*sm(t,12.26,15.99)
        example(d,a,9-int(t*.5),int(not q),int(not q),q)
        d.tag('Kính màu thường' if q else 'Kính phân cực',526,1463,39,STEEL if q else GOLD)
