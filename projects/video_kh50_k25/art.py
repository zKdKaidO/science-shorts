"""Two matched impulses with different reflection tails. Crystal detail: USDA ARS."""
from math import sin,cos,pi,exp,tau
from core.minh_hoa import sm,mix,A,W,C
from core.visual import vector_layer
THEME=('A5E9FA','0B1632')
INK='D8F2FF'
ACCENTS={1:['tiếng gõ'],2:['đuôi âm'],3:['tắt nhanh hơn'],4:['khoảng trống'],5:['tiêu tán'],7:['vỏ băng cứng']}
DARK='122340'
COLD='8FDAEB'
LIGHT='CEF4FF'
HOT='FFC16A'

from functools import lru_cache
from pathlib import Path
from audio.design import sfx as fx,dsp
import numpy as np
ROOT=Path(__file__).resolve().parent

@lru_cache(None)
def pcm(name):
    return fx.mau_du_an(ROOT,'mau:'+name+'.wav')

@lru_cache(None)
def envelope(name):
    seq=pcm(name)
    return np.max(np.abs(seq[:48000].reshape((125,-1))),axis=1)**.62

def tap(k,t,name,why,level):
    # Use a single gain for a matched pair even though each cue is loudness-normalized.
    if name.endswith('short'):
        level+=float(dsp.lufs_m_max(pcm(name))-dsp.lufs_m_max(pcm(name.replace('short','long'))))

    return dict(khung=k,t_hh=t,am='mau:'+name+'.wav',muc=level,can='dau',ly_do=why)
TA=11.40
TB=2.30
TC=6.21
TD=2.68
TE=9.25
TF=11.78
SFX=[tap(1,TA,'gate_short','Vòng đồng đập vào cổng ngoài trời trên tuyết mới.',-26),
     tap(2,TB,'cup_long','Thìa gõ cốc, phòng để trống có nhiều đường phản xạ.',-25),
     tap(3,TC,'cup_short','Đúng âm trực tiếp cảnh trước, hạ riêng đuôi phản xạ do thêm chăn.',-25),
     tap(6,TD,'gate_short','Xung trực tiếp từ cổng đến tai, tuyết làm giảm âm dội.',-27),
     tap(8,TE,'gate_long','Cổng thứ nhất, xung gốc cộng đuôi âm dội dài.',-25),
     tap(8,TF,'gate_short','Cổng thứ hai, cùng xung trực tiếp và đuôi giảm đi.',-25)]
def sky(d):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('0A132B/223E66/7CA9BE',0,0,1080,1532)
        v.rect('BDDFE9/739AB9/142041',0,1510,1080,430)
    for i in range(49):
        d.dot((i*137-21*t+18*sin(i+t))%1080,(317*i+t*(23+2*(i%13)))%1516,2+i%4,W,.48)
def street(d,snow=1):
    t=d.t
    with vector_layer(d.img) as v:
        for j in range(5):
            with v.group(242*j+57,963+97*sin(j*2.34)):
                v.rect('2C4360/4A6980',-121,-167,240,452)
                v.shape('182943/415C76',(-135,-163),(0,-351),(139,-163))
                v.line('DEEFF6',20,(-135,-161),(-1,-344),(136,-160),a=snow)
                for x in (-92,29):
                    for y in (-131,23):
                        v.rect('F8B479/EE7F54' if (j+x+y)%3 else '293653',x,y,53,91)
                        v.line('253E53',6,(x+26,y),(x+26,y+91))
                        v.line('253E53',6,(x,y+47),(x+53,y+47))
        v.rect('474D62/172343',0,1110,1080,670)
        v.rect('EFF6F8/89B4D3/22345C',0,1110,1080,670,a=snow)
        v.rect('334362/101834',0,1690,1080,290)
        for i in range(8):
            v.line('5A7A9F',5,(i*278-200,1529),(539+(i*278-739)*.31,1110),a=.25)
