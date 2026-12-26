"""Two paths to a white surface on a bar of chocolate."""
from math import *
from core.visual import vector_layer, stamp
from core.minh_hoa import sm,mix,A,C,R,G,B,W
THEME=('FFC892','241A2C')
ACCENTS={1:['phấn trắng'],2:['bề mặt'],3:['đọng nước'],4:['Đường'],5:['bơ ca cao'],6:['tinh thể'],7:['nhiều hướng'],8:['gói kín']}
def plain(v):
    v.rect('2C120D/1C0F14',-151,-221,309,459)
    v.rect('733B28/371D21',-150,-220,300,441)
    for x in (-145,3):
        for j in range(3):
            y=-213+j*145
            v.rect('995638/723725/461B14',x,y,141,139)
            v.shape('C5865E',(x,y),(x+138,y),(x+118,y+17),(x+18,y+17))
            v.shape('8A4838',(x,y),(x+17,y+18),(x+17,y+117),(x,y+136))
            v.shape('54251D',(x+141,y),(x+141,y+139),(x+121,y+118),(x+121,y+17))
            v.rect('9B5130/69332D',x+18,y+17,104,104)
            v.line('AA6A4A',4,(x+33,y+100),(x+102,y+30),a=.34)
def cover(v,hot):
    v.rect('FFD27B/E97F49/A3403F' if hot else 'BFEAFF/557EC8/413589',-164,-244,328,490)
    for j in (-1,1):
        v.rect('E9E1D9/A7BBC0/FFFFF6',-166,238*j-20,332,41)
        for x in range(-154,165,23):v.line('8498A1',3,(x,238*j-17),(x,238*j+17))
    v.oval('FDE4AE',0,0,96,114)
    v.oval('612C24',0,0,84,103)
    v.oval('BF8561',0,0,48,65)
    v.line('632F1D',7,(-15,-66),(30,-24,-26,16,17,66))
def bloom(v):
    v.rect('F4E2CE/E3DCD1',-149,-215,298,432,a=.33)
    for j in range(72):
        x=235*((j*.754877666)%1)-119;y=340*((j*.569840296)%1)-170
        v.oval('FFF2EB',x,y,11+j%18,7+j%29,.099)
        v.oval('FCF6E4',x+3,y-8,2+j%3,2+j%2,.22)
def ice(v):
    v.shape('90E0FD/5B85C3',(-135,-240),(133,-240),(107,167),(-108,167),a=.4)
    v.oval('C4F1FF',0,-240,134,28,a=.83)
    v.oval('31526C',0,-240,122,21)
    v.line('E5F6FF',7,(-134,-240),(-108,164),(-94,185,96,185,108,164),(134,-240))
    for j in range(6):
        with v.group(43*sin(j*7),117-j*60,r=sin(j*3)*.45):
            v.rect('F6FEFF/56C5FA',-51,-51,102,102,a=.61)
            v.line('AEE4FF',6,(-52,52),(-52,-51),(51,-51))
    v.line('FFFFFF',12,(-99,-160),(-78,117),a=.62)
def drop(v):
    v.oval('7BF2FF/0286C0/E4FBFF',0,0,14,20,.85)
    v.oval('FFFFFF',-5,-8,4,7,.91)
def bar(v,x,y,s=1,hot=True,wrapped=0,white=0):
    with v.group(x,y,s=s):
        stamp(v,plain,0,0)
        if white>0: stamp(v,bloom,0,0,a=white)
        if wrapped>0:stamp(v,cover,0,152*(1-wrapped),a=wrapped,args=(hot,))
def frost(d,x,y,f):
    for j in range(6):
        b=tau*j/6
        d.l(x,y,x+62*cos(b),y+62*sin(b),C,8,f)
        for z in (-1,1):d.l(x+39*cos(b),y+39*sin(b),x+58*cos(b+z*.29),y+58*sin(b+z*.29),C,6,f)
def heat(d,x,y,f):
    for j in (-1,0,1):
        d.path([(x+44*j+9*sin(i*.54+d.t*3),y+49-i*5) for i in range(23)],R,8,f)
