from .art import *

def glucose(d,t):
    # Open chain, omitting hydrogens.
    for j in range(6):
        x=-302+121*j;y=41*(-1)**j
        if j<5:d.line('E9FFF8',19,(x,y),(x+121,-y))
        f=ease(t,15.85+j*.19,16.55+j*.19)
        for dx in ([-10,10] if j==0 else [0]):
            d.line('F2FFFF',11,(x+dx,y),(x+dx,y*4.25),a=f)
        atom(d,x,4.25*y,1,.84*f)
    for j in range(6):atom(d,-302+121*j,41*(-1)**j)

def khung2(img,add,u,D):
    with vector_layer(img) as d:
        paper(d,u)
        if u<11.45:
            light(d,822,741,'FFCF57',488,382,.92)
            d.oval('FFFBA7/FFBA3F',822,742,91)
            for j in range(4):
                with d.group(822,742,r=2.23+.18*j):
                    d.line('FFDE7A',7,(110,0),(530,0),a=.61*ease(u,7+j*.25,8.5+j*.3))
            stamp(d,leaf,545,1112,1.55,r=.04*sin(u))
            g=ease(u,5.7,7.58)
            with d.group(366+g*170,740+348*g,s=1.09-.7*g,r=-.45*g):
                d.line('E9EFFF',14,(-98,0),(98,0))
                for j in [-1,0,1]:atom(d,j*98,0,int(j!=0))
            light(d,522,1080,'E2FF5A',279,172,.79*ease(u,7.58,9.3))
            stamp(d,sugar,543,1040,ease(u,9.34,10.73)*.95)
        else:
            stamp(d,plant,532,812,.56)
            with d.group(540,1218,s=1+.048*sin(u*1.4),r=.12*sin(u)):glucose(d,u)
    if 5.3<u<6.73:caption(img,'CO₂',360,646,44)
    if u>13:caption(img,'Glucose  ·  lược bỏ hydro',540,1536,37)