def gate(d,x,y,s,beat,snow=1):
    t=d.t
    theta=.78*(1-sm(t,beat-.37,beat)) *sm(t,beat-1.17,beat-.47)
    with vector_layer(d.img) as v:
        with v.group(x,y,s=s):
            for j in range(7):
                dx=-232+68*j
                rise=(j-3)**2*5
                v.rect('4D3956/915647/532F42',dx,-340+rise,64,655-rise)
                v.rect('DAEDF4/8BBAD2',dx-3,-360+rise,71,31,a=snow)
                v.line('E3AB7E',3,(dx+7,-301+rise),(dx+7,281),a=.3)
            for yy in (-208,152):
                v.rect('4A4A62/242940',-232,yy,472,54)
                for xx in (-193,0,191):v.oval('E0BE85/8F6544',xx,yy+26,9,9)
            v.oval('F4CD8A/9D5635',52,-54,66,87)
            v.oval('4D3548',52,-41,29,40)
            with v.group(52,-94,-theta):
                v.line('EFC171',17,(0,0),(-72,25,-67,104,0,105),(67,105,72,25,0,0))
            v.oval('FAE2AF/D09561',52,-94,22,21)
    f=t-beat
    if 0<f<1.89:
        for n in range(3):
            u=(f-.11*n)/1.59
            if 0<u<1:d.dot(x+52*s,y,s*(37+260*u),A,1-u,5)
def mic(d,x,y):
    with vector_layer(d.img) as v:
        with v.group(x,y):
            v.line('7197AC',17,(0,25),(0,152))
            v.line('BBD5E6',14,(-65,-31),(-65,91,65,91,65,-31))
            v.oval('0B1733/345574',0,157,89,22)
            v.oval('CDF3F4/528DA9',0,-52,44,81)
            for j in range(6):
                v.line('213653',6,(-30,-100+j*16),(27,-100+j*16))
def wave(d,x,y,s,soft,dt):
    d.l(x,y,x+s,y,'8BA7C5',3,.55)
    if dt<=0:return
    amps=envelope(('gate_' if d.k==8 else 'cup_')+('short' if soft else 'long'))
    n=min(len(amps),int(dt*125))
    for j in range(n):
        y1=88*amps[j]
        if y1>.8:d.l(x+j*s/125,y-y1,x+j*s/125,y+y1,C if soft else HOT,4.8)
def glass(d,beat,soft):
    t=d.t
    q=sm(t,1.17,3.62) if soft else 0
    with vector_layer(d.img) as v:
        v.rect('18324D/12203B',86,634,905,704)
        v.line('8FA9B6',20,(86,1338),(86,634),(991,634),(991,1338),(86,1338))
        if q:
            for i in range(24):
                v.oval('7E4972/5E395A',107+37.5*i,648,24,44,a=q)
                v.oval('885270/5F405F',107+37.5*i,1315,24,43,a=q)
            for xx in (101,973):v.rect('9A5970/69476F',xx-26,648,51,643,a=q)
        v.shape('F6F4DF/9FC6CE/6497B1',(236,958),(465,958),(440,1136),(438,1172,263,1172,258,1136))
        v.oval('42677A',350,958,115,32)
        v.line('DEE4DE',15,(448,992),(559,944,534,1099,448,1081))
        v.line('FFFFFF',7,(272,990),(284,1124),a=.7)
        angle=.33*(1-sm(t,beat-.57,beat))+.28*sm(t,beat,beat+.38)+.041*sin(8*t)
        with v.group(215,732,angle):
            v.line('BDD9E6',15,(0,0),(5,184))
            v.oval('FFFDF2/7096AA',6,220,35,50)
        v.oval('F6BC7D',210,732,12,12)
    mic(d,813,1023)
    direct=sm(t,beat,beat+.37)
    echo=(.26 if soft else 1)*sm(t,beat+.18,beat+1.43)
    d.flow([(462,958),(773,958)],W,5,6,.42,direct)
    d.flow([(462,948),(627,681),(773,944)],A,6,7,.32,echo)
    d.flow([(442,1072),(651,1290),(793,1058)],A,6,7,.32,echo)
    d.box(540,1447,902,179,'0B1D35',1,28)
    wave(d,141,1449,798,soft,t-beat)

def flake(d,x,y,r,rot=0):
    with vector_layer(d.img) as v:
        with v.group(x,y,rot,s=r/100):
            for i in range(6):
                with v.group(0,0,tau*i/6):
                    v.line('B0DBF1',13,(0,0),(0,98))
                    v.line('F4F8FC',5,(2,7),(2,93))
                    for j in (31,61):
                        v.line('CDFAFF',7,(-24,j+19),(0,j),(24,j+19))
            v.oval('F5FEFF/6790B2',0,0,26,26)
