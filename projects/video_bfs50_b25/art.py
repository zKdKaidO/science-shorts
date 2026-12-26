"""Mười hai vạch, mười hai tranh. Ếch lắp từ các khớp bàn chân, gối và vai."""
from core.minh_hoa import *
from core.tu_lieu import clip
THEME=('BA91FF','161829')
P='FFF0BE'
V='BEA4FF'
DK='142A37'
LEAF='218770'
LINE='90CD58'
BACK='634154'
def frog(d,x,y,s,frame,a=1):
    # y ở gân lá. Chân nén trước và sau cung bay.
    z=frame%12
    air=max(0,min(1,(z-2)/8))
    h=119*4*air*(1-air)
    crouch=(0,1,.7,0,0,0,0,0,0,0,.8,1)[z]
    stretch=(0,0,.33,.96,1,.91,.83,.8,.93,.98,.2,0)[z]
    def xy(i,j):return x+i*s,y+j*s
    def dot(i,j,r,c):d.dot(*xy(i,j),r*s,c,a)
    def line(i,j,p,q,c,w):d.l(*xy(i,j),*xy(p,q),c,w*s,a)
    leaf=[(78*cos(tau*j/24),13*sin(tau*j/24)) for j in range(24)]
    d.poly([xy(i,j+7) for i,j in leaf],LEAF,a)
    line(0,0,0,19,A,5)
    for j in [-1,1]:line(0,8,j*58,4,'66CA91',3)
    body=-42-h+12*crouch-18*stretch
    for j in [-1,1]:
        hip=body+13
        knee=body+6+19*stretch
        kx=49-24*stretch
        ankle=min(0,body+36+36*stretch)
        line(j*21,hip,j*kx,knee,'268364',20)
        line(j*kx,knee,j*(39-27*stretch),ankle,'43A754',14)
        for q in [-7,0,7]:
            line(j*(39-27*stretch),ankle,j*(54-35*stretch+q),ankle+4,'25624A',6)
        ax=30+21*stretch
        line(j*19,body-8,ax*j,body+33-54*stretch,'279455',10)
        dot(ax*j,body+33-54*stretch,6,'85BF43')
    dot(0,body,33,'4EA73D');dot(0,body+5,24,'D5EA72')
    head=body-21
    line(-16,head,16,head,'65C84C',48)
    for j in [-1,1]:
        xx=j*23
        dot(xx,head-16,19,'459F4C')
        dot(xx,head-16,14,'FFFDEC')
        dot(xx+j*1,head-14,8,DK)
        dot(xx+3,head-18,3,W)
        dot(j*29,head+3,4,'FF9E64')
    d.path([xy(v,head+5+5*cos(v*pi/30)) for v in range(-15,16,5)],DK,max(1.5,s*3),a)
def strip(d,y,frame,step=208,sc=1,n=3,all_same=False):
    x0=509-(frame%1)*step
    for i in range(-n,n+1):
        x=x0+i*step
        if x<-step or x>1080+step:continue
        d.rect(x,y,step-3,267*sc,P)
        frog(d,x,y+95*sc,.91*sc,(0 if all_same else (floor(frame)-i)%12))
def drum(d,phase,slots=1,r=351,y=1057,tilt=.27,gap=.12,highlight=True):
    # phase tính theo số bước giấy. Nửa gần dời ngược chiều nửa xa.
    def pt(f,z):
        v=(f-phase)*tau/12
        return 510+r*sin(v),y+z-r*tilt*cos(v)
    def wall(a,b,h1,h2,c):
        d.poly([pt(a,h1),pt(b,h1),pt(b,h2),pt(a,h2)],c)
    def rim(a,b,z,c,w):d.l(*pt(a,z),*pt(b,z),c,w)
    d.box(510,y+185,43,99,'7D6981')
    d.box(510,y+230,294,23,'A68E98')
    d.orbit(510,y+144,r+7,r*tilt,'9B6958',1,13)
    for near in (False,True):
        for i in range(12):
            t=(i-phase)*tau/12
            if (cos(t)<0)!=near: continue
            p,q=i-.5,i+.5
            wall(p,q,-77,141,'7D4356' if near else P)
            rim(p,q,141,'D69874',7)
            rim(p,q,-77,'E8AE7B',6)
            d.l(*pt(p,-77),*pt(p,141),'BC8669',4)
            if not near and cos(t)>.31:
                x,z=pt(i,85)
                frog(d,x,z,.73*min(1,cos(t)*1.4),i)
            if slots>.001:
                cut=gap*slots
                for j,h in [(p,i-cut*.5),(i+cut*.5,q)]:
                    wall(j,h,-77-124*slots,-78,'A26254' if near else '573348')
                    rim(j,h,-77-124*slots,'EDAE76',6)
                    if near and highlight and abs(sin(t))<.27:
                        l=h if j==p else j
                        d.l(*pt(l,-77-124*slots),*pt(l,-77),A,4)
