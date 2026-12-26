"""Ròng rọc. Dây tiếp tuyến ở hai mép, chiều quay được dẫn bởi hành trình thùng."""
from core.minh_hoa import *
THEME=('5BA1C5','0A1C2E')
ACCENTS={1:['đúng vạch đỏ','chỉ còn một nửa'],2:['kim vẫn gần miếng băng cũ'],3:['chỉ có đúng một đoạn'],4:['cả hai đều đang đỡ nó'],5:['mỗi nhánh góp một nửa lực'],6:['một chấm xanh'],7:['hai mươi xăng ti mét'],8:['Đếm những nhánh dây']}
BRASS='DE9354'
CLAY='F7874E'
S='91BAD5'
MID='28516D'
SLATE='132F49'
SKIN='FFD1A4'
X=348; R0=76; Y=1100; REDLINE=1200
TOP=710
SPAN=170

def wheel(d,x,y,angle,alpha=1):
    a=alpha
    if a<.002:return
    for radius,c in ((81,'173B56'),(73,'80B7D6'),(65,'416785'),(53,'142D46')):
        d.dot(x,y,radius,c,a)
    for j in range(6):
        v=angle+j*pi/3
        d.l(x,y,x+59*cos(v),y+59*sin(v),S,14,a)
    d.dot(x,y,21,MID,a)
    d.ball(x,y,14,A,a)
    d.dot(x+61*cos(angle),y+61*sin(angle),7,R,a)

def cord(d,pts,p=1,alpha=1):
    if p<=0 or alpha<=0:return
    lens=[hypot(x2-x,y2-y) for (x,y),(x2,y2) in zip(pts,pts[1:])]
    goal=sum(lens)*p
    path=[pts[0]]
    for length,b in zip(lens,pts[1:]):
        if length<.001:continue
        if goal<=length:
            path.append(tuple(mix(i,j,goal/length) for i,j in zip(path[-1],b)))
            break
        path.append(b);goal-=length
    d.path(path,'663819',16,alpha)
    d.path(path,A,11,alpha)
    d.path([(x-2,y-2) for x,y in path],'FFF1BF',3,.78*alpha)

def arc(x,y,s):
    return [(x-R0*cos(j*pi/28),y+s*R0*sin(j*pi/28)) for j in range(29)]

def rim(d):
    d.l(136,566,882,566,'483528',53)
    d.l(136,557,882,557,'B97848',45)
    d.l(136,540,882,540,'FFC585',8)
    for x in (151,866):
        d.ball(x,558,12,S)
    for i in range(5):
        d.l(192+i*144,553+i*4,272+i*144,553+i*4,'643221',3,.42)
    d.box(350,1380,428,20,'52758A')
    d.box(350,1371,415,6,'9BCBD7')
    for j in range(12):
        d.l(165+31*j,REDLINE,183+31*j,REDLINE,R,5,.86)
    d.poly([(125,1184),(156,1200),(125,1216)],R)
    d.l(122,1175,122,1225,R,7)

def bucket(d,bottom):
    x=X
    a=bottom-102
    d.path([(x-88,a),(x-75,a-35),(x-45,a-64),(x,a-78),(x+45,a-64),(x+75,a-35),(x+88,a)],S,10)
    d.dot(x,a-78,10,W,1,5)
    d.poly([(x-99,a),(x+99,a),(x+78,bottom-2),(x-78,bottom-2)],CLAY)
    d.poly([(x+36,a),(x+99,a),(x+77,bottom-2),(x+32,bottom-2)],'BD5434')
    d.poly([(x-76,a),(x-43,a),(x-40,bottom-4),(x-59,bottom-4)],'FFB875')
    d.l(x-94,a+6,x+94,a+6,'AC4B32',11)
    d.l(x-103,a-3,x+103,a-3,'FFB467',14)
    d.l(x-75,bottom-5,x+75,bottom-5,'D8633B',10)
    for s in (-1,1):d.ball(x+86*s,a+14,8,'808BAA')
    d.dot(x,bottom-50,22,'FFE5A6')
    d.dot(x,bottom-50,12,'E77545')

