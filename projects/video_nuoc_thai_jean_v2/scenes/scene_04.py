from .helpers_a import (
    E,
    PD4,
    bubble,
    cap,
    cell,
    cos,
    dots,
    draw_formula,
    dust,
    ink,
    mint,
    nose,
    np,
    oxygen,
    pill,
    put,
    red,
    sea,
    sin,
    snow,
    sun,
    tag,
    vector_layer,
)


def khung4(img,add,u,D):
    sea(img,u,.9)
    z=E(u,8.12,9.84)
    with vector_layer(img) as d:
        dust(d,u)
        if u<12.17:
            d.shape('946555/553647/0c182c',(0,911),(454,802,649,1001,1080,807),(1080,1930),(0,1930))
            i=np.arange(91)
            dots(d,'e69762',(i*132+37*np.sin(i*65))%1080,943+(i*73+64*np.cos(i))%290,4+13*np.sin(i)**2,.48,7)
            for j in range(3):
                a=E(u,.7+j*.36,1.97+j*.36)
                cell(d,u+j,212+j*322,937-190*a+32*sin(j*13+u*2),.96,.43*cos(j*17+u),True)
            if u<6.55:
                for j in range(12):
                    p=(u*.67+j*.37)%1;x=215+j%3*320+64*cos(j*17+u*2)
                    d.oval('91e0fd',x,400+304*p,11,a=(1-p)*E(u,2.76,3.16))
                    if u>4.39:
                        bubble(d,x,700-300*p*E(u,4.38,4.92),31-9*p,sun,1-p)
            else:
                for i in range(26):
                    h=E(u,6.55+i*.035,8.4+i*.036)
                    d.oval('ffb772',89+38*i,943-173*h+29*sin(i+u),17,a=1-z)
                    bubble(d,94+38*i,509+234*h+39*sin(i-u),21,sun,1-z)
                if z:
                    for i in range(24):
                        d.oval('101525/040811',50*i,890+60*sin(i*9+u)-154*z,
                               (171+43*cos(i+u))*z,(208+79*cos(i*4+u))*z,.88)
                    d.rect('050815',0,880,1080,1100,.9*z)
                    i=np.arange(95)
                    p=(i*.837+u*.55)%1
                    dots(d,'01020a',i*277%1080+17*np.sin(i+u),428+481*p,4+11*np.cos(i)**2,.84*z)
        else:
            off=E(u,14.15,14.93)
            put(d,nose,682,759,1.06)
            for j in range(19):
                k=(u*.56+j*.24)%1
                x=84+k*663;y=941-308*k**4+85*sin(j*14+u)*(1-k)
                bubble(d,x,y,(14+17*cos(j)**2)*(1-.67*k),sun,1-k*.57)
            for j in range(3):
                k=(u*1.49+j*.33)%1
                with d.group(698,615,s=.48+.81*k):
                    d.line('edff6b',13,(-122,-27),(0,-155,127,-27),a=(1-off)*(1-k))
            for j in [-1,1]:
                d.line(red,23,(701-87,623-j*87),(701+87,623+j*87),a=off)
    if u<6.55:
        oxygen(img,0,1-E(u,2.46,2.78))
        tag(img,'SULFATE',540,377,292,mint,E(u,2.81,3.17)*(1-E(u,4.38,4.75)))
        tag(img,'KHÍ H₂S',540,377,280,sun,E(u,4.38,4.75))
    elif u<12.17:
        tag(img,'SẮT TRONG BÙN',540,349,465,sun,1-z)
        tag(img,'KẾT TỦA FeS',540,349,398,snow,z)
        with vector_layer(img) as d:pill(d,ink,540,1095,863,133)
        draw_formula(img,r'Fe^{2+}+H_2S\rightarrow FeS(s)+2H^{+}',540,1095,
                     box=(130,1030,950,1160),size=64,color='#ffedbb')
    else:
        tag(img,'H₂S NỒNG ĐỘ CAO',540,326,501,sun)
        tag(img,'VẪN ĐỘC',540,1159,298,red,E(u,16.63,17))
    cap(img,u,PD4)
