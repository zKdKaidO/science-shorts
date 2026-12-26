"""Sao Kim • trục sao xa cố định, chuyển động đo bằng ngày Trái Đất."""
from core.minh_hoa import *
THEME=('A673F5','0B0921')
INK='FFD76A'
ACCENTS={1:['trưa mai'],4:['bên tối'],7:['reo trước']}
SFX=[dict(khung=7,t_hh=3.77,am='shimmer',muc=-31,ly_do='Điểm đỏ nhìn thẳng đèn, đồng hồ trưa dừng')]
YEAR,SPIN=224.701,243.025
NOON=YEAR*SPIN/(YEAR+SPIN)
RED='FF444B'
def tick(d,x,y,r,f,c):
    d.dot(x,y,r+4,'221F42')
    d.dot(x,y,r,c,.36,3)
    def hand(j,rad):return x+sin(tau*j)*rad,y-cos(tau*j)*rad
    for j in range(12):
        d.l(*hand(j/12,r*.83),*hand(j/12,r*.96),c,4)
    d.l(x,y,*hand(f,r*.72),c,8);d.dot(x,y,8,c)
    d.glow(*hand(f,r*.72),35,35,c,.6)
def star(d,x,y,s=1):
    d.glow(x,y,68*s,68*s,W,.34)
    for j in range(4):
        a=j*pi/2
        d.poly([(x+8*s*sin(a),y-8*s*cos(a)),(x+34*s*cos(a),y+34*s*sin(a)),(x-8*s*sin(a),y+8*s*cos(a))],W)
def venus(d,x,y,r,sun,mark,a=1):
    # Bán cầu hướng nguồn sáng, đặt điểm hẹn trên xích đạo nhìn từ cực bắc.
    d.glow(x,y,r*1.53,r*1.53,'EC8C52',.19)
    d.ball(x,y,r,'CA754A')
    def P(h,l):return x+l*cos(h),y+l*sin(h)
    dark=[P(sun+pi/2+j*pi/42,r*.997) for j in range(43)]
    d.poly(dark,'170F29',.83)
    for j in range(7):
        f=(j-3)*.21
        l=sqrt(1-f*f)*r
        def stripe(p):
            q=f*r+.032*r*sin(6*p+mark*2+j*2.91)
            return x+(p*l)*cos(mark)-q*sin(mark),y+p*l*sin(mark)+q*cos(mark)
        d.path([stripe(j/11) for j in range(-10,11)],'FFDB99',.057*r,.14)
    d.dot(x,y,r,'FCD699',.88,3)
    d.path([P(sun-pi/2+j*pi/42,r*.948) for j in range(43)],A,.055*r,.76)
    X,Y=P(mark,.97*r)
    d.l(x,y,X,Y,W,4,a)
    d.glow(X,Y,r*.61,r*.61,RED,.5*a)
    rr=max(12,r*.115)
    d.dot(X,Y,rr+3.5,W,a);d.dot(X,Y,rr,RED,a)
def lamp(d,x,y,r):
    d.glow(x,y,r*2.95,r*2.95,'FFA340',.53+.04*sin(d.t*2))
    d.glow(x,y,r*1.4,r*1.4,'FFCE4B',.75)
    d.dot(x,y,r,'FFE890')
    d.dot(x,y,.86*r,'FFFFDA')
    for i in range(12):
        a=i*pi/6+.075*d.t
        d.l(x+cos(a)*1.16*r,y+sin(a)*1.16*r,x+cos(a)*1.32*r,y+sin(a)*1.32*r,A,4,.81)
def arc(d,x,y,r,a,b,c,opacity=1,w=5):
    if abs(a-b)<.01 or opacity<=0:return
    L=[(x+r*cos(mix(a,b,i/48)),y+r*sin(mix(a,b,i/48))) for i in range(49)]
    d.path(L,c,w,opacity)
    d.arrow(*L[-5],*L[-1],c,w+2,opacity)
def counters(d,days,k):
    for i,(c,lim,cap,x) in enumerate(((W,SPIN,'Sao xa',282),(A,NOON,'Buổi trưa',738))):
        if k==3 and d.t<7.35+4*i:continue
        z=min(days,lim)
        tick(d,x,1354,66,z/lim,c)
        d.tag(cap,x,1472,37,c)
        if k==7 and i==1 and days>=NOON:
            d.glow(x,1354,190,138,A,.25)
            d.tag('117 ngày',x,1354,40,D,bg=A)