def face(d,x,y,f,tape,z=1,a=1):
    if a<.005:return
    def line(x0,y0,x1,y1,c,w,op=1):
        d.l(x+x0*z,y+y0*z,x+x1*z,y+y1*z,c,w*z,a*op)
    def box(dx,dy,w,h,c,op=1):
        d.box(x+dx*z,y+dy*z,w*z,h*z,c,a*op,7*z)
    box(0,0,96,153,'88CBE7')
    box(0,0,84,140,'154162')
    box(10,0,44,119,'F7F1D9')
    for j in range(9):
        v=-46+11.5*j
        line(15 if j%4 else 6,v,29,v,MID,2.5)
    stretch=-46+92*f
    top=-57
    coil=[(x-26*z+z*8*sin(j*pi/2),y+z*mix(top,stretch,j/26)) for j in range(27)]
    d.path(coil,'A0D4DD',3*z,a)
    line(-26,stretch,-26,63,W,4)
    line(-32,stretch,11,stretch,'FF4744',6)
    d.poly([(x+22*z,y+stretch*z),(x+7*z,y+(stretch-8)*z),(x+7*z,y+(stretch+8)*z)],'FB4747',a)
    line(36,46,57,46,A,12,tape)

def scale(d,x,y,direction,f,tape=1,fade=1,mag=0):
    # y là điểm móc vào dây. Cân nằm theo phương dây và nằm giữa dây với bàn tay.
    cy=y+direction*102
    d.l(x,y,x,cy+direction*101,S,9,fade)
    d.dot(x,y,11,W,fade,4)
    face(d,x,cy,f,tape,1,fade)
    sy=cy+direction*112
    d.dot(x,sy,19,S,fade,7)
    d.l(x+11,sy,x+84,sy+direction*12,SKIN,33,fade)
    d.box(x+74,sy+direction*10,55,58,'65AACA',fade,7)
    for j in range(3):
        d.l(x-12+13*j,sy-direction*13,x-12+13*j,sy+direction*10,'E59E7A',13,fade)
        d.l(x-12+13*j,sy-direction*14,x-12+13*j,sy+direction*4,SKIN,11,fade)
    if mag:
        ax,ay=775,900
        d.l(x+54,cy,ax-101,ay,S,3,mag*.61)
        face(d,ax,ay,f,tape,2.06,mag)
        d.tag('Kim cân',ax,ay-202,39,W,mag)
        if tape:
            d.tag('Dấu cũ',ax,ay+208,33,A,mag*tape)

def guide(d,x,a):
    d.l(x,577,x,TOP,S,24,a)
    d.rect(x,587,64,19,S,a)
    d.dot(x,584,8,'1D3D54',a)

