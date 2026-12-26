"""Khe sáng, cách tử đĩa phản xạ và hai phổ định tính."""
from core.minh_hoa import *
from colorsys import hsv_to_rgb
THEME=('70B6FF','111428')
V='B196FF'
def color(f):
    return ''.join('%02X'%round(255*v) for v in hsv_to_rgb(.757*(1-max(0,min(1,f))),.84,1))
def bulb(d,x,y,led=False,a=1):
    d.glow(x,y,170,170,W,.43*a)
    d.dot(x,y,45,'FFFCEB',a)
    if led:
        d.rect(x,y+18,85,12,'7A94AF',a)
        d.poly([(x-43,y+23),(x+43,y+23),(x+21,y+59),(x-21,y+59)],'96AACC',a)
    else:
        d.poly([(x-39,y+21),(x+39,y+21),(x+21,y+59),(x-21,y+59)],'FFFCEB',a)
        d.path([(x-13,y+48),(x-21,y+2),(x-10,y+10),(x,y),(x+10,y+10),(x+21,y+2),(x+13,y+48)],'D58D42',4,a)
    for j in range(3):d.box(x,y+61+j*9,44-j*3,7,'8794AC',a,2)
def band(d,x,y,w,h,led=0,blur=0,a=1):
    d.box(x,y,w+20,h+20,'040A19',a)
    for j in range(90):
        f=(j+.5)/90
        intensity=mix(.24+.76*sin(1.71*f)**.84,.98*exp(-((f-.197)/.058)**2)+.77*exp(-((f-.618)/.23)**2),led)
        d.rect(x+w*(f-.5),y,w/90+1,h,color(f),a*min(1,intensity))
    if blur>0:
        for j in range(7):
            d.glow(x+w*(j-3)/7,y,w*.35,h*1.25,color(j/6),blur*.57*a)
        d.rect(x,y,w,h,W,blur*.27*a)
def disk(d,x,y,r,tilt=.5):
    d.glow(x,y,r*2.25,r*1.5,B,.23)
    for j in range(96):
        a,b=tau*j/96,tau*(j+1.15)/96
        q=.5+.5*sin(a*3+tilt)
        pix=lambda t,s:(x+s*r*cos(t),y+s*r*.62*sin(t))
        d.poly([pix(a,.23),pix(a,1),pix(b,1),pix(b,.23)],color(q),.57+.4*cos(a*4+tilt))
    d.orbit(x,y,r,.62*r,W,.75,4)
    for j in (1,.74,.56):d.orbit(x,y,r*.22*j,r*.135*j,W,.65,3)
