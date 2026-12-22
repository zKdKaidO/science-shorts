from core.khung_doc import *
A='76efe2'
R='ff7057'
Y='ffcf71'
D='051a34'
def calendar(p):
    t=p.t
    end=p.k==11
    f=sm(t,7,8.62) if not end else 1
    for j,y in enumerate((758,1017)):
        x=165
        d=sm(t,.2+j*1.27,2.17+j*1.35) if not end else sm(t,7.42,9.46)
        for b in range(7):
            m=(1+b+5*j)%12+1
            z=x+117*b
            if b<6:p.l(z,y,z+117,y,'466586',9)
            if b==6 or b==0:p.glow(z,y,184,228,Y,.41*d)
            p.box(z,y,92,113,'204468',1,16)
            p.rect(z,y-44,88,14,Y if b in (0,6) else '738ba7')
            if m in (3,4,5):
                p.box(z,y,92,113,A,.89*f,16)
            p.tag(str(m),z,y+4,46,D if m in (3,4,5) and f>.6 else W)
        arrow(p,x,y+88,867,y+88,Y,d)
        p.tag('6 tháng',506,y+88,35,Y,d,231,D)
    p.tag('Mùa xuân  ·  Bắc bán cầu',398,629,39,A,f,572,D)
    if end:
        p.tag('Phát hành',183,1158,31,Y,sm(t,6.67,7.46))
        p.tag('Dự báo cho',846,1158,31,Y,sm(t,8.16,9.07))
        p.tag('Năm sau',865,911,30,Y)
    else:p.tag('Tháng 1 năm sau',814,1154,28,Y)
@lru_cache(1)
def mapimg(root):
    with np.load(root/'assets/oisst.npz') as data:z=data['anom'][::-1].astype(float)/100
    colors=np.array([[37,62,153],[46,151,199],[164,209,227],[246,247,220],[252,175,112],[243,93,44],[160,22,58]])
    rgb=np.stack([np.interp(z,np.arange(-3,4),a) for a in colors.T],2)
    rgb[z==-9.99]=(30,49,68)
    return Image.fromarray(rgb.astype('uint8')).convert('RGBA')
def atlas(p):
    blit(p.img,mapimg(p.root),540,848,1,1.347)
    for i in range(29):p.l(i*38,848,i*38+23,848,D,3,.89)
    p.tag('Xích đạo',205,850,29,W,1,176,D)
    p.tag('NOAA  ·  15/12/2023',329,639,33,W,1,452,D)
    p.tag('Châu Á',171,733,32,W,1,200,D);p.tag('Châu Mỹ',840,733,32,W,1,273,D)
    if p.k==2:
        p.tag('Ấm hơn',681,939,37,W,sm(p.t,3.22,4.5),236,D)
        arrow(p,654,913,659,859,Y,sm(p.t,3.4,4.64))
    with vector_layer(p.img) as d:d.rect('2552a8/fffadc/e63728',239,1102,532,19,k=1)
    for x,s in ((173,'−3'),(506,'0'),(868,'+3 °C')):p.tag(s,x,1112,29,W,1,134,D)
    p.tag('Nhiệt độ mặt biển so với 1971–2000',509,1164,32,W)
