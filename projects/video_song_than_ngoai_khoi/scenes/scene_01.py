from core.khung_doc import *
Y='ffcc78'
B='6bf2eb'
C='082139'
def ship(d):
    for i in range(7):
        x=-100+i*45
        for j in range(2+(i%3==1)):
            y=-47-j*23
            d.rect(['b33426/fd8354','277088/3ab9b7','cb5431/f3ae44'][(i+j)%3],x,y,43,22)
            for n in range(8):d.line('311a1a',2,(x+4+5*n,y+1),(x+4+5*n,y+21),a=.33)
    d.rect('e0ebd5/93abc4',-179,-106,62,79)
    d.rect('ab442d/502c42',-221,-87,30,62)
    d.rect('fff3da',-188,-124,87,31)
    for j in range(6):d.rect('1b2e40',-184+j*14,-119,10,13)
    d.line('302536',5,(-148,-125),(-148,-156))
    d.line('293443',4,(-245,-25),(247,-25),(247,-50))
    d.shape('355170/152138',(-259,-33),(160,-33),(267,-57),(245,-8),(210,23),(-209,23))
    d.shape('f17c4d/93212b',(-235,-5),(241,-5),(213,32),(-206,32))
    d.line('fff0c6',3,(-257,-32),(161,-32),(265,-55))
    d.oval('ffc361',222,-31,5,5)
def coast(d):
    d.rect('081329/346b88/ffdb99',0,0,1080,966)
    d.oval('ffc271',753,739,337,258,.8,3)
    d.oval('fff3bc',753,739,79,79)
    for i in range(2):
        xx=np.arange(-15,1101,9)
        yy=804+i*50+16*np.sin(xx*.014+i)+6*np.sin(xx*.031)+3*np.sin(xx*.15)-115*np.exp(-xx/300)
        d.shape(['967681/dd9760','435470/183657'][i],*zip(xx,yy),(1110,1000),(-20,1000))
    for j in range(9):
        x=38+198*j%1060;y=711+j*13%80
        d.line('fff2ca',3,(x-12,y),(x-3,y-4,x,y+1),(x+7,y-6,x+15,y-3),a=.83)
def sea(p,wl,H,crest=350,base=886,boat=0,shelf=0,houses=False):
    t=p.t
    def h(x):return base-H*np.cos((x-crest)*2*pi/wl)
    with vector_layer(p.img) as d:
        stamp(d,coast,0,0)
        if houses:
            for i in range(4):
                x=590+126*i;y=1147-357*(tanh((x-652)/231)+1)*.5
                d.rect('cca48d/935042',x,y-92,98,169)
                d.shape('6b3131/f2613d',(x-8,y-92),(x+46,y-148),(x+107,y-92))
                d.rect('213953',x+15,y-70,28,96)
                d.rect('fcd07a',x+55,y-70,25,27)
        if boat:
            ang=atan2(h(510+220*boat)-h(510-220*boat),440*boat)
            stamp(d,ship,510,h(510),boat,ang)
        xx=np.arange(-8,1102,8.)
        yy=h(xx)+3*np.sin(xx*.097-3*t)+2*np.sin(xx*.17+t)
        d.shape('3fb5b9/064b75/07182e',*zip(xx,yy),(1104,1550),(-10,1550),a=.97)
        d.line('cbfff7',6,*zip(xx,yy))
        for i in range(5):
            d.line('42c6d4',2,*zip(xx,yy+17+i*19+4*np.sin(xx*.021+t+i)),a=.54-i*.08)
        for i in range(13):
            x=(i*268+28*t)%1200-120
            d.line('dffff2',3,(x,h(x)),(x+43,h(x+43)),a=.9)
        if shelf:
            sea_floor=1176-shelf*(np.tanh((xx-652)/231)+1)*.5
            d.shape('f4b469/854c3b/29273a',*zip(xx,sea_floor),(1102,1610),(-10,1610))
            for j in range(5):
                d.line('814a3e',4,*zip(xx,sea_floor+14+j*19+7*np.sin(xx*.021+j)),a=.53)
    veil(p,550,1160,'061329',.96)
    if p.k!=8:p.tag('Mô phỏng  ·  Phóng đại độ cao',502,602,26,W,1,785,C)
    return h
def bus(d,c):
    d.rect(c, -79,-46,158,51)
    for i in range(5):d.rect('11304b',-72+i*30,-40,26,21)
    d.rect('f9ecd0',-77,-14,154,4)
    for j in (-50,54):
        d.oval('04111f',j,4,13,13)
        d.oval('cdd4cf',j,4,6,6)
    d.oval('fff4c0',74,-4,5,5)
def dimension(p,x,y,u,v,c,word='',a=1):
    p.l(x,y,u,v,c,4,a)
    for X,Z in ((x,y),(u,v)):
        p.l(X-(x==u)*13,Z-(y==v)*13,X+(x==u)*13,Z+(y==v)*13,c,5,a)
    if word:p.tag(word,(x+u)/2,(y+v)/2,34,c,a,649,C)