def pores(d):
    t=d.t
    q=sm(t,4.02,7.31)
    f=sm(t,10,14.1)
    d.box(540,1019,908,793,'12203B',1,43)
    for i in range(4):
        for h in (-1,1):
            x=214+i*218+18*h
            y=1013+h*(195+26*cos(i*8.1)+49*(1-q))
            if f>0:d.glow(x,y-h*91,125,134,'FA9F5A',f*(.41+.23*cos(t*5+i)))
            flake(d,x,y,132+.08*i,.12*i+.08*h)
    for i in range(15):
        mag=1-.78*f*i/14
        for h in (-1,0,1):
            x=132+i*57+16*mag*sin(t*7.35-i*.84)
            y=1012+32*h
            d.dot(x,y,7,C,.97-.14*abs(h))
    d.arrow(130,914,584,914,A,8,1-q)
    d.tag('Ma sát và trao đổi nhiệt',540,1474,39,W,sm(t,10,11.62)*(1-sm(t,14.45,15.2)),bg=DARK)
    d.arrow(624,1058,227,1058,A,9,sm(t,15.22,16.37),.54+.39*sin(t*3.24)**2)
def track(d):
    t=d.t
    road=sm(t,3.56,7.75)
    hard=sm(t,9.25,11.61)
    x=mix(-280,1360,road)
    for i in range(8):
        xx=109+121*i
        f=sm(x,xx-122,xx+35)
        for j in range(2):
            yy=1281-155*j+f*(37+91*j)
            flake(d,xx,yy,104-45*f,.41*i+j)
    if x<1190:
        with vector_layer(d.img) as v:
            with v.group(x,779+127*road,x/208):
                v.oval('374A61/0D1629',0,0,220,220)
                v.oval('A1BCD1/3D4E76',0,0,125,125)
                for j in range(13):
                    with v.group(0,0,tau*j/13):
                        v.rect('4E617B',-27,193,54,29)
                        v.rect('16243D',-7,31,14,87)
                v.oval('CADAEA/738EB4',0,0,39,39)
    d.box(540,1162,966,63,'93C9D9',hard,19)
    d.l(89,1136,992,1136,'F6FCFF',11,hard)
    d.arrow(265,741,521,1099,A,10,hard)
    d.arrow(540,1099,817,741,A,10,hard,sm(t,11.84,15.35))
    d.tag('Băng cứng' if hard>.49 else 'Tuyết nén' if road>.44 else 'Tuyết mới',540,1455,41,W,bg=DARK)
def draw(d):
    t,k,u=d.t,d.k,d.u
    sky(d)
    if k==1:
        street(d)
        e=.22*sm(t,.12,5.68)+.78*sm(t,5.7,9.33)
        gate(d,254+247*e,1067-30*e,.76+.36*e,TA)
        d.tag('Tuyết mới',761,1424,40,W,1-e,bg=DARK)
    elif k in (2,3):glass(d,TB if k==2 else TC,k==3)
    elif k==4:
        if t<9.18:
            q=sm(t,3.3,5.47)
            street(d,q)
            gate(d,257,1022,.84,-18,q)
        else:
            d.box(540,993,894,765,'09172E',1,35)
            d.photo('snow','USDA ARS · Ảnh hiển vi điện tử, tô màu',540,978,849,674,1,.036)
    elif k==5:pores(d)
    elif k==6 or k==8 and t<6.59:
        street(d)
        gate(d,255,1006,.76,TD if k==6 else -12)
        mic(d,849,1056)
        d.flow([(303,1005),(806,1005)],C,7,9,.32,sm(t,.51,1.3))
        q=sm(t,4.47,8.47) if k==6 else .6
        d.flow([(302,1018),(567,1304),(814,1034)],'B64E28',7,11,.29,1-q*.65)
        d.dot(567,1304,25,'B64E28',.85-q*.28,6)
        d.tag('Trực tiếp',544,914,35,W,sm(t,1.2,2.1),bg=DARK)
        d.tag('Âm dội',568,1404,38,HOT,sm(t,3.43,4.4),bg=DARK)
    elif k==7:track(d)
    else:
        d.box(540,1021,928,738,DARK,1,41)
        d.l(210,791,210,1327,W,3,.54)
        for j,txt in enumerate(('Mặt cứng','Tuyết mới')):
            y=884+320*j
            a=t-(TE if not j else TF)
            d.tag(txt,325,y-123,41,HOT if not j else C)
            wave(d,210,y,718,j,a)
            d.dot(210,y,13,HOT if not j else C,sm(a,0,.08))
        if t>TF+.46:
            for n in range(2):
                d.box(636,884+320*n,538,119,'FFBF4D',.1*sm(t,12.2,13.25),13)
