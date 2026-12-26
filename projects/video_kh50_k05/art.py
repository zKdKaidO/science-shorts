"""Tuổi băng và tuổi khí. Đường thông có thể theo cả hai chiều."""
from core.minh_hoa import *
THEME=('62C6EF','08192D')
INK='ACE8FF'
ACCENTS={1:['trẻ hơn'],4:['hẹp lại'],5:['hai thời điểm'],7:['tuổi trung bình']}
SFX=[dict(khung=5,t_hh=3.02,am='click',muc=-34,ly_do='Lối ra cuối cùng khép lại')]
FROST='D1F2FF'
GAS='FFC55F'
ROSE='FF616B'
def bubble(d,x,y,r):
    d.dot(x,y,r,'1A5372',.91)
    d.dot(x,y,r,FROST,.92,2.5)
    d.dot(x-r*.39,y-r*.45,r*.23,W,.94)
    d.dot(x+r*.37,y+r*.49,r*.15,SKY,.77)
SKY='8BDDFA'
def core(d):
    t=d.t;k=d.k
    q=sm(t,0,2.7) if k==1 else 1
    x,y=509,mix(1094,968,q)
    d.glow(x,y,519,447,'4196C9',.32)
    d.rect(x,y,333,719,'79B8DC',.85)
    for j in range(15):d.l(x-150+j*21,y-345,x-150+j*21,y+347,FROST,20,.09+.31*(1+cos(j*.42)))
    for j in range(9):
        yy=y-341+82*j
        d.path([(x-162+18*i,yy+31*sin(pi*i/18)) for i in range(19)],'2E648F',2+j%5,.68)
    for z in (-1,1):
        cy=y+z*353
        for i in range(10):d.l(x-158*sqrt(1-(i/10)**2),cy+i*5,x+158*sqrt(1-(i/10)**2),cy+i*5,'609AC7' if z==1 else FROST,10)
        d.orbit(x,cy,165,46,FROST,1,5)
    for i in range(61):
        xx=x-139+(39.6*i+5*sin(t*.46+i))%277
        yy=y-293+(i*i*7.89)%621
        if hypot(xx-x-21,yy-y)>37:bubble(d,xx,yy,i%6+3)
    bubble(d,x+21,y,18)
    a=sm(t,2.66,4.12) if k==1 else sm(t,0,1.6)
    d.dot(x+21,y,37+3*sin(t*3),GAS,a,6)
    for j,(X,Y,s,c) in enumerate(((245,773,'Băng',FROST),(786,1110,'Khí',GAS))):
        v=sm(t,5.83+j*2.28,6.63+j*2.28) if k==1 else sm(t,2.48+2.36*j,3.35+2.36*j)
        d.l(X,Y,x+(-86 if j==0 else 47),y-114+j*143,c,5,v)
        d.box(X,Y,259,127,c,v,14)
        d.dot(X-92,Y,7,D,v)
        d.tag(s,X+16,Y,49,D,v)
        if k==8:d.tag(('Tuyết rơi','Khí bị giữ')[j],X,Y+109,38,c,v,bg='0B243B')
    if k==1:d.tag('Khí trẻ hơn',503,1453,49,GAS,sm(t,12.8,14.1))
    if k==8:
        h=sm(t,8.28,9.82)
        d.rect(540,982,1120,942,'08192D',h)
        d.photo('halfandhalf','USGS',x=518,y=950,w=811,h=557,a=h,zoom=.015)
        d.tag('Bọt khí',299,1301,43,W,h)
        d.tag('Tinh thể băng',718,1301,40,SKY,h)
