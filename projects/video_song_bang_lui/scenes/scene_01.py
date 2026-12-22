from core.khung_doc import *
B='51fff0'
R='ff685d'
G='ffda85'
N='06192c'
def coin(d,green=False):
    d.oval('161124',4,8,37,36,.45)
    d.oval('2b777e/144266' if green else 'b5895f/674635',0,4,35,35)
    d.oval('c1ffea/00aeb6' if green else 'fff2b5/d39148',0,0,35,35)
    d.oval('0b797b/36efd0' if green else 'bf804b/ffdf92',0,0,30,30)
    d.oval('4cfade/168996' if green else 'ffd98d/df9f58',0,0,27,27)
    for j in range(12):
        a=pi*j/6
        d.oval('096175' if green else 'ac6e44',22*cos(a),22*sin(a),1.7,1.7)
    d.shape('edffff/96fdef' if green else 'ffefb7/bb763e',(0,-18),(6,-6),(18,0),(6,6),(0,18),(-6,6),(-18,0),(-6,-6))
def table(p):
    t,k=p.t,p.k
    move=sm(t,.54,2.48) if k==4 else sm(t,1.2,3) if k==9 else int(k==5)
    pen=830-80*(sm(t,.3,1.45) if k==5 else 0)
    bed(p,'15162a/5f4133/171227')
    with vector_layer(p.img) as d:
        for j in range(56):
            y=600+j*11
            d.line('e29565',1.7,(0,y),(490,y+14*cos(j*.4),740,y+6*sin(j),1080,y-6),a=.11)
        x=30+80*move
        d.rect('19182b',x+6,813,939,157,.65)
        d.rect('ede3ca/fff6e0/d6ccbf',x,804,944,157)
        for j in range(12):
            u=x+40+80*j
            d.rect('a39180',u,804,2,154)
            d.rect('9d7454',u,804,4,17)
        for j in range(10):
            off=0
            if k in (4,9) and j==9:off=sm(t,p.at,p.at+.79)
            if k==4 and j==8:off=sm(t,p.at+.9,p.at+1.85)
            if k==5 and j>=8:off=1
            if off==1:continue
            u=x+80*(j+1)
            stamp(d,coin,u,880-286*off,1+.4*off,a=1-off**4)
            if j==3:stamp(d,coin,u,880,a=sm(t,2.48,3.02) if k==3 else 1,args=(True,))
        for j in range(8):d.rect(R,828,740+j*33,4,18,.74 if k!=3 else sm(t,6,6.6))
        y=828-920*(1-sm(t,4.76,5.85)) if k==3 else 828
        d.rect('702f39/ff6658/9e2333',pen-18,y-194,36,145,k=1)
        d.rect('dde5ee/aabacf',pen-18,y-68,36,16,k=1)
        d.shape('fad898/c68453',(pen-18,y-52),(pen+18,y-52),(pen,y))
        d.shape('c2203e',(pen-6,y-16),(pen+6,y-16),(pen,y))
    if k in (4,5,9):
        arrow(p,350,1009,430,1009,B,move,sm(t,3.3,3.7) if k==5 else 1)
        if k==5:arrow(p,830,997,750,997,R,p.q)
        if k==5 or k==9:
            for j,(s,c,at) in enumerate(zip(('1','− 2' if k==5 else '− 1','= −1 ô' if k==5 else '= 0 ô'),(G,W,R),((8.49,9.76,11.55) if k==5 else (2,4.6,7.9)))):
                p.tag(s,(312,454,679)[j],1114,71,c,sm(t,at,at+.25))
    model(p,'Mô hình trên bàn',224)
def valley(d):
    d.oval('ffdf9c',771,713,175,175,.43,3)
    d.oval('ffdfae',771,713,62,62)
    for j in range(5):
        x=-45+j*246;y=571+122*abs(cos(j*2.1))
        d.shape('f2faf4/385775',(x-296,955),(x-78,y+66),(x,y),(x+164,y+221),(x+244,956))
        d.shape('779fc3/345374',(x,y),(x+12,y+82),(x-9,y+97),(x+50,y+139),(x-21,y+142),(x+135,945),(x+245,950))
    d.rect('14719b/102c53',0,976,1080,487)
    d.shape('634c54/141d31',(0,839),(357,981),(791,1146),(1080,1450),(0,1450))
    for i in range(10):
        x=i*79;y=842+i*31
        d.shape('a1908a/342f43',(x,y),(x+72,y+34),(x+74,y+57),(x-24,y+73))
def ice(p):
    k,t,u=p.k,p.t,p.u
    drift=sm(t,1.03,5.5) if k==2 else sm(t,7.9,13.2) if k==10 else sm(t,.42,12.64) if k==7 else sm(t,6.8,11.8) if k==6 else p.q
    front=795-151*(sm(t,4,7.7) if k==2 else sm(t,7.7,7.96) if k==8 else sm(t,7,11) if k==11 else 0)
    bed(p,'0a1834/86b7cf/0b1d38')
    with vector_layer(p.img) as d:
        stamp(d,valley,0,0)
        for j in range(6):
            h=694+26*j
            d.shape(('e4ffff','aae2ef','88c8de','4c99c2','347ca3','285e86')[j],(-30,h),(253,h-6,426,h+151,front,h+212),(front,1068-j*2),(641,1098),(-30,911))
        for j in range(16):
            x=(j*59+drift*153)%940
            if x+26>front:continue
            y=690+.154*x+.000164*x*x
            d.line('4389ad',3,(x,y),(x+12,y+22),(x+5,y+38),(x+25,y+45),a=.58)
        if k==8 and t>=p.at+.19:
            f=sm(t,p.at,p.at+3)
            x=front+200*f;y=889+48*f
            d.shape('ddfcff/4785b0',(x,y),(x+53,y-9),(x+111,y+14),(x+148,y+24),(x+136,1052),(x,1061))
        for j in range(48):
            x=717+(j*77+19*t)%393;y=989+142*((j*.381966)%1)
            if x>front:d.line('c5ffff',2,(x,y),(x+48,y+1),a=.46)
        if k==6:
            f=np.arange(158);dots(d,'ffffff',(f*67.78)%388,530+((f*36.29+t*48)%169),3.4)
    if k in (2,7,10,11):
        x=261+289*drift;y=690+.154*x+.000164*x*x
        if k in (7,10):
            p.l(261,659,261,766,W,6,.4)
            p.dot(261,659,14,B,.5)
        p.l(x,y-93,x,y+15,N,18)
        p.l(x,y-94,x,y+15,B,8)
        p.dot(x,y-93,22,N);p.dot(x,y-93,17,B)
        arrow(p,268,825,556,946,B,drift)
    if k!=6:
        p.l(front,870,front,1087,N,12)
        p.l(front,870,front,1087,R,7)
        if front<791:arrow(p,795,847,front,847,R)
    if k==6:arrow(p,112,817,583,993,B,sm(t,8.71,11.62))
    if k==10:p.tag('Mép cố định',781,799,36,R,p.q,276,N)
    if k==11:
        p.tag('Cọc  →',365,1076,45,B,1,230,N)
        p.tag('←  Mép',750,1137,45,R,1,246,N)
    veil(p,493,1234,strength=.95)
    model(p,'Mặt cắt mô phỏng',238,1119 if k!=11 else 626)
