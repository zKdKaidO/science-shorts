from .art import *

def khung2(img,add,u,D):
    with vector_layer(img) as d:
        sky(d,u)
        z=ease(u,7.36,8.4)
        with d.group(530,1045+125*z,s=.9+.11*ease(u,0,2)+.43*z):
            d.oval('031332',15,38,442)
            for r,c in [(431,'FDFFF6/BBD6DF/729DB9'),(410,'215476'),(402,'EDF7F7/B8DEED'),(339,'618AA5/EFF6FF'),(308,'EBF6FD/9BC3D8')]:
                d.oval(c,0,0,r)
            w=1-ease(u,3.6,5.95)+z
            d.oval('46CBEA/168DC2/094674',0,0,307*w,300*w,.83)
            d.oval('B6FFFF',-110*w,-153*w,75*w,15*w,.58)
            for j in range(13):
                r=8+j%4*3;x=165*sin(j*4)+18*sin(u+j);y=167*cos(j*5)+22*cos(u*1.2-j)
                with d.group(x*w+170*sin(j*4)*(1-w),y*w+170*cos(j*5)*(1-w),r=j+.14*u*w):
                    d.shape('DFAC72/643C35',(-r,0),(0,-r),(r,-r*.4),(r*.81,r*.62),(-.5*r,r))
            i=np.arange(39)
            beads(d,(125+(i*79)%116)*np.cos(i*8)+w*12*np.sin(i+u),(123+i%10*11)*np.sin(i*8)+w*11*np.cos(i+u),np.full(39,5.+z*ease(u,13,18)*4))
            if 3<u<6:evap(d,u,0,-30,176,366,sin(pi*(u-3)/3))
    if u>8:label(img,'Mẫu nước sông  ·  phóng đại',525,1575)
