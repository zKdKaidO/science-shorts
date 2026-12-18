from ..art import *
from ..spec import chart,xy

def atoms(img,t):
    spin=t*.43
    nodes=[]
    for j in range(3):
        for i in range(4):
            k=j*4+i
            x=(i-1.5)*179+(-1)**k*19*sin(8*t)
            z=79*sin(spin+i*1.8+j*2)
            nodes.append((x+519,(j-1)*176+752+(-1)**j*16*cos(8*t)+z*.41,z))
    with pen(img) as d:
        glow(d,526,733,529,511,'027bb5',.33)
        for i,(x,y,_) in enumerate(nodes):
            for j in ([i+1] if i%4<3 else [])+([i+4] if i<8 else []):
                p=nodes[j][:2]
                d.line('2b5069',23,(x,y),p)
                d.line('92b4c7',11,(x-3,y-3),p)
        for i in sorted(range(12),key=lambda j:nodes[j][2]):
            x,y,z=nodes[i]
            red=(i+i//4)%2
            r=(44 if red else 57)*(1+z*.0018)
            glow(d,x,y,r*2,r*2,ORANGE if red else ICE,.37)
            d.oval('ffe299/ed7939/813037' if red else 'cefaf7/28bcd4/13517a',x,y,r,k=2)
            glow(d,x-.33*r,y-.49*r,r*.57,r*.41,'ffffff',.94)
            d.oval('ffffff',x-.35*r,y-.47*r,r*.116,a=.8)
    credit(img,'Mạng tinh thể minh họa, dao động phóng đại')
def khung7(img,add,u,D):
    bg(img,u)
    if u<1.39:
        chart(img)
        x,y=xy(.51)
        with pen(img) as d:ring(d,x,y,23+63*u,GOLD,6,1-E(u,.48,1.3))
        title(img,'VÌ SAO LẠI [LÕM?]',1,285)
        veil(img,E(u,1.09,1.39))
    elif u<5.78:
        atoms(img,u-1.39)
        title(img,'[BÊN TRONG] TINH THỂ',1,318,64)
        veil(img,1-E(u,1.39,1.7)+E(u,5.49,5.78))
    elif u<9.78:
        chart(img,1,E(u,6,8.49))
        title(img,'PHÁT XẠ [YẾU HƠN]',1,288,59)
        q=.13+.771*E(u,5.91,9.23)
        x,y=xy(q)
        with pen(img) as d:
            d.line('f2f5f8',2,(x,467),(x,905),a=.7)
            glow(d,x,y,55,55,WHITE,.93)
            d.oval('ffffff',x,y,8)
        veil(img,1-E(u,5.78,6.08)+E(u,9.55,9.78))
    else:
        title(img,'“DẤU VÂN TAY” [HỒNG NGOẠI]',1-E(u,D-.39,D-.18),310,53)
        p=E(u,9.79,11.52)
        with pen(img) as d:
            glow(d,522,773,455,480,ICE,.21)
            for i in range(19):
                r=19+14*i
                f=E(p,i*.022,i*.022+.59)
                if f<.012:continue
                points=[]
                for t in np.linspace(2.32,2.32+5.82*f,89):
                    points.append((519+r*cos(t)+r*.12*sin(2*t),763+r*1.23*sin(t)+24*cos(2*t+i*.1)))
                d.line(ICE,6,*points,a=.82)
            d.line(ORANGE,8,*[xy(t) for t in np.linspace(0,1,131)],a=p)
        credit(img,'Minh họa cách phân biệt khoáng vật')
        veil(img,1-E(u,9.78,10.06))
