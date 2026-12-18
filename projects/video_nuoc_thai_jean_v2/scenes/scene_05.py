from .helpers_b import (
    E,
    PD5,
    bubble,
    cap,
    cell,
    cos,
    dust,
    fish,
    garden,
    gills,
    halo,
    kelp,
    mint,
    oxygen,
    put,
    red,
    sea,
    sin,
    snow,
    sun,
    tag,
    vector_layer,
    word,
)


def khung5(img,add,u,D):
    inkdrop=E(u,1.83,4.72)
    sea(img,u,.7*inkdrop,.64*inkdrop)
    with vector_layer(img) as d:
        dust(d,u)
        if u<8.22:
            garden(d,u,1332)
            halo(d,539,278,417,'fff8b3',.75)
            d.oval('fffde6/ffcc56',540,280,101)
            for i in range(8):
                with d.group(540,280,r=(i-3.5)*.22+.054*sin(u)):
                    h=880-688*inkdrop
                    d.shape('fffbbd/edffcd',(7,75),(-26,126),(-66,h),(42,h),a=.17)
            for i in range(5):put(d,kelp,36+i*221,1301,.91+.21*sin(i*12),.12*sin(i+u))
            for i in range(15):
                w=(i*.145+u*.39)%1
                bubble(d,142+i*169%806+19*sin(i+u*4),997-569*w,24-9*w,a=(1-w)*(1-E(u,4.63,6.33)))
            if inkdrop:
                d.rect('2c1a83/130e64',-10,442,1100,482*inkdrop,.84)
                for i in range(13):
                    d.oval('171875/362698',i*96,461+422*inkdrop,133,inkdrop*(140+60*cos(7*i+u*2)),.63)
            d.line('a5eff9',8,(0,443),(297,399,711,478,1080,417))
        elif u<11.95:
            garden(d,u)
            a=E(u,8.47,9.14)
            fish(d,u,577+61*a,807+96*a+24*cos(u*3),1.21,.14,1)
            gy=919+24*cos(u*3)
            d.line(snow,7,(500,761),(733,gy),a=a)
            d.oval(red,733,gy,20,a=a)
            gills(d,u,a)
        else:
            cell(d,u,289,756,.98,-.28+.14*sin(u*4))
            put(d,kelp,668,967,.89,.1*cos(u*3))
            for j in range(6):
                p=(u*.65+j/6)%1
                bubble(d,315+25*sin(p*11),474+224*p,24*(1-p*.77))
            a=E(u,13.36,14.23)
            d.oval(sun,760,535,69)
            d.oval('372a97',754,614,152,66,a)
            for j in [-1,1]:d.line(red,16,(705,612-j*55),(812,612+j*55),a=a)
    if 8.22<=u<11.95:
        tag(img,'MANG CÁ   /   MINH HỌA',540,313,585,snow,E(u,8.37,8.9))
        word(img,'Thí nghiệm trên cá ngựa vằn',540,1162,36,mint)
    if u>=11.95:
        oxygen(img,4.1-3.76*E(u,11.95,15.61))
        word(img,'Tiêu thụ',285,1052,47,sun)
        word(img,'Giảm bổ sung',754,1052,44,red,E(u,13.37,13.93))
    cap(img,u,PD5)
