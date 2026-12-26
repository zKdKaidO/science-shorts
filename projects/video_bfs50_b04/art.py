"""Mặt trước của hộp quà và mặt cắt ngang bộ kích lẫy."""
from core.minh_hoa import *

THEME = ('60DCCE', '0C1825')
INK = 'FFE095'
Y='FFCE4B'
Z='51DCFF'
H='F5B591'
P='FF725D'
T='914455'
L='122339'

def pt(x,y,r,b):
    return x+r*cos(b),y+r*sin(b)

def screw(d,x,y,r=15,b=-.6,a=1):
    d.dot(x,y+3,r+3,'071124',a)
    d.ball(x,y,r,'E6F5F5',a)
    d.l(*pt(x,y,r*.63,b),*pt(x,y,-r*.63,b),L,r*.26,a)

def ribbon(d,x,y,r,s):
    y-=r
    d.box((x+702+s)/2,y,702+s-x,80,'B46641',1,6)
    d.box((x+702+s)/2,y-3,702+s-x,74,'FEE2A4',1,5)
    for h in [-30,24]:
        d.l(x,y+h,701+s,y+h,'CC744A',3)
    for i in range(11):
        xx=686+s-i*45
        if xx>x+20 and abs(xx-485-s)>34:d.dot(xx,y-3,4,'A77055',.7)
    xx=485+s
    p=[pt(xx,y-3,29 if i%2==0 else 12,-pi/2+i*pi/5) for i in range(10)]
    for i in range(10):
        d.poly([(xx,y-3),p[i],p[(i+1)%10]],'DF2640')
    for h in [-1,1]:
        d.box(680,y+h*56,48,26,'DC9A73',1,6)
        d.l(657,y+h*46,702,y+h*46,'FFD1AA',5)

def gear(d,x,y,r,b,a):
    d.dot(x,y,r+10,'41636B',a)
    for j in range(16):
        q=b+pi*(j+.5)/8
        d.poly([pt(x,y,r+i,q+z) for i,z in [(5,-.18),(34,-.12),(34,.07),(5,.124)]],'BCD5D8',a)
        d.l(*pt(x,y,r+33,q-.12),*pt(x,y,r+33,q+.07),W,4,a)
    d.dot(x,y,r+3,'E4F1E7',a,10)
    d.dot(x,y,r-12,'132B3B',a,15)

def pawl(d,x,y,z,a=1):
    # Lever tip at (x,y) at engagement. Fixed shaft, rotating body.
    b=(z-1)*.37
    def rot(p,q):return (x-127+p*cos(b)-q*sin(b),y-40+p*sin(b)+q*cos(b))
    d.l(*rot(-80,0),*rot(126,0),'8A4242',37,a)
    d.l(*rot(-80,-4),*rot(126,-4),P,33,a)
    d.poly([rot(102,-12),rot(138,-12),rot(137,42),rot(121,42)],P,a)
    d.l(*rot(-68,-11),*rot(119,-11),'FFD4A8',4,a)
    d.dot(*rot(0,0),29,'D96943',a)
    screw(d,*rot(0,0),18,b-1,a)

def cam(d,z,f,a):
    # Flattened slotted ring. Its height at the driving pin is fixed.
    r=123*z
    y=950-r
    d.box(515,1136,782,188,'22364A',1,27)
    d.box(414,y+33,558,238,'237780',f,21)
    d.l(149,y-80,678,y-80,'6DF3DB',12,f)
    for c,w in [('C2EFDD',66),(L,53)]:
        d.l(250,950-r,548,1073-r,c,w,f)
    for q in (190,616):
        d.l(q,y-51,q,y+119,'9AE7D9',6,.65*f)
    d.l(250+298*z,1195,250+298*z,950,'36699F',51)
    d.l(242+298*z,1190,242+298*z,950,Z,7)
    d.ball(250+298*z,950,27,Z)
    d.tag("Chốt trên đĩa",294+229*z,1265,36,Z)
    d.tag("Rãnh nghiêng",381,y-143,36,'82F8D6',f)
    if f>.9 and z<1:d.arrow(588,1130,676,1130,Z,6,.9)
    d.arrow(110,903,110,793,C,7,z)
    gear(d,886,1016,232,0,1)
    d.dot(886,1016,201,'152C3D')
    d.dot(886,1016,164,H,1,23)
    screw(d,886,1016,28)
    # Tail center is x=679 when lowered. Stop after the ring lifts 45 px.
    pawl(d,886,771,a)
    d.tag("Lẫy",746,594,36,P)
    d.l(749,634,759,686,P,4)
    d.glow(676,770,82,79,Y,.48*a)
    d.glow(886,766,77,72,Y,.53*a)
    d.tag("Vòng đẩy lên",486,1400,47,C,z*(1-a))
    d.tag("Mũi lẫy hạ xuống",499,1400,47,P,a)

