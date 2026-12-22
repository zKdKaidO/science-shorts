from .scene_01 import *
@directed
def scene(p):
    k,t=p.k,p.t
    bed(p,'070e27/123458/061426')
    if k in (1,11):calendar(p)
    elif k==2 or k==3 and t<6.74:atlas(p)
    elif k in (3,4,5) or k==7 and t>9.87:ocean(p)
    elif k==7:
        model(p,'Âm minh họa',201)
        for j,(y,c,s) in enumerate(((777,Y,'Giai điệu'),(1057,A,'Âm nền'))):
            x=np.arange(135,916,5)
            a=(t*.8+x/148)%1
            g=np.ones_like(x)*.53 if j else np.exp(-.44*max(t-2.5,0))
            h=g*(23+76*np.sin(pi*a)**2) if not j else g*(51+30*np.sin(x*2+t)*np.cos(.13*x-t))
            with vector_layer(p.img) as d:
                for u,r in zip(x,h):d.rect(c,u,y-r,3,2*r)
            p.tag(s,526,y-126,40,c)
    elif k==8 and 3.44<t<8.91:ocean(p,False)
    elif k==10 and t<3.59:
        plate(p,'buoy','NOAA  ·  N. C. M. Franzen / H. Milburn',1088,(.52,.59),.06)
        veil(p,522,1098,strength=.88)
    elif k==10 and t<11.25:ocean(p,False)
    else:chart(p)
