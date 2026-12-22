from .art import *

def acid(d,t):
    # Skeleton of HOOC–CH2–CH2–COOH, with hydrogens on carbon omitted.
    for s in [-1,1]:
        with d.group(0,0,s=s,sy=s):
            light(d,245,-32,'FFBF44',226,280,ease(t,10.62,11.44)*(.72+.23*cos(t*5)))
            d.line('D2E4EF',16,(74,37),(214,-32),(338,42),(413,11))
            for a in [-11,11]:d.line('E6FFFF',10,(214+a,-32),(214+a,-160))
            atom(d,214,-32)
            atom(d,214,-160,1,.86)
            atom(d,338,42,1,.86)
            atom(d,413,11,2,.53)
    d.line('CAE1DE',18,(-74,-37),(74,37))
    for s in [-1,1]:atom(d,s*74,s*37)

def khung4(img,add,u,D):
    with vector_layer(img) as d:
        paper(d,u)
        if u<9.47:
            stamp(d,plant,540,1172,1.22+.05*sin(u))
            if u>4.52:stamp(d,sugar,223,753,ease(u,4.53,5.93)*.8)
            if u>6.85:stamp(d,jar,854,924,ease(u,6.85,7.72)*.46)
        elif u<14.73:
            with d.group(540,1054,r=.09*sin(u),s=.84+.14*ease(u,9.52,11.22)):acid(d,u)
        else:
            for j in range(-3,4):
                x=540+j*(147+68*(1-ease(u,14.8,17.6)))
                y=1100+94*sin(u+j*.85)
                if j>-3:d.line('E9F8F5',21,(lastx,lasty),(x,y))
                lastx,lasty=x,y
            for j in range(-3,4):
                x=540+j*(147+68*(1-ease(u,14.8,17.6)))
                y=1100+94*sin(u+j*.85)
                d.oval('FFF8B6/FCB63C/B65624' if j%2==0 else 'E0FFF5/2ED6BF/027981',x,y,65,54,k=2)
    if 3<u<9.47:caption(img,'EPA  ·  Hoa Kỳ  ·  2011')
    if 9.47<=u<14.73:caption(img,'Axit succinic  ·  mô hình giản lược')
    if u>=14.73:caption(img,'Sơ đồ chuỗi polymer')
