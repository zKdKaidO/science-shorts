"""Con chim cân bằng. Các điểm của tấm bìa quay quanh đúng chỗ tì."""
from core.minh_hoa import *
THEME=('55DFDA','0D1B2C')
PAPER='49CDBF'
LIGHT='9DEED6'
TEAL='218B91'
INK='FFD97C'

def draw(d):
    t,k,u=d.t,d.k,d.u
    def go(key,l=.65,off=0,at=.45):
        s=d.when(key)
        if s is None: s=at*d.end
        return sm(t,s+off,s+off+l)
    # Tọa độ theo chim. x đi từ mỏ về đuôi, y dọc sải cánh, z hướng xuống.
    x0,y0=414,923
    phi,elev=-.39,.52
    pitch=roll=support=lift=fold=0
    stretch=0 if k<4 else 1
    coin=0 if k<3 else 1
    cx=163 if k<=3 else -65
    cg=0
    tag=''
    if k==1:
        lift=-145*(1-sm(t,.3,2.7))
        pitch=1.12*go('Thả tay',.57,.55,.51)
        tag='Chỉ mỏ chạm bút' if pitch<.5 else 'Đuôi rơi trước'
    if k==2:
        v=go('dịch đầu bút',3.8)
        support=162*v
        pitch=.41*(1-v)
        cg=go('một chấm',.4,-.65,.6)
        tag='Lùi điểm tựa về bụng' if cg<.25 else 'Trọng tâm'
    if k==3:
        coin=go('hai đồng xu',1,-.4,.08)
        pitch=.63*go('Vẫn chúi đuôi',.49,-.15,.26)*(1-go('từ trên xuống',.7,0,.4))
        high=go('từ trên xuống',1.2,-.12,.4)
        elev+=.95*high;phi-=1.18*high
        x0+=100*high
        y0-=100*high
        tag='Cả hai xu đều ở phía đuôi' if high>.3 else 'Mỗi cánh một đồng xu'
    if k==4:
        x0,y0=510,930
        elev,phi=1.48,-pi/2
        stretch=go('hai đầu cánh',3,-.6,.05)
        slide=go('dịch cả hai',d.end*.14,-.05,.83)
        cx=163-323*stretch+95*slide
        fail=go('chúi ngược',.65,0,.43)*(1-go('giữa hai vị trí',1,0,.66))
        pitch=-.68*fail
        elev-=1.13*fail;phi+=1.26*fail
        x0-=75*fail
        tag='Gập cánh về trước' if stretch<1 else ('Đầu chúi xuống' if fail>.25 else 'Trượt hai xu về sau' if slide>0 else 'Hai xu vượt qua mỏ')
    if k>=5:
        x0,y0=505,892
        elev=.16
        phi=-pi/2
        fold=1
    if k==5:
        fold=0
        turn=go('Hạ máy',1.35,-.3,.79)
        elev+=1.25*(1-turn)
        roll=.46*go('chạm nhẹ',.66,.12,.23)*(1-go('chuyện trước',.88,0,.55))
        tag='Cân trước, sau' if u<.23 else ('Vẫn dễ lật' if turn<.6 else 'Hai xu còn cao')
    if k==6:
        fold=go('gập hai',2.35,0,.04)
        cx=-65+19*sin(pi*go('chỉnh lại',2.1,-.3,.3))
        cg=go('chấm đại diện',.7,-.3,.44)
        tag='Hạ đều hai cánh' if cg<.35 else 'Trọng tâm thấp hơn mỏ'
    if k==7:
        # Hai lần đẩy, mỗi lần thả thì biên độ lắc giảm dần.
        def kick(phrase,start,back,amp):
            z=d.when(phrase)
            if z is None:z=back*d.end
            a=max(0,t-z)
            return amp*sm(t,start,start+.8)*cos(3.65*a)*exp(-.75*a)
        inf=d.when('Nghiêng về phía') or d.end*.58
        roll=kick('tạo ra một',.07,.48,.55)-kick('cú xoay cũng',inf,.71,.53)
        cg=1
        tag='Trọng lực kéo thẳng xuống'
    if k==8:
        change=go('ngón tay',1.4,-.6,.12)
        start=d.when('Chạm nhẹ vào đuôi') or d.end*.22
        z=max(0,t-start-.55)
        pitch=.36*sm(t,start,start+.55)*exp(-.7*z)*cos(4.4*z)
        top=go('Từ trên',1.35,-.48,.5)*(1-go('Nhìn ngang',1.54,-.6,.74))
        phi+=1.18*(1-top)
        elev+=1.26*top
        x0-=92*(1-top)
        cg=go('Nhìn ngang',1.1,.3,.75)
        tag='Chỉ tựa vào đầu mỏ'
    def view(x,y,z):
        return x0+x*cos(phi)+y*sin(phi),y0+z*cos(elev)+(-x*sin(phi)+y*cos(phi))*sin(elev)
    def point(x,y,z):
        x-=support
        y,z=y*cos(roll)-z*sin(roll),z*cos(roll)+y*sin(roll)
        x,z=x*cos(pitch)-z*sin(pitch),z*cos(pitch)+x*sin(pitch)
        return view(x,y,z+lift)
    def patch(pts,c,alpha=1):
        pp=[point(*p) for p in pts]
        d.poly(pp,c,alpha)
        d.path(pp+[pp[0]],'C0F8DE',1.7,alpha*.68)
    d.glow(500,1050,720,430,'44C7B2',.13)
    # Chân đỡ luôn kết thúc tại điểm tì, kể cả lúc chuyển góc.
    height=399*cos(elev)
    swap=change if k==8 else 0
    if k==1:
        d.box(507,1277,838,21,'8C5B44')
        d.box(507,1266,838,7,'FEC88B')
    if swap<1:
        x=x0-290*swap
        for dx,w,c in [(0,51,'BD683D'),(-6,33,'FFB05A'),(-14,6,'FFDD94')]:
            d.rect(x+dx,y0+height*.5,w,height,c,(1-swap)*(1-.76*cg if k in (6,7) else 1))
        d.poly([(x-27,y0+65*cos(elev)),(x,y0),(x+27,y0+65*cos(elev))],'FFE1AD',1-swap)
        d.dot(x,y0,7,D,1-swap)
    if swap>0:
        x=x0+300*(1-swap)
        d.l(x-239,y0+height,x,y0+39,'C37356',94,swap)
        d.l(x-247,y0+height,x-6,y0+39,'FFBF8A',78,swap)
        d.l(x-21,y0+41,x-49,y0+41+50*cos(elev),'FFE1BA',34,swap)
    def wing(j):
        inner=(146,j*30,-12)
        elbow=(138,j*241,-42)
        ox=163-stretch*339
        oy=344-66*fold
        oz=-54+258*fold
        patch([inner,(91,j*45,-16),(63,j*214,-43),elbow],LIGHT)
        patch([inner,elbow,(206,j*219,-38),(254,j*52,-4)],PAPER)
        patch([(63,j*214,-43),elbow,(ox+62,j*oy,oz),(ox-43,j*(oy-52),oz)],PAPER)
        patch([elbow,(206,j*219,-38),(ox+78,j*(oy+27),oz),(ox+62,j*oy,oz)],TEAL)
        d.l(*point(63,j*214,-43),*point(206,j*219,-38),W,4,.6)
        for a in range(3):
            d.l(*point(147+21*a,j*77,-18),*point(146+21*a,j*176,-34),TEAL,4,.65)
        if coin>0:
            xx,yy=point(cx,j*(oy-19),oz-6)
            yy-=(1-coin)*121
            d.dot(xx,yy+5,36,'A96932',coin)
            d.dot(xx,yy,36,A,coin);d.dot(xx,yy,28,'DB9231',coin,4)
            d.dot(xx-9,yy-11,8,'FFF3AB',coin)
    wing(-1)
    patch([(200,0,-9),(352,-78,0),(322,0,0)],TEAL)
    patch([(200,0,-9),(322,0,0),(352,78,0)],PAPER)
    patch([(19,0,-8),(144,-56,-19),(292,0,-3),(144,56,-19)],LIGHT)
    patch([(0,0,0),(61,-28,-17),(61,28,-17)],'FF985A')
    patch([(35,0,-17),(85,-43,-30),(127,0,-22),(85,43,-30)],PAPER)
    for j in [-1,1]:
        a,b=point(72,j*20,-31)
        d.dot(a,b,10,D);d.dot(a-3,b-4,3,W)
    wing(1)
    if k in (3,4) and elev>1.05:
        for z in range(-18,19):d.l(x0+z*23,y0,x0+z*23+10,y0,A,3,.85)
        d.tag('mỏ',x0+82,y0-44,31,A,1,100,D)
    if k in (5,7) and abs(roll)>.16:
        x,y=point(cx,copysign(278,roll) if k==5 else copysign(257,roll),-54 if k==5 else 204)
        if k==5:d.arrow(x,y-117,x,y-42,R,8)
    d.dot(x0,y0,12,W);d.dot(x0,y0,19,C,1,4)
    if cg:
        ax,ay=point(162,0,-14) if k==2 else point(0,0,139)
        if k!=2:
            for j in range(12):d.l(x0,y0+j*14,x0,y0+j*14+6,W,3,cg*.7)
            d.l(x0,y0,ax,ay,A,4,cg)
        d.glow(ax,ay,117,117,A,.44*cg)
        d.dot(ax,ay,19,A,cg);d.dot(ax,ay,25,W,cg,3)
        if k==7:
            d.arrow(ax,ay+28,ax,ay+185,A,9,go('Trọng lực',.35,-.26,.33))
            if abs(roll)>.18:
                d.l(ax,ay,x0,ay,C,3,.7)
                d.dot(x0,ay,4,C)
    d.tag(tag,507,1395,44,A if k!=7 else W,1,838,'163649')
