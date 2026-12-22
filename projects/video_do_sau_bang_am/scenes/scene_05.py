from .art import *

def terrain(z):
    x=np.linspace(-1,1,37)
    h=120*np.sin(5*x+z*4)*np.cos(2.4*x-z*3)+170*np.exp(-18*(x-.49)**2-15*(z-.58)**2)
    return 540+x*(332+188*z),1132+552*z-h,h

def mesh(d,count):
    for j in range(count):
        x,y,h=terrain(j/28)
        d.line('95F7FF',2,*zip(x,y),a=.6)
        if j:
            for m in range(0,37,2):d.line('7CF5FA',2,(lastx[m],lasty[m]),(x[m],y[m]),a=.54)
        for left,right,col in [(-300,-48,'2596F3'),(-48,40,'20D5DE'),(40,95,'86FFAB'),(95,165,'FFE269'),(165,450,'FF7553')]:
            use=(h>=left)&(h<right)
            if np.any(use):dots(d,col,x[use],y[use],5.6)
        lastx,lasty=x,y

def khung5(img,add,u,D):
    with vector_layer(img) as d:
        top=sea(d,u,540,.5)
        sweep=ease(u,1.47,4.49)
        z=(u*.61)%1
        done=ease(u,9.78,17.73)
        x,y,h=terrain(0.)
        if done>0:
            with d.group(540,1120,s=1,sy=1,anchor=(540,1120)):
                stamp(d,mesh,0,0,a=min(1,done*4),args=(1+round(28*done),))
        for j in range(0,37,2):
            a=max(0,min(1,(sweep*20-abs(j-18))))
            if a:
                ray(d,(540,top),(x[j],y[j]),C,3,.51*a)
                light(d,x[j],y[j],Y,33,26,.8)
                d.oval(Y,x[j],y[j],8)
        if sweep>.02:
            dots(d,'D5FDFF',540+(x-540)*z*sweep,top+(y-top)*z,5)
    if u>12:label(img,'Địa hình minh họa',515,1630)
