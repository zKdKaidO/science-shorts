from .scene_01 import *
from core.dan_chu_canh import compose, lettering
from core.engine import blit_crop, IMAGE

def head(d):
    d.oval('2b414b',1,6,48,56,.73,3)
    d.oval('ec935b/a14e40',0,25,20,22)
    d.oval('ffbd80/b05439',-30,0,7,12)
    d.oval('ffbd80/b05439',30,0,7,12)
    d.shape('ffe1ac/e7975e/b94e36',(-31,-17),(-37,8,-20,34,0,34),(16,34,35,14,31,-17),(0,-39,-31,-17))
    d.shape('ffcf68/ff6c29/bc3020',(-34,-2),(-43,-65,40,-62,34,-1),(16,-18,-21,-21,-34,-2))
    d.line('ffde78',3,(-28,-23),(-12,-46,11,-40))
    d.line('1a243b',8,(-33,-5),(0,-3),(33,-5))
    for i in [-1,1]:
        d.oval('0a1730',i*14,-3,13,10)
        d.oval('4ec1ca/1d4c76',i*14,-3,10,7)
        d.line('dbffff',2,(i*14-5,-3),(i*14,-7))
    d.shape('cb6641',(0,0),(-5,11),(5,10))
    d.oval('772f25',0,20,7,4)

def arm(d,side,t,reach):
    with d.group(0,0,s=side,sy=1):
        lift=.25*sin(t*2.3+side)+reach*(1.1+.38*sin(t*7))
        with d.group(45,46,r=-lift):
            d.line('b2634d',24,(0,0),(48,16))
            d.line('efac76',17,(-1,-4),(48,12))
            d.oval('e59262',48,15,11,12)
            with d.group(48,14,r=.4*sin(t*2+3*side)-.78*reach):
                d.shape('ffd597/d4754f',(0,-11),(28,-9,50,-4),(50,8),(30,10,0,10))
                d.oval('ffb47b',52,2,13,9)
                d.line('fab47c',5,(48,0),(54,-10))
                for j in range(4):d.line('ffc183',3.6,(56,j*4-5),(71-abs(j-1)*3,j*5-6))

def rescue(p):
    t=p.t
    f=sm(t,10.21,12.08)
    g=sm(t,12.38,13.81)
    sig=sm(t,6.71,7.21)*(1-sm(t,8.42,8.97))
    near=sm(t,4.96,5.86)*(1-sm(t,8.56,9.56))
    x=540-246*f-101*g
    y=986-213*sm(t,.02,5.1)+48*near+348*g+5*sin(3*t)
    z=.64+1.07*near
    flow_arrow(p,535,1074,535,648,'82DACC',1,.78*(1-near))
    for i in range(8):p.dot(535,1047-360*((i/8+t*.29)%1),8,W,.96*(1-near))
    if f:flow_arrow(p,535,773,294,773,A,f)
    if g:flow_arrow(p,294,773,193,1121,A,g)
    if t>9.94:p.tag("Nếu đủ sức",303,666,31,W,1,278,D)
    with vector_layer(p.img) as d:
        with d.group(x,y,r=-.3*f+.14*g,s=z):
            d.oval('042939',2,53,154,122,.94,3)
            for j in range(2):
                ty=45+j*27
                d.oval('bbf8ee',0,ty,123-12*j,32,.52)
                d.oval('13596b',0,ty,120-12*j,29,.95)
            for i in [-1,1]:arm(d,i,t,sig if i==1 else 0)
            d.shape('ffb647/ee512b/942930',(-53,39),(-20,22,23,21,53,39),(35,94),(0,109,-36,94))
            d.line('ffe99d',7,(-35,38),(-24,80))
            d.line('ffe99d',7,(35,38),(24,80))
            stamp(d,head,0,0)
            j=np.arange(44)
            dots(d,'cafbf9',np.cos(j*2.17+t*.51)*97,85+np.sin(j*3+t)*12,1+np.sin(j)**2*3,.91)
            d.shape('1ba5b2/125473',(-59,88),(-26,58,23,106,64,80),(43,120),(-52,120),a=.85)
            d.line('e5ffff',3,(-59,88),(-26,58,23,106,64,80),a=.95)
    if sig>0:
        for q in (0.,.4):
            radius=95+23*sin(t*4+q*4)+65*q
            p.path([(x+radius*cos(a),y+radius*sin(a)) for a in np.linspace(3.04,3.83,17)],W,6,sig*.9)