def draw(d):
    k,t,u=d.k,d.t,d.u
    def go(phrase,sec=.7,adj=0,f=.5):
        v=d.when(phrase)
        v=(f*d.end if v is None else v)+adj
        return sm(t,v,v+sec)
    def note(s,a=1):
        d.tag(s,505,1459,44,W,a,800,'1C415B')
    rim(d)
    if k==1:
        rise=go('nhấc nó',2,-.15,.2)*(1-go('Bây giờ',1,0,.52))
        redraw=go('vẫn lên',1.9,-.8,.67)
        lift=SPAN*max(rise,redraw)
        bottom=1370-lift
        bucket(d,bottom)
        tape=go('miếng băng',.42,-.2,.47)
        show=go('Kim chỉ',.43,-.45,.31)
        ask=go('một nửa',.61,-.77,.8)
        reveal=go('cho mình mượn',.67,-.12,.83)
        d.arrow(593,900,657,900,C,7,1-reveal,ask)
        d.tag('½ ?',575,844,47,C,ask*(1-reveal))
        wheel(d,747,896,1.67*reveal,reveal)
        show*=1-reveal
        force=go('nhấc nó',.3,-.26,.19)
        scale(d,X,bottom-180-87*(1-sm(t,.1,1.23)),-1,force,tape,1,show)
        note('Nâng thẳng' if not tape else 'Cùng thùng, cùng độ cao')
        return
    if k in [2,3]:
        high=go('kéo xuống',2.55,-.33,.4) if k==2 else (1-go('mình phải chuyển',1,-.7,.85))
        if k==2:
            high*=1-go('nặng người',1.27,-.8,.61)*(1-go('lúc thùng',1.9,-.67,.77))
        lift=SPAN*high;bottom=1370-lift
        fit=go('treo bánh',1.15,-.15,.02) if k==2 else 1
        wind=go('vắt dây',3.08,-.21,.11) if k==2 else 1
        cx=X+R0;gx=X+2*R0;sy=805+lift
        guide(d,cx,fit)
        wheel(d,cx,TOP-82*(1-fit),lift/R0,fit)
        cord(d,[(X,bottom-180)]+arc(cx,TOP,-1)+[(gx,sy)],wind)
        bucket(d,bottom)
        if k==2:
            scale(d,gx,sy,1,go('kéo xuống',.35,-.5,.4),fade=sm(wind,.73,1),mag=go('nhìn cái kim',.65,-.5,.71))
            d.arrow(202,1296,202,1126,C,9,1,high)
            d.arrow(621,941,621,1111,A,9,1,high)
            note('Đổi hướng kéo' if high else 'Gắn bánh vào xà')
        else:
            scale(d,gx,sy,1,1)
            focus=go('một đoạn',.55,-.65,.24)
            d.arrow(X-63,bottom-190,X-63,757,C,10,1,focus)
            d.tag('1',X-103,845,52,C,focus)
            d.photo('galileo','Galileo · 1891',761,911,274,373,1,0)
            d.arrow(594,941,594,1102,A,8,1,go('đầu mình',.73,-.28,.4))
            note('Một nhánh đỡ thùng',focus)
        return

    a=X-R0; bx=X+R0; g=X+2*R0; free=g+R0
    lift=0.;focus=0.;number=0.
    if k==4:
        detach=sm(t,.38,1.3)
        relocate=go('vào quai',1.38,-1.17,.16)
        guide(d,bx,1-detach)
        cord(d,[(X,1190)]+arc(bx,TOP,-1)+[(g,805)],1,1-detach)
        scale(d,g,805,1,0,fade=1-detach)
        wheel(d,mix(bx,X,relocate),mix(TOP,Y,relocate),-pi*relocate/3,1-sm(relocate,.99,1))
        if relocate<.999:
            bucket(d,1370)
            note('Gắn trục vào quai thùng',detach)
            return
        lift=65*go('nhấc tay',2.26,-.32,.54)
        focus=go('hai đoạn',.82,-.16,.78)
        number=focus
    if k==5:
        lift=65*(1-go('còn muốn',1.89,.42,.84))
        focus=go('lực căng',.9)*sm(lift,0,14)
        number=go('mỗi nhánh',.46)
    if k==6:
        lift=64*go('tay kéo',1.65,-.2,.35)*(1-go('vừa rồi',1.08,-.24,.51))
    if k==7:
        lift=SPAN*go('thùng đi',2,-.24,.02)
    if k==8:
        lift=SPAN*max(go('từ đầu',2.3,-.33,.04)*(1-go('bạn đã biết',1.65,0,.47)),go('nhánh dây',1.9,-.42,.84))
        focus=go('nhánh dây',.62,-.36,.85)
        number=focus
    y=Y-lift
    bucket(d,y+270)
    d.l(X,y,X,y+91,S,14)
    d.dot(X,y+89,9,C)
    wheel(d,X,y,-lift/R0)
    attach=go('buộc một đầu',.56,-.08,.22) if k==4 else 1
    d.box(a,577,52,27,S,attach,6)
    d.ball(a,584,10,MID,attach)
    ey=1006-2*lift
    lead=[(a,587)]+arc(X,y,1)
    if k<=5:
        p=sm(t,4.7,8.16) if k==4 else 1
        cord(d,lead+[(bx,ey)],p)
        mag=go('cái cân',.5,-.27,.47) if k==5 else 0
        force=.5*(sm(t,8.8,9.4) if k==4 else 1)
        scale(d,bx,ey,-1,force,fade=sm(p,.9,1),mag=mag)
        if k==4:
            note('Neo một đầu lên xà' if not focus else 'Cả hai bên cùng đỡ',attach)
        if k==5:
            note('Mỗi nhánh đỡ một nửa',number)
    if k>=6:
        adding=go('một bánh',1.05,-.56,.05) if k==6 else 1
        place=sm(t,.05,.45) if k==6 else 1
        guide(d,g,adding)
        wheel(d,g+118*(1-adding),TOP,2*lift/R0,adding)
        sy=805+2*lift
        wind=sm(t,2.5,5.03) if k==6 else 1
        if wind<1:
            cord(d,lead)
            cord(d,[(bx,y),(bx,ey)])
            scale(d,bx,ey,-1,0,fade=1-place)
            cord(d,[(bx,ey)]+arc(g,TOP,-1)+[(free,sy)],wind)
        else:
            cord(d,lead+arc(g,TOP,-1)+[(free,sy)])
        mag=(go('mà kim',.52,-.44,.47)*(1-go('dán thêm',.45,-.5,.59)) if k==6
             else go('Cân thực tế',.57)* (1-go('bạn đã biết',.5)) if k==8 else 0)
        scale(d,free,sy,1,.55 if k==8 else .5,fade=sm(wind,.91,1),mag=mag)
        dot=go('chấm xanh',.48,-.37,.62) if k==6 else 1
        d.dot(free,sy-22,16,W,dot)
        d.dot(free,sy-22,12,'238BFF',dot)
        if k==6:
            d.arrow(732,828,602,787,B,7,dot)
            d.tag('Chấm xanh',782,869,35,B,dot)
            note('Thêm bánh đổi hướng' if dot==0 else 'Theo dõi chấm xanh')
        if k==7:
            # Cùng một thước đo, gốc bên trái là đáy thùng, bên phải là chấm trên dây.
            for x,z,n,v,c,op in [(182,1370,10,-1,C,1),(730,783,20,1,B,go('tổng cộng',.8,-1.1,.55))]:
                d.l(x,z,x,z+v*17*n,c,5,op)
                for i in range(n+1):
                    q=17*i*v+z
                    d.l(x,q,x+(22 if i%5==0 else 10),q,c,4,op)
            d.tag('10 cm',160,1144,36,C,sm(t,1,1.46))
            for dx,h in [(-1,go('bên trái',.79,-.26,.2)),(1,go('bên phải',.8,-.36,.34))]:
                x=X+R0*dx
                d.l(x,Y,x,y,C,4,.36*h)
                d.arrow(x+dx*39,Y,x+dx*39,y,C,7,1,h)
                d.dot(x,Y,7,C,h)
            measure=go('tổng cộng',.98,-.6,.54)
            for z in (783,1123):
                d.l(598,z,718,z,B,3,.85*measure)
            d.arrow(686,783,686,1123,B,9,1,measure)
            d.tag('20 cm',825,958,36,B,measure)
            note('Kéo 20 cm để nâng 10 cm',measure)
        if k==8:
            if not focus:
                note('Cùng thùng, cùng vạch đỏ')
            else:
                note('Đếm nhánh đỡ phần đi lên',focus)
    if focus:
        for i,s in enumerate((-1,1)):
            x=X+s*(R0+45)
            frac=sm(focus,0.4*i,.6+.4*i)
            d.arrow(x,y+8,x,y-141,C,10,1,frac)
            d.tag(str(i+1) if k!=5 else '½',x+s*42,y-95,52,C,number*frac)
