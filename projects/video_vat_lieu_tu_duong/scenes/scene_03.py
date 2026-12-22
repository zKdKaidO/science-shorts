from .art import *

def cell(d):
    for r,c in [(487,'9DF9CB/0A867E'),(464,'0C444B'),(452,'43A98B/0E6563/07283C')]:
        d.oval(c,0,0,r,r*.82,k=2)
    i=np.arange(113)
    dots(d,'B3FFCB',474*np.sin(i*tau/113),389*np.cos(i*tau/113),7,.84)
    dots(d,'699AB3',np.sin(i*72)*np.cos(i)*390,np.cos(i*72)*np.cos(i)*340,4+i%8,.61)

def enzyme(d):
    for j in range(13):
        d.oval('E2CDFF/865BD6/39197D',66*sin(j*.4+.73),-66*cos(j*.4+.73),36+13*cos(j*4),k=2)

def khung3(img,add,u,D):
    with vector_layer(img) as d:
        paper(d,u)
        if 5.09<u<9.04:
            d.oval('FFB43C/EF553D',540,1382,269,31)
            for x in (229,839):d.oval('5792A1/153344',x,1074,114,44)
            d.rect('BCE1E1/6595A3/15293D',233,970,614,348,k=1)
            d.oval('BCD8DD/2F5768',540,1312,307,46)
            d.oval('FAFFFF/2D788A',540,963,312,70)
            d.oval('194759',540,964,295,58)
            d.oval('FEF8D9/D5EEEF',540,974,261,43)
            stamp(d,sugar,543,921,1.17)
            if u>6.7:
                d.line('FF674F',27,(185,1403),(871,758))
        else:
            stamp(d,cell,540,1064,.75+.25*ease(u,1.2,4))
            for j in range(3):
                x=270+j*267;y=1048+65*cos(j*3.14)
                stamp(d,enzyme,x,y,1+.08*sin(u*4+j),r=.3*cos(u+j))
            q=min(1,u*.21) if u<5 else (u-9)/10
            for j in range(5):
                a=max(0,min(1,1.35*q-j*.063))
                x=159+762*a
                y=1048+65*cos((x-270)/267*pi)
                light(d,x,y,'FFE27A',65,61,.74)
                d.oval('FFF6AF/FF963D',x,y,21,k=2)
    if u>9.1:caption(img,'Bên trong tế bào  ·  minh họa',540,1540,39)
