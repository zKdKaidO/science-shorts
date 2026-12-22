from .art import *

def khung4(img,add,u,D):
    with vector_layer(img) as d:
        y=sea(d,u)
        m=.57*ease(u,1.85,3.19)
        bed(d,1422,m)
        h=1422-y
        dx=h*m/(1+m*m)
        near=(540+dx,1422-dx*m)
        spread=ease(u,2.88,4.44)
        for j in range(-6,7):
            z=69*j*spread
            p=(540+z,1422-m*z)
            ray(d,(540,y),p,C,3,.44*spread)
            q=min(1,max(0,(u-3.62)*367/sqrt(z*z+(h-m*z)**2)))
            d.oval(C,540+q*z,y+q*(h-m*z),6)
        if u>5.6:
            ray(d,(540,y),near,Y,8)
            light(d,*near,Y,97,79,.85)
            d.oval('FFFFFF',*near,13)
            q=ease(u,6.63,8.81)
            ping(d,540+dx*(1-q),y+(h-dx*m)*(1-q),.74,True)
        if u>9.18:
            i=np.arange(32)
            dots(d,'EEFFFF',540,y+(i+1)*h/32,5)
            d.oval(C,540,1422,15)
        if u>12.86:
            ang=(pi/2-np.arctan(m)) + np.arctan(m)*ease(u,12.85,15.23)
            xp=540+h*cos(ang)/sqrt(1+m*m)
            yp=y+h*sin(ang)/sqrt(1+m*m)
            ray(d,(540,y),(xp,yp),'FF795B',4)
            for j in [-1,1]:d.line('FF785B',11,(xp-18,yp+j*18),(xp+18,yp-j*18))
    if u>8.43:note(img,'Gần nhất',812,near[1]+79,38)
    if u>10.52:note(img,'Thẳng dưới tàu',426,1505,41)
