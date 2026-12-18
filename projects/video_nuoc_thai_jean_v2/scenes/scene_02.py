from .helpers_a import (
    E,
    PD2,
    bubble,
    cap,
    cos,
    desk,
    dust,
    flash,
    grain,
    ink,
    jeans,
    mint,
    outlet,
    put,
    rice,
    sea,
    sin,
    sun,
    tag,
    tau,
    vector_layer,
    yarn,
)


def khung2(img,add,u,D):
    desk(img,u,1) if u<10.64 else sea(img,u)
    with vector_layer(img) as d:
        dust(d,u)
        if u<3.75:
            put(d,rice,540,818+955*E(u,3.34,3.78),1.12)
            put(d,grain,540+37*cos(u*2),525+30*sin(u*3)-450*E(u,3.27,3.77),2.28,-.42+u*.18)
            flash(d,688,452,1+.3*sin(u*6))
        elif u<7.86:
            with d.group(540,780,r=-.28+.18*E(u,5.3,7.7),s=.61+.52*E(u,3.75,4.55)):
                put(d,yarn,(u*170)%69-77,0)
                for y in [-1,1]:
                    for i in range(12):
                        x=i*120-740+(u*170)%120
                        h=1-E(u,5.33+i*.076,5.9+i*.076)
                        d.line('8acddd',4,(x,y*60),(x+44,y*(83+57*h),x+74,y*(86+89*h)),a=h)
                w=1480*E(u,5.22,6.85)
                d.rect('fff3cc/ffde9c/ffcb68',-740,-113,w,226,.37)
                for j in [-1,1]:d.rect('fff1c2',-740,j*116,w,13)
                put(d,grain,-740+w,-119,1.15,.2)
        elif u<10.64:
            with d.group(540,766,s=.73+.27*E(u,7.86,8.32)):
                for c,r in [('b4e5de/59839d',394),(ink,367),('56839d/cee7de',330),('0b345c/1ca6c4',299)]:
                    d.oval(c,0,0,r)
                put(d,jeans,49*cos(u*4),60*sin(u*4),1.18,(u-7.9)*3.9)
                for i in range(17):
                    a=tau*i/17+u*2
                    z=E(u,8.57+.049*i,9.53+.049*i)
                    put(d,grain,(141+128*z)*cos(a),(141+128*z)*sin(a),.39*z,a)
                    if i%2:bubble(d,263*cos(a+.2),263*sin(a+.2),17)
                d.line('ffffff',28,(-253,-27),(-229,-192,-67,-241),a=.55)
        else:outlet(d,u,True)
    tag(img,'TINH BỘT',540,313,290,sun,1-E(u,3.2,3.6))
    tag(img,'SỢI VẢI',540,416,235,mint,E(u,3.75,4.06)*(1-E(u,5,5.25)))
    tag(img,'LỚP HỒ',540,416,235,sun,E(u,5.28,5.78)*(1-E(u,7.55,7.86)))
    cap(img,u,PD2)
