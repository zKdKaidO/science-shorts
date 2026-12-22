from .art import *

def khung2(img,add,u,D):
    with vector_layer(img) as d:
        top=sea(d,u)
        more=ease(u,18.6,20.51)
        low=top+(4+more)*136
        bed(d,low)
        q=ease(u,2.48,3.84)+ease(u,6.46,9.65)+2*ease(u,11.6,14.21)
        if u<18.56:
            y=top+272*(2-abs(q-2))
            ray(d,(540,top),(540,max(y,low if q>=2 else top)),C,7)
            if q>=2:ray(d,(540,low),(540,y),Y,8)
            ping(d,540,y,1,q>=2)
        else:
            for j in [-1,1]:
                x=540+42*j
                ray(d,(x,top),(x,top+544),C if j==-1 else Y,6)
                ray(d,(x,top+544),(x,low),'FF7649',10)
                if more>.01:ping(d,x,top+544+136*more*(1-u%1 if j==1 else u%1),.45,j==1)
            i=np.arange(23)
            dots(d,'FFE6A1',338+i*18,top+544,4)
            q+=ease(u,23.26,24.55)
        d.oval('081934/123956',253,1075,131)
        d.line('92F2FF',6,*[(253+122*cos(i*tau/60),1075+122*sin(i*tau/60)) for i in range(61)])
        for i in range(20):
            a=i*pi/10
            d.line('CAFFFF',4,(253+100*cos(a),1075+100*sin(a)),(253+113*cos(a),1075+113*sin(a)))
        a=q*tau/5-pi/2
        d.line(Y,7,(253,1075),(253+99*cos(a),1075+99*sin(a)))
        d.oval('FFFFFF',253,1075,10)
    note(img,('%0.1f s'%q).replace('.',','),251,1263,54)
    if 5.42<u<6.89:note(img,'1,5 km',803,1100,52)
    if u>=20.36:note(img,'+750 m',780,1460,46)
    if u<18:label(img,'Phát chậm  ·  thời gian trên đồng hồ',530,1500)