def draw(d):
    t,u,k=d.t,d.u,d.k
    def go(s,w=1,z=0,f=.5):
        v=d.when(s)
        if v==None:v=d.end*f
        return sm(t,v+z,v+z+w)
    if k==1:
        q=go('nhưng thứ',.85,0,.3)
        if q<1:d.photo('discs','Silver Spoon · CC BY 3.0',508,961,888,612,1-q,0)
        if q>0:
            bulb(d,340,690,False,q);bulb(d,668,690,True,q)
            for x in [340,668]:d.l(x,806,509,1040,W,7,.59*q)
            disk(d,509,1060,302,t*.91)
            d.tag('Hai ánh trắng có giống nhau?',511,1372,43,A,q)
    if k==2:
        bulb(d,304,674);bulb(d,749,674,True,1-go('Tắt một bóng',.5,.2,.05))
        q=go('cổ tay',.86,0,.54)
        disk(d,503,1034,352,.6+3*q+.18*sin(t*1.3))
        window=go('hình cửa sổ',.6,-.2,.16)
        for j in range(2):
            for h in range(2):d.rect(309+54*j+106*q,954+h*60,49,54,'E6F9FF',window*.75)
        d.glow(593-q*210,1072,245,161,W,window*.88)
        d.l(652,1172,702,1105,D,92,window*.8)
        for j in range(4):d.l(665+j*22,1117,646+j*24,1010+6*abs(j-2),D,19,window*.8)
        if q>0:bulb(d,749,674,True,q)
        d.tag('Phản chiếu ngoài ý muốn' if not q else 'Đổi góc, dải màu cũng dời',507,1362,42,A)
    if k in (3,4,7,8):
        close=go('Đóng nắp',.86,-.38,.66) if k==3 else 1
        narrow=0 if k==3 else go('hai mép bìa',2.2,0,.46) if k==4 else 1
        swap=go('Ở nhiều bóng',.8,-.92,.68) if k==7 else 0
        gap=169-157*narrow
        if k==8:
            bulb(d,293,663)
            bulb(d,722,663,True)
            d.tag('Sợi đốt',293,807,38,A,1-go('Đặt hai đoạn'))
            d.tag('Điốt trắng',722,807,38,C,1-go('Đặt hai đoạn'))
            q=go('Đặt hai đoạn',1.2,0,.22)
            for i in range(2):
                d.tag(['Sợi đốt','Điốt trắng'][i],509,927+i*201,35,W,q)
                band(d,509,1008+i*201,740,87,i,a=q)
            d.tag('Cùng trắng, khác dải màu',508,1404,42,A,go('Nhưng chiếc đĩa',.5,0,.69))
            return
        ready=go('cố định',.7,-.15,.13) if k==3 else 1
        eye=go('cửa nhỏ',.4,0,.48) if k==3 else 1
        bulb(d,373-212*swap,623,False,1-swap*.82)
        if k==7:
            bulb(d,553-180*swap,623,True,.16+.84*swap)
            d.tag('Điốt trắng' if swap>.5 else 'Sợi đốt',748,626,35,A,1,247,'203250')
        d.box(459,998,621,379,'473041',1,10)
        d.rect(459,993,583,352,'080F21')
        d.rect(749,925,55,119,'0C1221',eye)
        h=802-(1-close)*78
        a,b=373-gap*.5,373+gap*.5
        for l,r in [(134,a),(b,787)]:
            d.rect((l+r)*.5,h,r-l,24,'B27D52')
            d.rect((l+r)*.5,h-10,r-l,4,'FFD499')
        if k==4:
            for x,dr in ((a,1),(b,-1)):d.arrow(x-90*dr,767,x-12*dr,767,A,6,1-narrow)
        # Vách tối, mặt cắt đĩa và cửa nhỏ bên hông.
        d.l(266,1016,580,1140,'8396B2',19,ready)
        d.l(266,1006,580,1130,W,5,ready)
        d.tag('đĩa',229,1127,30,W,ready)
        d.box(876,927,99,101,'52667E',eye,10)
        d.rect(813,927,37,76,'758FAD',eye)
        d.rect(790,927,12,98,W,eye)
        d.tag('máy quay',852,1045,28,C,eye)
        light=(go('cho ánh đèn',.65,0,.35) if k==3 else 1)
        for j in range(-2,3):
            px=373+gap*j*.202
            py=1006+(px-266)*124/314
            d.l(373,711,px,h,W,4,light*.56)
            d.l(px,h,px,py,W,4,light*.62)
            for m in range(9):
                d.l(px,py,787,893+8*m+j*5*(1-narrow),color(m/8),3,light*(.72 if j==0 else .22))
        band(d,505,1294,720,78,swap,1-narrow,light)
        note={3:'Ô rộng làm nhòe các màu',4:'Khe hẹp cho dải rõ hơn',7:'Cùng góc, cùng một khe'}[k]
        d.tag(note,508,1421,40,A,close*(narrow if k==4 else 1))
    if k==5:
        stage=go('Phóng vào',1.5,0,.1)
        if stage<1:disk(d,511,996,345+stage*148,t*.54)
        d.box(503,989,851,628,'172A43',stage,25)
        for j in range(13):
            x=147+j*59
            d.box(x,1138,20,245,'405576',stage,6)
            d.l(x-6,1018,x-6,1250,'9BCCEF',3,stage)
        q=go('Ánh sáng',1.7,-.2,.57)
        for x,c in [(442,A),(501,C)]:
            d.arrow(x-85,725,x,1017,c,6,stage,q)
            d.l(x,1017,mix(x,831,q),mix(1017,765,q),c,6,q)
        d.dot(831,765,22,W,q);d.dot(831,765,13,D,q)
        d.tag('Hai rãnh kề nhau',510,1359,41,A,stage)
    if k==6:
        cancel=go('Đổi hướng',1,0,.4)
        split=go('ánh đỏ',1,-.25,.7)
        d.tag('Đỉnh gặp đỉnh' if cancel<.5 else 'Lệch nhịp' if split<.5 else 'Hai khoảng đỉnh khác nhau',507,634,42,A)
        for j in range(3):
            y=781+187*j
            d.l(139,y,876,y,M,2,.43)
            def wave(x):
                z=(x-139)*tau/138-t*4
                if j==0:return 48*sin(z)
                if j==1:return 48*sin(z+cancel*pi)
                return 37*(sin(z)+sin(z+cancel*pi))
            if split<1:d.path([(x,y+wave(x)) for x in range(139,877,4)],[C,C,A][j],6,1-split)
            if split and j<2:
                length=(201,134)[j]
                d.path([(x,y-45*cos((x-259)*tau/length)) for x in range(139,877,4)],(R,B)[j],7,split)
                for x in [259,259+length]:d.dot(x,y-45,9,W,split)
                d.l(259,y-45,259+length,y-45,W,4,split)
        d.tag('Cộng hai sóng',507,1306,41,A,1-split)
        d.l(289,1356,707,1356,W,8,split)
        for x,c in [(394,B),(679,R)]:d.arrow(475,1349,x,1131,c,8,split)
