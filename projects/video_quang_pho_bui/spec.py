"""Sơ đồ định tính. Tọa độ được chuẩn hóa, không phải dữ liệu Mercury Y."""
from .art import *

def optics(d,u,hot,reflect=False):
    bench(d,930)
    if hot:
        h=E(u,.6,1.6)
        d.rect('223644/788698/121c28',264,867,535,122)
        d.rect('201c24',283,886,496,78)
        for i in range(11):
            x=309+i*44
            d.rect('932527/fe8c42/ffef93',x,902,19,43,a=.18+.82*h)
        glow(d,535,879,367,180,'ff501d',.74*h)
    dish(d,532,808 if hot else 847)
    for i in (-1,1):
        if hot and i<0: continue
        a=E(u,1.73,2.38) if hot else 1
        x=520+299*i
        with d.group(x,508-91*(1-a),r=.69*i):
            d.rect('0f1a29/435870/131f2b',-82,-242,164,202,k=1,a=a)
            d.rect('40566a/c6d8dc/40566a',-90,-134,180,114,k=1,a=a)
            d.rect('081620/223648',-69,-31,138,74,a=a)
            d.oval('51657b/b0d5ee',0,40,69,19,a=a)
            d.oval('0e2b3e',0,42,55,13,a=a)
            d.rect(ICE if not hot else ORANGE,-81,-91,162,12,a=a)
        c=ORANGE if hot else (ICE if reflect else 'bc9aff')
        start=(x-33*i,541)
        target=(525,752 if hot else 798)
        if i>0:start,target=target,start
        a=E(u,2.35,2.99) if hot else E(u,.4 if i>0 else 0,1.16 if i>0 else .42)
        if a<=0:continue
        dx,dy=target[0]-start[0],target[1]-start[1]
        if hot:
            for j in range(3):
                points=[]
                for q in np.linspace(0,1,78):
                    off=(j-1)*33+8*sin(q*32-u*10)
                    points.append((start[0]+dx*q+off,start[1]+dy*q+off))
                d.line(c,4,*points,a=a)
        else:
            d.line(c,26,start,target,a=.1*a)
            arrow(d,start,target,c,5,a)
        for j in range(3):
            q=(u*1.69+j/3)%1
            glow(d,start[0]+dx*q,start[1]+dy*q,22,22,c,a)
        glow(d,527,752 if hot else 798,122,75,c,.67*a)

DIPS=(.24,.51,.695,.852)
def xy(t,thin=False):
    v=548+26*sin(t*9)+9*sin(t*29)
    for center,width,ht in zip(DIPS,(.048,.058,.029,.038),(204,290,118,205)):
        v+=ht*exp(-((t-center)/width)**2)
    return (146+t*782, v if not thin else 671+44*sin(t*4)-83*t+39*exp(-((t-.41)/.12)**2))

def chart(img,progress=1,marks=1,thin=False,compare=0):
    c=ICE if thin else ORANGE
    with pen(img) as d:
        for i in range(6):
            d.rect('95d1e0',146,475+i*86,782,2,a=.2)
        for i in range(11):
            d.rect('95d1e0',146+i*78.2,475,1,430,a=.24)
        arrow(d,(146,904),(949,904),'abc4d4',3)
        arrow(d,(146,906),(146,455),'abc4d4',3)
        if progress>.002:
            points=[xy(q,thin) for q in np.linspace(0,progress,max(2,int(199*progress)))]
            for w,a in [(29,.068),(15,.15),(6,1)]:d.line(c,w,*points,a=a)
            glow(d,*points[-1],40,40,c,.8)
        if thin:
            ring(d,*xy(.41,True),61,GOLD,4,marks)
        else:
            for j,q in enumerate(DIPS):
                a=E(marks,j*.217,j*.217+.29)
                x,y=xy(q)
                d.line(GOLD,2,(x,y+10),(x,898),a=.52*a)
                ring(d,x,y,20,GOLD,4,a)
                d.oval(GOLD,x,y,6,a=a)
        if compare>.01:
            for i in range(36):
                d.line(LEAF,6,*[(x,y+9+16*cos(k*13)) for k in np.linspace(i/36,(i+.62)/36,6) for x,y in [xy(k)]],a=compare)
    word(img,'Độ phản xạ' if thin else 'Độ phát xạ',259,424,30,WHITE)
    word(img,'Bước sóng',831,956,30,WHITE)
    word(img,'Ánh sáng nhìn thấy' if thin else 'Hồng ngoại giữa',351 if thin else 513,1011,36,c)
    if thin:word(img,'Cận hồng ngoại',749,1011,36,c)
    credit(img,'Phổ minh họa, không phải dữ liệu đo')