def viewer(d,f,y,blur=0,dark=0):
    d.box(509,y,349,311,P,1,18)
    if blur>0:
        for sign in (-1,1):
            frog(d,509+sign*67*blur,y+100,1.025,(f+sign)%12,.29*blur)
    frog(d,509,y+100,1.025,f)
    if dark:d.box(509,y,349,311,DK,dark,18)
def draw(d):
    t,u,k=d.t,d.u,d.k
    def tm(key,at):
        v=d.when(key)
        return v if v!=None else d.end*at
    def go(key,dur=1,off=0,f=.5):
        v=tm(key,f)+off
        return sm(t,v,v+dur)
    def tag(s):d.tag(s,512,1404,43,A,1,813,'3B2E4B')
    if k==1:
        head=go('kéo thật nhanh',1.33,0,.33)
        d.box(508,969,913,449,P)
        xx=513-678*head
        if head<1:frog(d,xx,1089,1.66,0)
        if head>.38:
            ghost=sm(head,.38,1)*(1-sm(u,.57,.67))
            frog(d,512,1089,1.66,0,.26*ghost)
            for j in range(9):
                d.l(514-42*j,1135,492-42*j,1135,LEAF,5,ghost)
            d.arrow(202,1135,115,1135,LEAF,6,ghost)
        d.l(509,1165,509,1213,A,5)
        d.arrow(708,1278,293,1278,C,8,1,sm(t,3.1,4.55))
        if u>.62:
            for j in range(3):
                s=sm(u,.63+.09*j,.74+.09*j)
                frog(d,226+282*j,1077,1.14,0,s)
        tag('Chỉ trượt ngang' if head>.2 else 'Nhìn giữa tờ giấy')
    if k==2:
        start=tm('Lần này kéo',.72)
        which=round(mix(0,11,sm(t,.8,start-.9)))
        if t<start:
            viewer(d,which,852)
            d.tag('Gân lá ở giữa',510,1067,32,C)
            d.arrow(511,1037,511,969,A,5)
            strip(d,1245,which,134,.61,5)
        else:
            strip(d,985,11+(t-start)*2.23)
            d.arrow(833,1187,203,1187,C,9)
        tag('Mỗi ô một tư thế')
    if k==3:
        start=max(7.,d.end-7.1)
        if t>=start+4.86:
            delta=t-start-4.86
            drum(d,delta*6,0,tilt=.53)
            blur=sm(delta,.18,1.16)
            for h in range(11):
                x=(h-5)*53.0
                d.glow(511+x,917+.00072*x*x,159,79,'74D780',.47*blur)
            tag('Tranh trượt thành vệt')
        elif t>=start:
            clip(d.img,d.root/'build/clip_drum',t,start,start+4.86,credit='FA2010 · Amon Carter Museum',fps=25,fade=0)
            d.tag('Trống xoay trong bảo tàng',516,1446,38,A)
        else:
            q=go('cuộn dải',2.2,-.35,.31)
            if q<1:
                # Ép hai đầu dải vào một vòng cung.
                for j in range(-4,5):
                    xx=mix(512+208*j,512+354*sin(j*pi/6),q)
                    yy=951+q*185*(1-cos(j*pi/6))
                    scale=mix(1,.71,q)
                    if abs(j)>2 and q>.48:continue
                    d.rect(xx,yy,205*scale,254*scale,P)
                    frog(d,xx,yy+94*scale,scale,j%12)
            else:drum(d,sm(t,6,start)*2.4,0,tilt=.52)
            tag('Tranh quay vào trong')
    if k==4:
        strip(d,947,t*2.62,261,1.21)
        q=go('tấm bìa',.9,-.1,.08)
        for side in (-1,1):
            d.rect(509+side*(556-215*q),947,523,411,'583749')
            d.l(509+side*(295-215*q),741,509+side*(295-215*q),1152,V,6)
        d.tag('Cửa đứng yên',509,652,42,C)
        d.arrow(744,1231,287,1231,A,8)
        tag('Hình vẫn trôi trong cửa')
    if k==5:
        tall=go('kéo cao',1.7,0,.03)
        openq=go('một khe',1.14,-.3,.24)
        slow=go('Xoay chậm',2.55,0,.64)
        shutter=go('Thành bìa',1.02,0,.88)
        phase=-.38*(1-slow)+.44*shutter
        drum(d,phase,tall,y=1067,tilt=.41,gap=.155*openq)
        if u<.4:
            d.tag('12 tranh · 12 khe',513,636,42,C,openq)
            d.arrow(513,685,513,780,A,7,openq)
        elif slow<=.6:
            # Sơ đồ nhìn từ bên, mắt cao hơn khe và tranh.
            d.orbit(184,603,46,28,W,1,5)
            d.dot(208,607,14,C)
            d.rect(323,598,16,55,'DD9E71')
            d.rect(323,709,16,73,'DD9E71')
            d.l(741,613,741,756,V,12)
            d.l(212,607,739,731,C,5,.93)
            d.tag('khe',374,578,31,A)
            d.tag('tranh',821,681,32,P)
        if slow>.6:
            visible=sm(slow,.67,.86)*(1-sm(shutter,.03,.27))
            d.box(508,685,195,198,'212539',1,13)
            d.box(508,685,195,198,P,visible,13)
            frog(d,508,745,.81,0,visible)
            d.arrow(508,835,508,792,A,5,visible)
        tag('Thành trống' if openq<.5 else 'Khe đi ngang tầm mắt' if shutter<.19 else 'Bìa che hình')
    if k==6:
        phase=2+sm(t,1.5,3.8)+sm(t,7,9)+sm(t,11,13)
        drum(d,phase,1,y=1143,r=316,tilt=.24,gap=.175)
        passed=round(phase)
        miss=abs(phase-passed)
        viewer(d,passed,721,dark=sm(miss,.086,.16)*.91)
        d.tag('Ô '+str(passed+1),817,692,37,C)
        d.arrow(510,930,510,886,A,6,1-sm(miss,.056,.15))
        tag('Gân lá đứng yên')
    if k==7:
        thin=go('Hẹp quá',1,0,.19)
        fit=go('chỉnh vừa',1,-.3,.32)
        gap=.41-.39*thin+.11*fit
        fast=tm('Quay đều',.68)
        phase=mix(4,11,sm(t,0,fast))+max(0,t-fast)*13
        drum(d,phase,1,y=1145,r=329,tilt=.23,gap=gap,highlight=False)
        viewer(d,round(phase)%12,721,1-thin,.64*thin*(1-fit))
        tag('Khe rộng, vệt nhòe' if thin<.56 else 'Khe hẹp quá, hình tối' if fit<.54 else 'Một lần nhìn, một tư thế')
    if k==8:
        stop=tm('dừng cái trống',.31)
        unroll=go('nhấc dải tranh',1.05,.1,.39)
        phase=6+min(0,t-stop)*13
        end=go('chọn được',.75,0,.85)
        if unroll<1:
            drum(d,phase,1,y=1121+1000*unroll,r=326,tilt=.23,gap=.122,highlight=False)
            viewer(d,round(phase)%12,721+193*unroll)
        elif end<1:
            strip(d,986,6+max(0,t-stop-1)*1.44,213,1.06)
            d.arrow(805,1216,203,1216,C,7)
            d.l(185,1089,837,1089,'91DAC0',3,.63)
        else:
            frog(d,507,1181,2.18,round(13*min(t-d.end+.45,0))%12)
        if unroll==0 or unroll>=1:tag('Từng hình chỉ chạy ngang' if unroll>.6 and end<1 else 'Ếch nhảy ngay tại chỗ')