def draw(d):
    k,t,u=d.k,d.t,d.u
    def g(word,w=1,delay=0,h=.5):
        c=d.when(word)
        c=c if c is not None else d.end*h
        return sm(t,c+delay,c+delay+w)
    if k==6:
        z=.65*g("trượt lên dốc",1.6)+.35*g("Mép vòng",1.2)
        cam(d,z,g("rãnh nghiêng",.72),sm(z,.73,1));return
    if k==8:
        fade=1-g("Riêng trong",.61)
        if fade>.5:
            im=picture(d.root/'assets/reel.jpg')
            blit(d.img,im,512,935,fade,.42)
            d.tag("Eric Tschernow · CC BY-SA 4.0",512,1304,29,M,fade)
            d.tag("Bộ cuộn dây an toàn",514,1412,44,W,fade)
            if fade>.5:return
    # The ribbon travels one arc length per turn. A single stationary exit slot.
    x,y,r=370,1010,170
    if k in (4,5,8):x,y,r=480,985,250
    s=lock=lag=elastic=0
    vane=1 if k>=3 else 0
    disc=coil=1 if k>=5 else 0
    gold=blue=disc
    label=""
    if k==1:
        back=g("Mình bắt đầu",1.5)
        s=158*(g("Kéo từ từ",2.3)-g("Nhưng nếu",.53))+127*(g("giật một cái",.3)-back)
        d.tag("Giữ ngôi sao ở trong hộp",505,1420,42,W,g("tự khóa ngay")-back)
    if k==2:
        p=g("Thử kéo",1.58)-g("dây ra",.45,.4)+248/185*g("Giật mạnh",.31)
        elastic=g("thêm một sợi",1.4)
        s=185*p*(1-g("Hay là",1.2))
        s+=194*(g("Kéo ra làm",1.1)-g("buông tay",.89))
        h=g("Có điều",1.6)-g("chun căng gần",.65,-.41)+g("gần như nhau",.33,.15)
        s+=165*h
        label="Dây chun kéo về" if u<.76 else "Cùng vạch · cùng độ căng"
    if k==3:
        vane=g("vành răng",.78)
        lock=g("Ấn mũi",.39)-g("Nhấc lẫy",.38)
        s=r*pi/4*g("một cái lẫy",2.4)+117*g("cuộn lại quay",1.5)
    if k==4:
        disc=g("một đĩa nhỏ",1.1)
        coil=g("lò xo mềm",.94)
        gold=g("vạch vàng",.46)
        blue=g("vạch xanh",.53)
        label="Cùng trục, quay riêng"
    if k==5:
        a=g("Cuộn bắt đầu",3.6)
        b=g("Thu về",.8)
        q=g("giật nhanh",.49)
        s=304*(a-b)+r*pi/4*q
        lag=.095*sin(a*pi)*(1-b)+pi/4*q-.1*g("Do quán tính",2)
        label="Đĩa theo kịp" if u<.44 else "Đĩa trễ một nhịp"
    if k==7:
        z=g("cuộn lùi",1)
        lock=1-.48*z-.52*g("được trả về",.53)
        lag=.71*(1-g("Lò xo đưa",1.23))
        s=r*pi/4-23*z-39*g("được trả về",.7)+176*g("Kéo lại",2.3)
        label="Đã khóa" if lock>.6 else ("Răng lùi" if lock>.15 else "Kéo êm · dây đi tiếp")
    if k==8:
        q=g("vừa giật",.44)
        s=r*pi/4*q
        lag=pi/4*q
        lock=sm(q,.68,1)
        label="Quán tính của đĩa"
    angle=s/r
    d.glow(x,y,r+170,r+170,H,.14)
    if k in (1,2,3,7):
        d.box(387,975,625,712,'7D3F37',1,34)
        d.box(387,960,625,706,'B9705A',1,33)
        d.box(386,958,590,670,'5B3336',1,28)
        d.box(385,967,572,650,'251F2C',1,24)
        for q in (135,630):
            for h in (691,1241):screw(d,q,h,12)
        ribbon(d,x,y,r,s)
        if k==2:
            d.l(650,760,650,913,Y,4,g("Có điều"))
            d.dot(650,749,9,Y,g("Có điều"))
        if k in (1,2):
            x0=750+s*.3
            d.arrow(x0,730,min(956,x0+98),730,H,8,.74)
    if vane>0:gear(d,x,y,r,angle,vane)
    d.dot(x,y,r-19,'CC7F50')
    for i in range(4):
        d.dot(x,y,r-23-i*8,'F6C37A',1,5)
    d.dot(x,y,r-55,'89463D')
    d.dot(x,y,r-63,'553743')
    for j in range(5):
        z=angle+2*pi*j/5
        d.l(*pt(x,y,25,z),*pt(x,y,r-69,z),'DD9764',21)
        screw(d,*pt(x,y,r-81,z),8,z)
    if k==2:
        xx,yy=pt(x,y,74,pi*.5+angle)
        d.l(612,1199,xx,yy,'6A3453',23,elastic)
        d.l(612,1199,xx,yy,'F491A0',18-6*s/235,elastic)
        screw(d,612,1199,17,-.9,elastic)
        screw(d,xx,yy,16,angle,elastic)
    if disc>0:
        rr=r*.65
        b=angle-lag
        d.dot(x,y,rr+7,L,disc)
        d.dot(x,y,rr,'65ADCF',disc)
        d.dot(x,y,rr-9,'295976',disc)
        d.dot(x,y,rr*.8,'21435B',disc)
        for j in range(6):
            z=b+pi*j/3
            d.dot(*pt(x,y,.68*rr,z),.13*rr,L,disc)
        # Helical coupling joins the two radial pins.
        arc=[]
        for j in range(67):
            z=mix(b+.36,angle+1.45,j/66)
            arc.append(pt(x,y,.75*rr+.18*rr*j/66+sin(j*pi/3)*.05*rr,z))
        d.path(arc,'DAEEFC',4,coil)
        d.ball(*arc[0],9,Z,coil);d.ball(*arc[-1],9,Y,coil)
        if lag>.118:
            d.path([pt(x,y,rr+12,b-pi/2+j*lag/18) for j in range(19)],W,5)
        for v,h,i,j,c in [(angle,gold,rr+15,r-16,Y),(b,blue,38,rr-8,Z)]:
            q=v-pi/2
            d.l(*pt(x,y,i,q),*pt(x,y,j,q),L,29,h)
            d.l(*pt(x,y,i,q),*pt(x,y,j,q),c,19,h)
            d.glow(*pt(x,y,j,q),48,48,c,h*.31)
    screw(d,x,y,34,angle-.5)
    if k>=3 and k!=6:
        show=g("một cái lẫy",.65) if k==3 else 1
        pawl(d,x,y-r-14,lock,show)
        d.glow(x,y-r-17,73,79,Y,lock*.49)
        if k==3:
            d.tag("Lẫy",252,686,42,"FFAC95",show)
            d.tag("Chặn răng" if lock>.4 else "Trục quay tự do",503,1410,48,P if lock>.4 else C,show)
    if k in (4,5,8):
        d.dot(316,1341,12,Y,gold);d.tag("Cuộn",401,1341,39,Y,gold)
        d.dot(598,1341,12,Z,blue);d.tag("Đĩa",660,1341,39,Z,blue)
    if label:d.tag(label,505,1432,44,W,elastic if k==2 else 1)
