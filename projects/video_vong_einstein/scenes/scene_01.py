from core.khung_doc import *
B='68e6f3'
Y='ffc673'
D='030c21'
def nebula(d,c):
    d.oval(c,0,0,201,184,.35,3)
    d.oval(c,0,0,106,98,.74,3)
    gen=np.random.default_rng(35)
    n=1150
    a=gen.random(n)*2.47
    theta=gen.integers(0,3,n)*2*pi/3+2.01*a+gen.normal(0,.26,n)
    r=a*gen.normal(31,4,n)
    dots(d,c,np.cos(theta)*r,np.sin(theta)*r,1.49,.69)
    d.oval('fff9db',0,0,55,52,.92,3)
    d.oval('ffffff',0,0,25,24,.95,3)
def camera(d):
    d.rect('375074/ffe0ab/bd762c',-38,-27,78,54)
    d.rect('b98d33/fff7da/6d4128',-67,-43,51,86)
    d.oval('376cb2/bcfbfe/233872',-68,0,19,44)
    for i in (-1,1):
        d.rect('155384/3a95b3',-6,29*i-54*(i<0),45,54)
        for j in range(3):d.rect('cdf4ff',-5,i*(36+17*j),43,3)
    d.oval('e2e6eb',41,0,14,22)
def sky(d):
    gen=np.random.default_rng(113)
    for r in (1.09,2.15,3.21):
        n=round(820/r**2.3)
        dots(d,'ccefff',gen.random(n)*1080,gen.random(n)*1920,r,.39)
    d.oval('2444bc',824,895,680,559,.33,3)
    d.oval('90275d',304,743,718,552,.24,3)
def halo(d,x,y,rad,a,b):
    if abs(a-b)<.015:return
    at=np.linspace(a,b,int(14+abs(a-b)*15))
    pts=list(zip(x+rad*np.cos(at),y+rad*np.sin(at)))
    for w,c,op in [(56,'379ae9',.17),(26,B,.43),(10,'9feeff',.92),(3,W,1)]:d.line(c,w,*pts,a=op)
def ray(d,t,y,f,bend,stretch=1):
    # Deflection distributed over both sides of the lens plane.
    def pt(u):
        term=(u-.5+sqrt((u-.5)**2+.009)-sqrt(.259)+.5)
        return (158+706*u,881-y*(u-term*bend))
    if f>.012:
        pts=[pt(v) for v in np.linspace(0,f,39)]
        d.line('249ac9',15,*pts,a=.22)
        d.line(B,4,*pts)
        for i in range(5):
            u=(i/5+t*.29)%1
            if u<=f:
                x,z=pt(u);d.oval('92efff',x,z,21,21,.8,3);d.oval('f3ffff',x,z,6,6)
    if stretch>1:
        for i in range(16):
            u=1-i*.036
            if 1-u>stretch-1:break
            d.line('ffde99',4,(158+u*706,881-(1-u)*y*.982),(158+(u-.021)*706,881-(1-u+.021)*y*.982))
