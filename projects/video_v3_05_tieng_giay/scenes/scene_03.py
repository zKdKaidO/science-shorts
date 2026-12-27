from .studio import *
from .sneaker import sneaker
from .contact import pane,footprint

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        lab(d,u)
        if u<11.78:
            z=1-ease(u,5.66,8.54)
            x=520-213*z
            y=1029-49*(1-z)
            pane(d,523,y)
            if z>0:
                with d.group(1180*(1-z),y):
                    d.rect("E79A58/B26538/542934",0,-20,1080,230)
                    d.rect("FFE8BE",0,-20,1080,5)
                    for n in range(5):
                        d.rect("592C29",185*n+39,-16,6,226,.74)
                    for n in range(19):
                        d.line("4B2E31",2,(n*59,19+n*9),(n*65+143,12+n*9),a=.48)
            dark(d,x,y,420,43)
            stamp(d,sneaker,x,y,s=.87+.67*z+.045*sin(u*.98))
            glow(d,549,y,235,47,AQUA,.34+.30*sin(u*6.5))
            sight=ease(u,8.8,10.5)
            yy=1186+410*(1-sight)
            if u>7.23:
                lens(d,524,yy,.81)
                d.shape("60D9E1",(238,y),(787,y),(555,yy+4),(498,yy+4),a=.29*sight)
                d.line("A7FAF8",4,(238,y),(524,yy+4),(787,y),a=.54*sight)
        else:
            zoom=1+.23*ease(u,11.78,14.5)
            with d.group(526,973,r=-.26,s=zoom):
                stamp(d,footprint,0,0,a=.22+.78*ease(u,12.79,14.92))
                glow(d,370*sin(u*2),0,113,209,AQUA,.29)
            for i in [-1,1]:
                for j in [-1,1]:
                    d.line("71DEEB",4,(514+i*404,982+j*229),(514+i*437,982+j*229),(514+i*437,982+j*191),a=.73)
        glow(d,541,1021,899,853,AQUA,.47*exp(-95*(u-11.78)**2))