def draw(d):
    k,t,u=d.k,d.t,d.u
    d.stars()
    if k==1:
        x,y,r=521,854,201
        venus(d,x,y,r,-1.9,-1.98+.22*u)
        d.tag('Sao Kim',x,1126,48,'FFCE98')
        for i,(lim,x,cap,c) in enumerate([(SPIN,294,'Tự quay',W),(YEAR,743,'Quanh Mặt Trời',C)]):
            h=sm(t,4.1+i*4.9,7.5+i*4.2)
            tick(d,x,1285,84,h,c)
            d.tag(cap,x,1413,37,c)
            if h>.85:d.tag(str(round(lim))+' ngày',x,1475,49,c,sm(h,.85,.997))
        return
    if k in (2,3):
        x,y,r=730,953,187
        if k==2:
            d.box(237,1162,278,43,'9F8CAA')
            d.path([(172,1154),(140,953),(247,864)],'DAC0AE',21)
            d.poly([(184,917),(306,820),(281,1004)],'955941')
        elif t>1.2:
            star(d,115,y)
            d.tag('Sao xa',150,830,37,W)
            for j in range(13):d.l(138+j*36,y,155+j*36,y,W,4,.72)
        lamp(d,306 if k==2 else 354,y,78)
        h=pi+(.77*(1-sm(t,6.95,9.8)) if k==2 else 0)
        a=sm(t,2.3,3.42) if k==2 else 1
        d.l(373,y,x-r,y,A,6,.65*sm(t,7,10) if k==2 else .88)
        venus(d,x,y,r,pi,h,a)
        if k==2:
            d.tag('Điểm hẹn',566,658,42,W,a)
            d.l(562,704,x+cos(h)*r,y+sin(h)*r-30,W,3,a)
            d.tag('Giữa trưa',512,1337,58,A,sm(t,12.8,14.4))
        else:counters(d,0,k)
        return
    if k in (4,5,6,7):
        x,y,r=523,915,276
        day=0
        if k==4:phi=-pi*sm(t,5.24,8.86)
        elif k==5:
            day=14*sm(t,12.16,16.5)
            phi=-pi*(1+sm(t,.23,3.57))-tau*day/YEAR
        else:
            if k==6:day=14+87*sm(t,1,14)
            else:day=mix(101,NOON,sm(t,.2,3.65))+33*sm(t,10.5,16.6)
            phi=-tau*day/YEAR
        w=pi+day*tau/SPIN
        X,Y=x+r*cos(phi),y+r*sin(phi)
        d.dot(x,y,r,W,.33,3)
        for j in range(24):
            d.dot(x+r*cos(j*pi/12),y+r*sin(j*pi/12),5,W,.35)
        if k in (4,5) or k==7 and t>10:
            star(d,95,y,.75)
            d.l(95,y,95,Y,W,2,.53)
            d.dot(95,Y,5,W)
            for j in range(13):
                d.l(mix(112,X-70,j/13),Y,mix(112,X-70,(j+.5)/13),Y,W,3,.61)
        d.l(x,y,X,Y,A,4,.66)
        lamp(d,x,y,60)
        venus(d,X,Y,67,phi+pi,w)
        if k in (4,5):
            if k==4:
                d.tag('Cùng hướng sao xa',516,1359,46,W,1-sm(t,8,9))
                d.tag('Điểm hẹn đã tối',516,1359,48,'BFA6FC',sm(t,9,10))
            else:d.tag('Giữa trưa',515,1360,51,A,sm(t,2.7,3.8)*(1-sm(t,9,10)))
        if k in (5,6):
            a=sm(t,12.5,13.45) if k==5 else 1-sm(t,10.6,12)
            arc(d,x,y,r-37,2.42,.82,C,a,7)
            d.tag('Quanh đèn',510,1070,36,C,a)
            if k==6:arc(d,X,Y,98,pi*.83,2.32*pi,'FF8174',a,6)
        if k==6:
            d.tag('Tự quay',508,1380,43,'FF9388',1-sm(t,9,12))
            d.tag('Hướng về đèn',515,1380,43,A,sm(t,13,15))
        if k==7:counters(d,day,k)
        return
    # Thước thời gian. Ba mốc khác nhau được đặt theo đúng số ngày.
    x=240
    d.tag('Ngày Trái Đất',518,646,46,W)
    d.l(x,761,x,1450,'988FB7',6)
    for n in range(0,261,10):
        d.l(x-17,761+n*2.6,x+6,761+n*2.6,M,3,.7)
    for i,(n,label,c,start) in enumerate([(0,'Hẹn lúc trưa',A,0),(117,'Trưa kế tiếp',A,8.1),(225,'Hết một năm',C,1.7),(243,'Tự quay đủ vòng',W,4.7)]):
        yy=761+n*2.6
        ty=yy+(-46 if i==2 else 48 if i==3 else 0)
        v=sm(t,start,start+.77)
        d.dot(x,yy,16,c,v)
        d.path([(x,yy),(346,ty),(411,ty)],c,4,v)
        d.tag(str(n),456,ty,46,c,v)
        d.tag(label,740,ty,43,c,v,364)
    h=sm(t,8.4,10)
    d.l(x,761,x,761+h*117*2.6,A,10,h)
    d.dot(x,761+h*117*2.6,29,A,h,5)
    tick(d,608,901,71,sm(t,8.36,10.14),A)