def draw(d):
    k,u,t=d.k,d.u,d.t
    if k==1:
        with vector_layer(d.img) as v:
            for j,x in enumerate((298,782)):bar(v,x,1059,1.28,bool(j),1-sm(u,0,.21),1)
        heat(d,782,670,sm(u,.23,.34)); frost(d,298,669,sm(t,d.at-.45,d.at+.6))
        d.tag('Từng nóng chảy',782,1436,42,R,sm(u,.25,.4),425)
        d.tag('Giữ lạnh',298,1436,42,C,sm(u,.45,.61))
    if k==2:
        split=sm(u,.12,.31)
        z=sm(u,.31,.48)*(1-sm(u,.86,.98))
        for j in (0,1):
            X=301+474*j
            y=992-138*z
            with vector_layer(d.img) as v:bar(v,X,y,1.13-.27*z,white=j)
            d.box(X,1268-217*z,353,67,'613120',split,9)
            d.box(X,1236-217*z,355,10,'F5D9C6' if j else 'B97042',split,4)
        d.tag('Lớp bên ngoài',540,650,39,A,split*(1-z))
        d.arrow(955,1133-187*z,905,1224-217*z,A,6,split)
        d.photo('goc/Hersheys_Bar_with_Chocolate_Bloom','Jelene Morris · CC BY 2.0',540,1304,482,406,z,0)
    if k==3:
        with vector_layer(d.img) as v:
            bar(v,294,1052,1.26,False,1-sm(u,.1,.25),0)
            stamp(v,ice,771,1105,1.33)
            for j in range(28):
                x=sin(8.74*j)*121
                y=175*sin(6.718*j)+1058
                q=sm(t,d.at-2.3+.061*j,d.at+.061*j)
                w=sm(u,.55+.006*j,.71+.006*j)
                stamp(v,drop,771+x,y+73*q,.77+.32*sin(j),a=q)
                stamp(v,drop,294+x,y+37*w,.61+.19*sin(j),a=w)
        d.tag('Ngưng tụ',540,1456,45,C,sm(u,.32,.57))
    if k==4:
        wet=sm(u,.09,.25);dry=sm(u,.40,.64);crystal=sm(u,.48,.71);z=sm(u,.72,.86)
        d.dot(540,1027,398,'9A7583',1-z)
        d.dot(540,1027,377,'211327',1-z)
        d.dot(540,1027,317,'3D283D',1-z,6)
        with vector_layer(d.img) as v:
            v.oval('8DEBF8/308AFF',540,735+285*wet,51+204*wet,86+118*wet,.65*(1-dry))
            v.oval('FFFFFF',500-94*wet,688+234*wet,24+37*wet,15,.64*(1-dry))
        for j in range(34):
            x=540+191*sin(j*2.4)*sqrt(j/34)
            y=1024+152*cos(j*2.4)*sqrt(j/34)
            d.rect(x,y,29,29,'FFF5DF',(1-z)*(1-sm(u,.2,.36)),j)
            for m in (-1,1):d.rect(x+13*m,y+14*cos(j*m),13+j%5,15,'FCF4DE',crystal*(1-z),j*m)
        if z>.01:
            with vector_layer(d.img) as v:
                stamp(v,plain,540,1027,1.46,a=z)
                stamp(v,bloom,540,1027,1.46,a=z)
        d.tag('Tinh thể đường',540,1464,41,W,crystal)
    if k==5:
        z=sm(u,.29,.54)
        with vector_layer(d.img) as v:bar(v,540,1032-259*z,1.36-.80*z,True,1-sm(u,.02,.21))
        d.tag('Bơ ca cao',540,978,44,A,sm(u,.50,.57))
        for m in (-1,1):
            for j in range(20):
                x=540+m*229+(j%5-2)*71
                y=1257+(j//5-1.5)*78
                q=sm(u,.61,.83)
                d.ball(x+(1-q)*16*cos(t+j)+int(m==1)*q*(j//5%2)*34,y+(1-q)*24*sin(t*2+j),33,'FEE6AC',z)
    if k==6:
        stagger=sm(u,.19,.34)
        melt=sm(u,.81,.96)
        d.box(540,1021,883,628,'D6A26D',1-melt,55)
        d.box(540,1021,849,594,'542919',1,41)
        for j in range(24):
            X=540+(j%6-2.5)*130+((j//6)%2-.5)*63*stagger
            Y=1024+(j//6-1.5)*(138-22*stagger)
            x=X+61*melt*cos(t*1.5+j); y=Y+117*melt*sin(t+1.7*j)
            z=sm(u,.33,.55)
            d.dot(x,y,62,'EA7852',1-z)
            d.dot(x,y,53,'FED897',1-z)
            d.dot(x,y,16,'2A1623',1-z)
            d.ball(x,y,61,'FFE7AA',z)
        heat(d,540,622,melt)
        d.tag('Cùng vật liệu • khác cách xếp',540,1456,41,A,sm(u,.22,.38)*(1-melt))
    if k==7:
        top=sm(u,.03,.29);p=sm(u,.24,.39);r=sm(u,.31,.49);z=sm(u,.56,.71)
        d.box(540,1174,852,363,'8A452F',1-z,36)
        d.box(540,1183,851,335,'542B21',1-z,28)
        for j in range(21):
            X=163+j*37;Y=mix(1170+109*sin(j*9.4+t),1001-18*cos(j*8.4),top)
            d.ball(X,Y,20,'FDDEB0',1-z)
            d.rect(X,Y,28,28,W,p*(1-z),j)
        d.arrow(220,629,533,963,'FFDC81',10,p*(1-z))
        for j in range(-2,3):d.arrow(540,955,540+185*j,681+47*abs(j),W,7,r*(1-z))
        if z>.01:
            with vector_layer(d.img) as v:
                for x in [300,780]:
                    stamp(v,plain,x,1041,1.16,a=z)
                    stamp(v,bloom,x,1041,1.16,a=z)
                stamp(v,drop,300,682,3.15,a=z)
            heat(d,780,681,z)
            d.tag('Đường',300,1401,47,C,z);d.tag('Chất béo',780,1401,47,A,z)
    if k==8:
        z=sm(u,.68,.79); opened=sm(u,.32,.50)
        with vector_layer(d.img) as v:
            bar(v,540-246*z,1041,1.28,False,1-opened)
            if z>0:
                stamp(v,plain,786,1041,1.28,a=z);stamp(v,bloom,786,1041,1.28,a=z)
        d.l(333-246*z,661,742-246*z,661,'BED9E3',23,1)
        d.l(333-246*z,661,351-246*z+359*sm(u,.08,.34),661,C,17,1)
        d.tag('Nhiệt độ phòng',540-246*z,579,37,C)
        heat(d,786,660,z)
        d.tag('Đợi rồi mới mở',294,1423,40,C,z)
        d.tag('Tránh nóng',786,1423,40,A,z)