def hut(d):
    # Elevated watch tower with louvers, rails, shaded panes and a rescue float.
    for x in (237,503,580):
        d.shape('d38b54/643c2a',(x-11,820),(x+10,820),(x-16,1181),(x-48,1181),k=1)
    d.line('85432d',16,(227,914),(490,1130))
    d.line('9f6337',14,(479,932),(202,1102))
    for i in range(8):d.line('fed697',11,(609+26*i,910+35*i),(691+26*i,910+35*i))
    for x in (601,695):
        d.line('6b3826',13,(x,897),(x+212,1185))
        d.line('f5b661',6,(x-2,893),(x+210,1179))
    d.rect('a8422a/ef7b35',184,651,339,237)
    d.shape('aa512d/742c25',(523,651),(631,681),(631,889),(523,888))
    for j in range(10):
        d.line('732c25',2,(184,752+14*j),(523,752+14*j),a=.58)
    for j in range(3):
        x=193+j*108
        d.rect('ffead2',x,658,105,90)
        d.rect('0c2948/2a7784/7ec1bc',x+5,665,94,78)
        d.shape('eeffff',(x+4,742),(x+55,665),(x+76,665),(x+25,742),a=.26)
    d.shape('051627/32868e',(536,661),(621,681),(621,757),(536,742))
    d.shape('fff1ba/efb357',(138,644),(251,593),(588,593),(695,680),(522,652))
    d.shape('d7502c/7f2d29',(135,638),(544,638),(699,679),(694,694),(526,654),(135,654))
    d.rect('ffe5ae/874331',104,888,612,30)
    for x in range(116,710,89):d.rect('ffe1a0',x,786,9,102)
    d.rect('fff5c8/dd985d',109,778,607,13)
    d.oval('ffefbf',345,834,78,78)
    d.oval('f37244/b03121',345,834,68,68)
    d.rect('fff7cc',336,791,18,86)
    d.rect('fff7cc',302,825,86,18)
    d.rect('f4e3b2',691,459,9,423)
    d.oval('e6ae66',695,457,10,10)

def lifeguard(p):
    t=p.t
    with vector_layer(p.img) as d:
        sky(d,t)
        d.rect('114065/047e90/80e8d4',0,834,1080,350)
        for j in range(26):
            x=(j*231+7*t)%1310-200
            d.oval('e0fffc',x,851+j*11+3*sin(2*t+j),81,1+j*.1,.34)
        d.shape('ffdf92/9a5a36/1c2030',(0,1130),(443,1084,720,1168,1090,1106),(1090,1940),(0,1940))
        d.rect('142537/061725/092438',0,1200,1080,720,.67)
        d.oval('744432',428,1171,443,38,.93,3)
        stamp(d,hut,0,0)
        x=np.linspace(0,227,21)
        y=464+.16*x+np.sin(x*.045-t*4)*16*x/227
        d.shape('ff734d/cb3329/831e28',*zip(x+698,y),*zip(698+x[::-1],y[::-1]+120),k=1)
        d.line('ffae77',4,*zip(x+698,y))
    p.tag('CỨU HỘ',367,960,31,W,1,250,D)

@lru_cache(3)
def falloff(key):
    # Smoothly meet the edge of the full-height image. No stacked transparent seams.
    side=key=="sand"
    im=Image.new("RGBA",(1,1920))
    def alpha(y):
        top=1-sm(y,555,732) if side else 1-sm(y,453 if key=="beach" else 324,760 if key=="beach" else 715)
        bottom=sm(y,1020,1134) if side else sm(y,1015,1410)
        return max(top,bottom)
    def shade(y):
        if side:
            dawn=sm(y,130,663)*(1-sm(y,676,803))
            sand=sm(y,947,1108)*(1-sm(y,1095,1490))
            return (round(5+49*dawn+82*sand),round(22+53*dawn+43*sand),
                    round(36+77*dawn+17*sand),round(255*alpha(y)))
        return (4,22,36,round(255*alpha(y)))
    im.putdata([shade(y) for y in range(1920)])
    return im.resize((12,480),Image.Resampling.LANCZOS)

