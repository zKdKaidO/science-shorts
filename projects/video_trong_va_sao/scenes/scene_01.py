from core.khung_doc import *
from audio.design import sfx,dsp
O='ffae65'
B='58ffe1'
N='080f1d'
@lru_cache(1)
def music(root):
    samples=[]
    for name in ('bass','c5'):
        x=sfx.mau_du_an(root,'mau:'+name+'.wav')
        v=x[:,0]*10**((-25-dsp.lufs_m_max(x))/20)
        samples.append(np.pad(v,(0,96000-len(v))))
    a,b=samples
    v=np.array((a,b,a+b))
    score=np.where((a*b<0)&(np.abs(a)>np.abs(b)*1.48)&(np.abs(a)<np.abs(b)*2.46),np.abs(b),0)
    n=np.argmax(score[2550:12000])+2550
    return v,n
def players(p):
    k,t=p.k,p.t
    start={1:1.59,2:1.48,3:1.96,12:16.}[k]
    d=t-start
    v,n=music(p.root)
    if k<3:
        if k==1:plate(p,'percussion','Trống  ·  Yooperz / CC BY-SA 4.0',1190,(.54,.37),.092)
        else:plate(p,'wind','Sáo  ·  Thea Paraskevaides / CC BY-SA 4.0',1478,(.55,.54),.09)
        veil(p,702,987,strength=.92)
    else:
        for j,(x,key) in enumerate(((288,'percussion'),(756,'wind'))):
            im=crop(p.root,key)
            blit(p.img,im,x,820,1,1+.045*sm(p.u))
            p.box(x,1011,426,57,N)
            p.tag(('Yooperz','Thea Paraskevaides')[j],x,1010,30,(O,B)[j])
        p.tag('Ảnh  ·  CC BY-SA 4.0     /     Âm  ·  VSCO 2 CE',511,1155,25,W)
    if k!=12 or t>=13.19:
        s=v[(k-1)%3 if k<3 else 2]
        env=np.max(abs(s.reshape(240,400)),axis=1);env=49*np.sqrt(env/env.max())
        x=np.linspace(119,894,len(env))
        with vector_layer(p.img) as layer:
            layer.rect('081426',94,1036,832,105,.82)
            for j in range(0,240,2):
                layer.rect(('ffac61' if k==1 else B if k==2 else W) if j<=d*120 else '617486',x[j],1088-env[j],5,max(2,2*env[j]))
        if d>0:p.rect(119+min(d/2,1)*775,1088,6,90,W)
        if k<3:p.tag('Âm thật  ·  VSCO 2 CE',504,635,32,W,1,488,N)
    else:
        with vector_layer(p.img) as h:
            h.rect('091021',40,617,965,380,.83)
            for j in range(2):
                z=abs(np.fft.rfft(v[j,:24000]*np.hanning(24000)))[:2500]
                z=z.reshape(100,25).max(1)
                z=np.maximum(0,1+np.log10(.000001+z/z.max())/3)
                for i,y in enumerate(z):h.rect((O,B)[j],97+j*470+i*3.94,958-y*229,3.24,y*229+1)
        for j,x in enumerate((288,756)):p.tag(('Trống','Sáo')[j],x,696,42,(O,B)[j])
        p.tag('Phổ âm  ·  0 → 5 kHz',508,1084,39,W)
@lru_cache(2)
def crop(root,key):
    im=picture(root/'assets'/(key+'.jpg'))
    w,h=im.size
    if key=='percussion':im=im.crop((0,round(h*.086),w,round(h*.086+w*.85)))
    return im.resize((439,376),Image.Resampling.LANCZOS)
def signals(p):
    v,n=music(p.root)
    k,t=p.k,p.t
    end=n+905
    scale=sm(t,2.62,3.6) if k==6 else 0
    with vector_layer(p.img) as d:
        for j in range(2+int(k==6)):
            y=(732,1001)[j] if k==5 else 698+189*j
            c=(O,B,W)[j]
            a=v[j]
            d.line('425275',3,(215,y),(923,y))
            if k==5 or t<2.65:
                env=a.reshape(320,300)
                gain=103/max(abs(a))
                for m,(lo,hi) in enumerate(zip(env.min(1),env.max(1))):
                    x=216+2.17*m
                    d.rect(c,x,y-hi*gain,2.3,max((hi-lo)*gain,1),.96)
            else:
                sel=a[n-904:n+905:4];X=np.linspace(216,908,len(sel))
                d.line(c,4,*zip(X,y-sel*615))
    for j in range(2+int(k==6)):
        y=(732,1001)[j] if k==5 else 698+j*189
        c=(O,B,W)[j]
        p.tag(('Trống','Sáo','Tổng')[j],129,y,34,c,1,134,N)
        if scale:
            p.dot(562,y-615*v[j,n],10,c,scale)
            if t>4:
                a=sm(t,4+j*2.1,4.6+j*2.1)
                arrow(p,562,y,562,y-2110*v[j,n],c,a)
                p.tag(('−40,4','+26,8','= −13,6')[j],811,y-63,37,c,a,244,N)
    if k==5:
        p.tag('Dạng sóng  ·  Cùng 2 giây',520,1143,35,W)
        p.rect(216+690*p.u,869,3,525,W,.8)
    elif scale:
        p.rect(562,872,3,497,W,scale*.68)
        p.tag('153 ms   ·   Biên độ tương đối',467,579,31,W,scale,534,N)
    else:p.rect(216+690*sm(t,.05,2.78),872,3,526,W,.72)
