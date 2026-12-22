from .art import *

def floor(d):
    for j in range(8):
        p=[(i,1160+j*101+42*sin(i/180+j*.24)+13*cos(i/32)) for i in range(-50,1170,29)]
        d.shape(('CEA976/80504C','884C48/402F42','EAAD75/904F49')[j%3],*p,(1170,2060),(-50,2060))
    for j in range(54):
        d.oval('F9D38A',j*317%1120,1280+(j*71)%450,5+j%11,4,.6)

def shell(d):
    for i in range(-6,7):
        with d.group(0,0,r=i*.169):
            d.oval('FFF8CC/FFB870/B44238',0,-152,54,172-i*i*1.18)
            d.line('FFF1C5',6,(0,-32),(0,-278+i*i))
    d.shape('FFDA9B/BB5043',(-126,13),(-66,-79),(63,-79),(120,13))

def khung5(img,add,u,D):
    with vector_layer(img) as d:
        sky(d,u,'021028/115C78/011529')
        i=np.arange(64)
        dots(d,'A0E5FF',i*331%1090+19*np.cos(i+u),1200-(i*113+u*85)%736,i%7+2,.34)
        with d.group(0,361*(1-ease(u,1.76,3.9))):
            stamp(d,floor,0,0)
            if u<10.5:
                d.line('192339',170,(246,1098),(264,1550,795,1640,810,1021))
                d.line('FF5C25/66202E',75,(325,1400),(522,1580,800,1410,799,1190))
                light(d,614,1419,'FF612C',483,234,ease(u,4.5,5.9))
                for j in range(6):
                    h=117+j%3*54
                    d.shape('847A69/323045/142038',(630+j*58,1170),(670+j*55,1050-h),(717+j*55,1072-h),(768+j*55,1170),k=1)
                q=(i*.618+u*.28)%1
                beads(d,805+33*np.cos(i+q*8),1423-q*820,6+i%8,'FF9946')
                beads(d,254+29*np.cos(i+q*5)+115*q**4,680+q*719,7+i%6,'6AEEFF')
            else:
                g=ease(u,10.66,13.3)
                stamp(d,shell,518,1165,.53+.52*g)
                beads(d,519+(1-g)*403*np.sin(i),1021+(1-g)*285*np.cos(i*2),(1-g)*(7+i%6))
                for j in range(13):
                    with d.group(38+83*j,1388+39*sin(j*.54),.24,s=ease(u,15.7+j*.063,17.3+j*.063)):
                        d.rect('FFFFFF/95DEF7',-37,-35,70,70)
                        d.shape('4F8DA8',(33,-35),(54,-53),(54,13),(33,35))
                        d.shape('DCF5FF',(-37,-35),(-16,-53),(54,-53),(33,-35))