def documentary(p,key,phase):
    # Source aspect ratios stay fixed. Keep the UI, headings and credits off the action.
    im=picture(p.root/'assets'/(key+'.jpg'))
    n=sm(phase)
    if key=='sand':
        s=1510/im.width*(1+.082*n)
        blit_crop(p.img,im,530,872,.315,1,1,s)
    else:
        s=(1.77 if key=='dye' else 3.15)*(1.0+.07*n)
        x=529-32*n if key=='beach' else 606-145*n
        blit(p.img,im,x,879,1.,s)
    # The vertical scrim stays out of the breaker, dye and shoreline.
    shade=falloff(key)
    p.img.put(IMAGE,540,960,540,960,(1.,1.,1.),1.,image=shade)
    p.tag('NOAA · Ocean Service' if key!='beach' else 'NOAA · National Weather Service',
          513,1168,25,W,1,727,'092130')
    if key=='dye':
        p.tag('Chất chỉ thị màu xanh',309,634,29,'BCFF93',1,662,'092130')

def lettering_live(p):
    # The full phrase determines the baseline. Only new words enter, not the whole caption.
    for start,end,pose,ink,lines,marks in p.cards:
        if not start<=p.t<end:continue
        top=pose[0]=='t'
        offset=-48 if top else -2
        if not top and p.k in (1,2,5,7,8,9,10,11):offset=0 if len(lines)<3 else -14
        if p.k==11 and start<6.7 and top:offset=-164
        if p.k==1 and start==0:offset=-34
        if p.k==8 and start==0:offset=-126
        if p.k==9 and start==0:offset=8
        for line,(pic,x,y,z,ats,hero) in zip(lines,compose(tuple(lines),ink,pose,tuple(marks))):
            count=sum(a<=p.t for a in ats)
            if not count:continue
            y+=offset
            if not hero and len(lines)<=2 and all(not m.startswith("*") for m in lines):
                z*=min(1.12, (2*min(x-84,942-x))/(size_of(pic)[0]-48))
            if count<len(ats):pic=lettering(line,ink,count)[0]
            entry=sm(p.t,ats[0],ats[0]+(.136 if hero else .096)) if ats[0]>0 else 1
            if hero:
                z*=.975+.025*entry
                y+=14*(1-entry)
            opacity=1-sm(p.t,end-.064,end)
            if count==1:
                opacity*=.58+.42*entry
            blit(p.img,pic,x,y,opacity,z)
        return

def scene(p):
    t,k=p.t,p.k
    p.in_frame=True
    source=None
    if k==1 and t<1.12:source=('beach',t*.76)
    elif k==2 and t<3.94:source=('sand',t/4.)
    elif k==5 and t<1.99:source=('beach',t*.5)
    elif k==8 and 4.06<=t<6.49:source=('dye',(t-4.06)*.39)
    elif k==10:
        if t<6.45:source=('beach',t/6.5)
        elif t>=9.64:source=('sand',(t-9.64)*.27)
    elif k==11 and t>=6.7:
        source=('beach',(t-6.7)*.39) if t<9.21 else ('dye',(t-9.21)*.36)
    if source:documentary(p,*source)
    else:
        if k in (3,4,6):profile(p)
        elif k==7 and t<5.08:tray(p)
        elif k==11:lifeguard(p)
        else:
            aerial(p)
            if k==9:rescue(p)
        p.tag('Mô phỏng' if k!=11 else 'Minh họa',793 if k==7 and t<5.08 else (513 if k in (4,6) else 172),602,25,W,1,204,D)
    lettering_live(p)
