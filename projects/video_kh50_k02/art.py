"""PIA19401. Đọc trực tiếp bốn khung màu Mastcam và lấy hai mẫu trên cùng ảnh."""
from core.minh_hoa import *
from PIL import ImageStat
THEME=('CE7956','120F1C')
INK='A2D5FF'
ACCENTS={1:['sao Hỏa'],4:['tán xạ'],5:['ánh xanh'],7:['dài hơn nhiều']}
SFX=[dict(khung=1,t_hh=4.2,am='whoosh',muc=-35,ly_do='Khẩu độ mở ra toàn cảnh'),dict(khung=2,t_hh=18.95,am='shimmer',muc=-35,ly_do='Hiện hai ô trời')]
SKY='89C3FF'
@lru_cache(4)
def frame(root,j):
    with Image.open(root/'assets/Gale.gif') as im:
        im.seek(j)
        out=im.convert('RGBA')
        out.info['scale']=1
        return out

@lru_cache(20)
def getcolor(root,x):
    im=frame(root,0)
    return ''.join('%02x'%round(c) for c in ImageStat.Stat(im.crop((x-12,483,x+12,507))).mean[:3])
def photo(d):
    k,t,u=d.k,d.t,d.u
    j=0 if k!=8 else min(3,int(t/1.42))
    im=frame(d.root,j)
    mag=mix(2.43,.806,sm(t,3.75,5.75)) if k==1 else .81+.06*sin(pi*u)
    x=540+(672-462)*max(0,mag-.81)
    y=978+(540-273)*max(0,mag-.81)
    blit(d.img,im,x,y,1,mag)
    def pt(i,j):return x+(i-672)*mag,y+(j-540)*mag
    d.rect(540,230,1120,631,'0A101D')
    d.rect(540,1679,1120,568,'0A101D')
    if k==1:
        rad=mix(215,790,sm(t,3.5,5.6))
        for v in range(80):
            a=v*pi/40;b=a+pi/40
            z=lambda m,r:(540+cos(m)*r,954+sin(m)*r)
            d.poly([z(a,rad),z(b,rad),z(b,810),z(a,810)],'0A101D')
        d.dot(540,954,rad,W,.45*(1-sm(t,4,5.4)),3)
        g=sm(t,8.5,9.35)*(1-sm(t,11,12))
        d.dot(*pt(468,544),32+5*sin(t*3),W,g,3)
        d.tag('Gale   ·   Sao Hỏa',515,1300,54,W,sm(t,12.6,13.5))
    if k==2:
        travel=sm(t,3.8,6)*(1-sm(t,6.5,8.25))+sm(t,8.8,11)*(1-sm(t,13,15))+sm(t,17,18.8)
        a=sm(t,1,2)
        d.dot(*pt(mix(476,1114,travel),495),24,W,a,4)
        d.dot(*pt(476,495),24,W,sm(t,16.5,17.7),4)
        for n,X in enumerate((476,1114)):
            a=sm(t,15.55+n*2.65,16.6+n*2.65)
            xx=325+395*n
            d.l(*pt(X,524),xx,1150,W,3,.68*a)
            d.box(xx,1220,310,151,W,a,16);d.box(xx,1220,300,141,getcolor(d.root,X),a,13)
    if k==8:
        g=sm(t,4.35,5.55)*(1-sm(t,10.5,12))
        d.rect(540,1221,1100,363,'0A101D',g)
        d.dot(*pt(477,563),71,SKY,.8*sm(t,6.5,8)*(1-sm(t,12,13)),3)
        d.tag('Curiosity     /     Gale',504,1235,45,W,1-g)
        for z in range(4):d.l(252+z*136,1314,369+z*136,1314,SKY if z==j else W,9,1 if z<=j else .25)
    d.tag('NASA/JPL-Caltech/MSSS/Texas A&M Univ.',537,1432,27,'C0CBDE',sm(t,4,5.6) if k==1 else 1)

def tank(d):
    k,t=d.k,d.t
    q=sm(t,8,11) if k==4 else 0
    a=1-q;beam=sm(t,1.7,3.2) if k==3 else 1
    d.box(520,906,638,422,'86D5E7',.32*a,37)
    d.box(520,906,622,406,'13304A',a,30)
    d.box(520,910,592,374,'234359',a,24)
    for i in range(65):
        x=247+((i*193.22+7*t)%540)
        y=749+((i*i*53.8+5*t)%311)
        d.dot(x,y,2+i%4,W,.34*a)
    d.rect(106,908,169,78,'5B607D',a)
    d.box(175,908,47,129,'9BACA6',a)
    d.l(194,859,194,953,W,10,a)
    d.glow(198,902,110,160,A,a*beam)
    d.glow(539,905,650,62,A,beam*a*.4)
    d.flow([(203,907),(505,907),(845,907)],'FFEBB2',13,6,.36,beam*a)
    z=sm(t,14,15.2) if k==3 else 0
    d.l(831,907,1080,907,A,8,(1-z)*a)
    d.box(864,mix(580,895,z),44,353,'5D575B',z)
    d.box(858,mix(580,895,z),13,353,'B9A496',z)
    side=sm(t,4.3,6) if k==3 else 1.
    d.flow([(506,907),(505,1240)],SKY,6,7,.46,a*side)
    d.ball(506,907,9+q*59,'E7A36B')
    d.glow(506,907,132,135,'FFE5C5',.38)
    d.orbit(505,1276,70,34,W,side*a,6)
    d.dot(505,1276,32,SKY,side*a);d.dot(505,1276,20,D,side*a)
    d.dot(493,1266,8,W,a*side)
    d.tag('Nhìn từ bên hông',505,1374,38,SKY,a*side)
    d.tag('Nước pha sữa',510,631,41,W,a)
    if k==4:
        d.tag('Bụi sao Hỏa',515,1320,52,'FFAC81',sm(t,12.3,13.3))
        for i in range(38):
            x=44+(i*245+17*t)%1004; y=620+(i*i*5.55+20*t)%563
            d.ball(x,y,6+i%18,'CF8966',q*.64)

