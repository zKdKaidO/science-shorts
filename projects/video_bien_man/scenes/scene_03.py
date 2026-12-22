from .art import *

def cliff(d):
    for sign in [-1,1]:
        with d.group(540,680,s=sign,sy=1):
            for i in range(8):
                y=130*i;x=115+45*sin(i*4)
                d.shape('D2A069/79484A/392936',(x,y),(630,y-46),(660,y+157),(x+40,y+144),(x-16,y+74))
                d.shape('FFD690/BB7160',(x,y),(630,y-46),(x+60,y+52),(x-16,y+74))
                for j in range(3):
                    d.line('321D32',6,(240+j*111,y+28),(266+j*111,y+71),(249+j*111,y+100),a=.5)

def khung3(img,add,u,D):
    with vector_layer(img) as d:
        if u>=11.6:
            if 14.92<u<16.78:glass(d,u,.53)
            else:
                with d.group(540,1085,s=1+.42*sin(pi*ease(u,17,26)),anchor=(540,1085)):
                    river(d,u,1,.52)
                if u>20:
                    d.rect('03132D',0,0,1080,1920,.41*sin(pi*ease(u,20,27)*3)**2)
            return
        sky(d,u)
        d.rect('0B4866/0C789B/082546',0,718,1080,1260)
        stamp(d,cliff,0,0)
        y=607+332*ease(u,.12,1.2)+388*ease(u,4.2,8.8)
        i=np.arange(60)
        dots(d,'76F6FF',510+56*np.sin(i*7),690+(u*190+87*i)%1050,2+i%4,.47,12+i%6)
        if 2.7<u<4.5:
            with d.group(575,750+161*ease(u,2.9,4.46),r=.61):
                for j in (-1,0,1):d.oval('FFEADF/E85A49' if j else 'BACFE2/152338',j*54,0,35,k=2)
        g=1-ease(u,8.1,9.6)
        with d.group(520,y,s=.84):
            d.shape('BCFFFF/1AD6FD/0054AC',(0,-187),(0,-159,-114,-40,-114,30),(-114,170,114,170,114,30),(114,-40,0,-155,0,-187),a=g*.92)
            d.oval('F1FFFF',-59,17,19,36,.91*g)
        q=np.clip((u-8.3-(i%10)*.18)*.53,0,1)
        beads(d,540+(1-2*(i%2))*(150+20*np.sin(i))*(1-.86*q),780+i%17*38+q*q*534,6+i%7)
    if u>6:label(img,'Khe đá  ·  minh họa phóng đại')