def channel(d):
    t,k=d.t,d.k
    z=0 if k<4 else sm(t,2,13) if k==4 else 1
    closing=sm(t,.05,3.5) if k==5 else 0
    d.box(528,994,815,772,'214661',1,37)
    d.box(528,992,793,748,'0B263E',1,29)
    d.l(171,641,888,641,SKY,3,.65)
    step=mix(133,104,z)
    for j in range(2):
        for i in range(6):
            v=1-sm(t,.1+i*.11+j*2.15,1.63+i*.11+j*2.15) if k==4 else 0
            if k<4:continue
            y=max(650,(1297-step*3)-112-j*102-115*v)
            d.ball(221+i*122+(j%2)*15,y,54,'BADAF3',1-v)
    for j in range(4):
        for i in range(6):
            X=218+i*121+20*(j%2)
            Y=1297-step*j
            if k==2:Y-=mix(246,0,sm(t,1.42+.31*i+.52*j,3.6+.31*i+.52*j))
            d.ball(X,Y,48+z*7+closing*15,FROST)
            if k>=4 and j==2 and i==2:
                v=sm(t,2.6,3.8) if k==4 else 1
                d.dot(X,Y,21,ROSE,v)
                d.dot(X,Y,23,W,v,3)
    paths=[(402,1274),(416,1231),(387,1168),(408,1104),(398,1036),(408,972),(389,900),(393,735),(399,626)]
    if k>=4:
        paths=[(416,1297),(407,1244),(399,1194),(405,1140),(397,1090),(412,1038),(416,985),(405,930),(400,877),(405,771),(410,625)]
    if k==2:
        for j in range(4):
            for i in range(5):
                a=sm(t,7+i*.34,9.12+i*.41)
                d.dot(279+i*121+j%2*20+4*sin(t*2+j+i),1297-j*step+6*cos(t+j),9,GAS,a)
        d.tag('Không khí',530,1442,43,GAS,sm(t,8.5,9.7))
    if k in (3,4):
        pts=paths
        if k==3:
            count=max(1,round(sm(t,.41,7.5)*(len(pts)-1)))
            pts=pts[:count+1]
        d.flow(pts,GAS,7,8-3*z,.23)
        d.flow([(x+242,y) for x,y in reversed(paths)],C,9,8-3*z,.21,(sm(t,7.63,9.9) if k==3 else 1))
        d.tag('Khí đi ra',336,1447,37,GAS)
        d.tag('Khí đi vào',711,1447,37,C,sm(t,7.63,9.9) if k==3 else 1)
    if k==5:
        d.flow(paths,GAS,9,5,.28,1-closing)
        for j,(x,y) in enumerate(((398,1144),(651,1138),(765,1042),(280,1246))):
            q=sm(t,j*.54,.88+j*.54)
            d.glow(x,y,32,32,GAS,.5*q)
            d.dot(x,y,17,'183A50',q)
            d.dot(x,y,12,GAS,q)
            d.dot(x-3,y-4,4,W,q)
        d.tag('Tuyết rơi',315,1454,38,ROSE,sm(t,5,6))
        d.tag('Khí bị giữ lại',726,1454,37,GAS,sm(t,8.2,9.1))

def chamber(d):
    t=d.t
    z=sm(t,1.7,4.85)
    d.box(351,996,452,559,'6290B0',1,48)
    d.box(352,995,422,526,'0C2639',1,41)
    d.box(353,1143,357,61,M)
    d.box(350,777,114,243+z*251,'718EA9')
    d.box(353,836+z*177,351,68,'AAC1DE')
    for i in range(8):
        y=1065-(i//4)*106+z*(31+74*(i//4))
        x=227+i%4*84
        d.rect(x,y,78,85-53*z,SKY,1,.11*sin(i)+z*.13)
        bubble(d,x,y,13-z*9)
    d.path([(569,972),(749,972),(749,1057)],'739BB3',57)
    d.path([(569,972),(749,972),(749,1057)],'182C36',40)
    for j in range(6):
        s=sm(t,3.8+j*.32,6.08+j*.45)
        d.dot(*along([(192+j*46,1067),(156,956),(167,821),(545,814),(546,972),(749,972),(749,1108)],s),8,GAS,s*(1-sm(s,.94,.999)))
    d.box(768,1174,320,207,'47839B')
    d.box(768,1174,299,183,D)
    for i,h in enumerate((97,47,103,68,77,26,59)):
        a=sm(t,5.4+i*.28,6.4+i*.28)
        if a:d.l(657+i*37,1229,657+i*37,1229-a*h,C,16)
    d.tag('Mẫu băng',360,1349,39,FROST)
    d.tag('Máy đo',770,1349,39,SKY)
    h=sm(t,8,9)
    for j in (-1,0,1):d.ball(760+j*73,752,50 if j else 43,'F97B5F' if j else '8F9DB1',h)
    d.tag('CO₂',766,870,47,GAS,h)
def years(d):
    t=d.t
    d.tag('Xưa',177,1380,41,M)
    d.tag('Nay',862,1380,41,M)
    d.arrow(156,1318,913,1318,M,6)
    for i,(cap,c) in enumerate([('Tuyết rơi',FROST),('Khí được giữ lại',GAS)]):
        y=861+285*i
        d.l(151,y,889,y,c,7,.62)
        d.tag(cap,482,y-150,47,c)
        x=285+i*313*sm(t,2.3,5.8)
        d.dot(x,y,17,c)
        d.l(x,y-47,x,y+47,c,7)
        if i:
            for j in range(-9,10):
                a=sm(t,6.3+.21*abs(j),7.5+.21*abs(j))
                h=95*exp(-.03*j*j)*a
                if h>1:d.l(x+27*j,y,x+27*j,y-h,c,11,.83)
            d.l(x,y-105,x,y+47,W,4,sm(t,12.33,14.12))
            d.tag('Tuổi trung bình',x,y+106,38,W,sm(t,12.33,14.12))
    d.l(285,857,285,1216,W,3,.44)
def draw(d):
    if d.k in (1,8):core(d)
    elif d.k<6:channel(d)
    elif d.k==6:chamber(d)
    else:years(d)