def scatter(d):
    t=d.t
    q=sm(t,3,4.25)
    d.glow(40,946,360,360,A,.42)
    d.dot(-21,946,126,'FFE8C2')
    d.flow([(78,946),(460,946)],W,9,10,.42)
    for i,c in enumerate([R,A,SKY]):
        d.l(78,940+i*6,452,940+i*6,c,4,.9)
    d.ball(470,945,49+7*q,'C18857')
    for i in range(25):
        a=.83*(i-12)/12
        c=(A,R)[i%2]
        v=sm(t,3.5,5.8)
        d.flow([(480,945),(480+619*cos(a),945+539*sin(a))],c,4,4,.41,.51*v)
    z=sm(t,7.75,9.4)
    for i in range(-4,5):
        d.flow([(485,945),(1100,945+14*i)],SKY,6,5,.53,.73*z)
    d.glow(812,947,410,108,SKY,.33*z)
    d.tag('Góc rộng',711,639,39,A,sm(t,5,6.4),bg='311E25')
    d.tag('Gần hướng cũ',749,1074,39,SKY,z,bg='101D33')
    d.tag('Hạt bụi',365,1080,40,W,q)

def camera(d):
    t=d.t
    q=sm(t,5.1,7.65)
    d.glow(107,733,460,520,SKY,.8)
    d.dot(109,741,75,'FFECE6')
    d.glow(173,1260,460,411,'C1714A',.46)
    for i in range(33):
        x=329+(i*114.1+t*9)%321;y=605+(i*i*44.4+t*4)%731
        d.ball(x,y,5+i%11,'CE845B',.62)
    x,y=799,979
    for j,color in enumerate((SKY,'FFAD75')):
        yy=784+450*j
        z=1-abs(q-j)
        d.flow([(115,748),(478,yy),(x,y)],color,10,6,.45,.2+.8*z)
        d.ball(478,yy,16,A)
    theta=atan2(979-mix(784,1234,q),321)
    d.poly([(x,y)]+[(x-650*cos(theta+a),y-650*sin(theta+a)) for a in (-.137,.137)],'FFB37E' if q>.55 else SKY,.18)
    d.l(813,951,813,1238,'566479',35)
    d.box(805,1247,306,75,'E6D9CB')
    for j in range(3):
        d.ball(699+106*j,1327,54,'515164')
        d.dot(699+106*j,1327,23,'C1BFC3')
    d.rect(x,y,185,125,'BAAC90',1,theta)
    d.rect(x-76*cos(theta),y-76*sin(theta),76,94,'505972',1,theta)
    d.rect(x-117*cos(theta),y-117*sin(theta),11,107,SKY if q<.5 else 'F8B07E',1,theta)
    d.tag('Sát Mặt Trời',527,1433,42,SKY,1-sm(q,.08,.47))
    d.tag('Lệch sang bên',527,1433,42,'FFBB96',sm(q,.54,.93))

def layer(d):
    t=d.t
    x,y=695,1970
    for r,c in [(960,'522C29'),(891,'734336'),(810,'874F39'),(731,'AE674B')]:
        d.dot(x,y,r,c)
    for j in range(150):
        r=737+(j*19.7)%213; a=-1.2+(j*4.45+t*.01)%1.5
        d.dot(x+r*sin(a),y-r*cos(a),j%4+2,'FFBE8F',.56)
    d.dot(x,1240,15,W)
    for j in range(2):
        phase=sm(t,7.6,9)
        z=(1-phase)*sm(t,2.6,3.25) if not j else phase
        sx,sy=(695,657) if not j else (106,1174)
        d.glow(sx,sy,189,189,'FCBB85',z)
        d.dot(sx,sy,59,'FFDB83',z)
        a=atan2(sx-x,1240-sy)
        L=-730*cos(a)+sqrt(960**2-(730*sin(a))**2)
        h=x+L*sin(a);k=1240-L*cos(a)
        d.l(sx,sy,h,k,W,4,z)
        d.flow([(h,k),(x,1240)],A,5+j*6,8,.38,z)
        d.tag(('Giữa trưa','Gần lặn')[j],385,818,48,W,z)
    d.tag('Khí quyển',345,1073,39,W,.92,bg='442D36')
    d.tag('Mặt đất',674,1351,41,'FFDAB2')

def draw(d):
    if d.k in (1,2,8): photo(d)
    elif d.k in (3,4): tank(d)
    elif d.k==5: scatter(d)
    elif d.k==6: camera(d)
    else: layer(d)