def ocean(p,weather=True):
    t,k=p.t,p.k
    g=sm(t,7.02,8.6) if k==4 else sm(t,1.3,5.51) if k==5 else .11
    warm=sm(t,8.09,11.27) if k==4 else g
    x=285+319*warm
    with vector_layer(p.img) as d:
        d.rect('06132e/4979a4/74bbc8',0,456,1080,439)
        d.rect('07889d/104478/071630',0,892,1080,441)
        d.oval('f47742/ca2756',x,948,289+68*warm,48,.91)
        d.oval('ffc95d',x,936,246,21,.92)
        d.shape('95b58a/374863',(0,772),(68,827),(101,870),(127,979),(150,1218),(0,1218))
        d.shape('e0bd88/544862',(1080,756),(975,819),(952,882),(913,1054),(895,1219),(1080,1219))
        for j in range(17):d.oval('bce3eb',60+j*61,888+4*sin(t+j),33,6)
        if weather:
            for j in range(8):
                u=(t*.92+j*.41)%1
                d.rect('b9f5ff',x-95+26*j,759+128*u,3,14,.75)
            for a,b,r in [(-95,8,44),(-35,-2,59),(21,-29,69),(82,9,48)]:
                d.oval('fcfcf5/87adc9',x+a,746+b+4*sin(t+a),r,r*.78)
    veil(p,599,1117,strength=.97)
    p.tag('Châu Á',191,1097,34,W,1,235,D);p.tag('Châu Mỹ',848,1097,34,W,1,243,D)
    if weather:
        for j in range(3):
            sx=334+j*257
            arrow(p,sx,628,sx-202+134*g,628,A,w=8)
        if k==5:
            arrow(p,x,892,x,781,T,sm(t,.36,1.75))
            arrow(p,x+55,708,x+141,643,Y,p.q)
        p.tag('Nước ấm',x,953,37,W,1,249,'782942')
        if k==7:
            for j in range(4):p.flow([(851,711+34*j),(512+75*sin(t*4+j),714+34*j)],W,4,5,.51)
    else:
        with vector_layer(p.img) as d:
            d.rect('d4def0',510,643,10,496)
            d.rect('57464b',467,715,96,18)
            d.oval('ffec68/e99922',515,884,87,34)
            for j in range(3):
                d.oval('affeef',515,956+74*j,12,12)
        if k==10:
            for j in range(3):p.dot(515,956+j*74,20,Y,1,4)
            p.tag('Đo ở nhiều độ sâu',721,1003,32,W,1,313,D)
    model(p,'Mặt cắt minh họa',218,1149)
T='ffeca4'
def chart(p):
    t,k=p.t,p.k
    phase=sm(t,1,9.52) if k==6 else sm(t,.11,5.8) if k==9 else .18 if k==8 else 1
    span=791
    with vector_layer(p.img) as d:
        for j in range(7):
            x=138+j*span/6;d.line('42567b',2,(x,689),(x,1082),a=.51)
        d.line('9bb2cf',3,(138,880),(928,880))
        if k==6:d.rect(A,512,677,287,402,.11+.12*sm(t,8,10))
        for j in range(10):
            r=np.linspace(0,phase,102)
            x=138+r*span
            if k==6:
                a=.15+.017*j
                y=900-(94+j*7)*np.exp(-((r-a)*4.9)**2)+24*np.sin(j*2+r*12)+68*r*r*cos(j)
            else:y=898+3*(j-5)-(j-4.5)*37*(r**1.43)+7*np.sin(17*r+j)+26*r*np.cos(9*r+j)
            fade=1-.84*sm(t,11.77,13.74) if k==10 and (j<3 or j>7) else 1
            d.line(('7dcaf8' if j<3 else 'ff9267' if j>6 else 'ffe29b'),5,*zip(x,y),a=fade)
            d.oval(W,x[-1],y[-1],6,6,fade)
    if k==6:
        p.tag('Cuối năm',301,1125,38,Y);p.tag('Tháng 3–5',666,1125,37,A)
        model(p,'Minh họa nhiều năm',247)
    else:
        model(p,'Mô phỏng  ·  10 lần chạy',295)
        if k==8:
            x=660
            arrow(p,301,878,456,821,Y,sm(t,.54,1.6))
            p.box(x,838,356,283,'183659')
            p.tag('Phóng đại',x,732,32,A)
            for j in range(10):
                r=np.linspace(0,.18*max(.01,sm(t,0,2.46) if t<5 else sm(t,8.87,10.13)),58)
                y=869+3.04*(3*(j-5)-(j-4.5)*37*(r**1.43)+7*np.sin(17*r+j)+26*r*np.cos(9*r+j))
                p.path(list(zip(516+1523*r,y)),('7dcaf8' if j<3 else 'ff9267' if j>6 else 'ffe29b'),3)

        p.tag('Ban đầu',204,1132,34,W);p.tag('Sau vài tháng',796,1132,35,W)
        if k==9:
            p.tag('Trung tính',700,882,29,W,sm(t,2.23,2.8)*(1-sm(t,6,7)),224,D)
            a=sm(t,5.61,6.58)
            arrow(p,895,881,895,713,W,a);arrow(p,895,881,895,1059,W,a)