def coil(p,a,lit=1):
    r=np.linspace(0.,1.,161)
    phi=pi+r*5*pi
    x=794+(139-125*r)*np.cos(phi)
    y=894+(139-125*r)*np.sin(phi)
    x=(1-a)*x+a*(131+778*r)
    y=(1-a)*y+a*883
    with vector_layer(p.img) as d:
        for c,w in (('174163',59),('397eb8',46),('97fff9',5)):
            d.line(c,w,*zip(x,y),a=.72+.28*lit)
    for j in (0,-1):p.dot(x[j],y[j],13,(B,O)[j])
def ear(p):
    t=p.t;k=p.k
    u=269+9*sin(t*11)
    with vector_layer(p.img) as d:
        d.line('ff9878',76,(126,1070),(11,900,26,721,122,748),(193,776,141,867,154,875),(218,874),(274,884))
        d.line('572d36',40,(99,824),(97,909,190,879,258,889))
        d.line('fff2d2',18,(252,813),(u,876,291,936,318,984))
        for j,pts in enumerate([[(317,933),(332,778),(368,747)],[(362,752),(439,778),(462,864),(529,882)],[(531,886),(611,850),(614,927),(531,886)]]):
            d.line('ffe4ab' if t>=1.81+j*.51 else '846262',20,*pts)
        d.oval('ffe8bd',345,754,42,36)
        d.oval('ffd488',420,770,20,25)
        d.oval('76d3ea',639,889,14,59)
    coil(p,0,sm(t,5,6))
    for j,(name,x,y) in enumerate((('Búa',303,662),('Đe',442,680),('Bàn đạp',599,751))):
        p.tag(name,x,y,32,T,sm(t,1.7+j*.57,2.1+j*.57),226,N)
    p.tag('Màng nhĩ',273,1055,38,W)
    if t>5.11:
        for j in range(3):
            f=(.81*t+j/3)%1
            p.dot(651,889,13+f*144,B,.64*(1-f),4)
        p.tag('Dịch trong ốc tai',722,1083,36,B)
    model(p,'Sơ đồ tai',169)
T='ffe0a4'
def basilar(p):
    t,k=p.t,p.k
    if k==8:
        a=sm(t,1.76,4.83)
        coil(p,a)
        p.tag('Ốc tai' if a<.76 else 'Màng đáy',496,717,57,W)
    else:
        a=1
        hi=sm(t,4.45,5.4) if k==9 else sm(t,6.14,6.92)*(1-sm(t,12.93,13.1))+sm(t,14.1,14.37)
        lo=0 if k==9 else sm(t,.69,1.64)
        r=np.linspace(0.,1.,251);x=126+r*787
        y=884+109*(hi*np.exp(-((r-.226)*7)**2)*np.sin(r*74-t*11)+lo*np.exp(-((r-.768)*6)**2)*np.sin(r*40-t*8))
        for j,(pos,v,c) in enumerate(((304,hi,B),(731,lo,O))):
            p.glow(pos,882,393,461,c,.64*v)
            p.tag(('880 Hz','330 Hz')[j],pos,672,46,c,v)
        with vector_layer(p.img) as d:
            d.line('778dab',4,(126,884),(913,884))
            d.line('4e8aab',22,*zip(x,y))
            d.line('eaffff',6,*zip(x,y-3))
    for j,x in enumerate((198,834)):
        p.tag(('Gốc','Đỉnh')[j],x,1054,43,(B,O)[j],a)
        if k==8:p.tag(('Cứng hơn','Mềm hơn')[j],x,1131,35,W,sm(t,5.6+j*2,6.1+j*2))
    model(p,'Sơ đồ màng đáy',214,585)
