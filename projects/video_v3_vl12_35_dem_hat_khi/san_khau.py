from .vat_dung import (sin,cos,pi,atan2,sqrt,ease,frame,arrow,arc,bead,shade,socket,lamp,therm,mix,bounce,INK,ICE,GOLD,TEAL,RED,AZURE,CHROME,BRONZE,EGG,W)

from .vat_dung import jar

def card(d,tag,n,x,y,mag=1,a=1):
    with d.group(x,y,s=mag):
        d.rect(INK,-50,-51,109,122,a=.74*a)
        d.rect('FFF9DB/EAC67D',-54,-59,108,118,a=a)
        d.rect('FFFCDE',-48,-53,96,106,a=a)
        for dx,dy in [(-36,-40),(36,40)]:d.oval('BCA57F',dx,dy,5,a=a)
    tag(n,x,y,round(mag*68),INK,a)

def gas(d,u,x,y,n,s=1,base=85,pack=0):
    with d.group(x,y,s=s):
        jar(d,-147,-155,294,310,base)
        for j in range(16):
            X=mix(-117+234*bounce(.75*u+j*1.78),-90+60*(j%4),pack)
            Y=mix(-127+254*bounce(.34*u+j*3.07),-105+70*(j//4),pack)
            bead(d,X,Y,15 if n==0 else 18,AZURE if n else GOLD)
        for xx in [-112,112]:
            d.rect(BRONZE,xx-17,-198,34,40)
            d.rect(INK,xx-26,-203,52,12)
        d.line(ICE,3,(-96,-192),(96,-192))

def scene(d,r,tag,k,u,D):
    if k in (1,3,5,6):
        for n,x in enumerate([290,770]):
            move=0 if k!=5 else r('ghép đôi',.6,1.45)
            gas(d,u,x,867,n,pack=move)
            col=AZURE if n else GOLD
            if k==1:
                tag('300 K  ·  100 kPa',x,622,31,ICE)
                tag('N₂' if n else 'He',x,763,46,col,r('nitơ',.43) if n else r('helium',.35))
                tag('1 L',x,952,36,EGG,r('một lít',.27))
                a=r('nhìn cân',.66) 
                tag('1,12 g' if n else '0,16 g',x,1076,48,TEAL,a)
            if k==3:
                for j,(s,yy,word,f) in enumerate([('300 K',704,'ba trăm kelvin',.42),('100 kPa',850,'một trăm kilôpascal',.59),('1 L',990,'Thể tích',.69)]):
                    a=r(word,f)
                    d.rect(INK,x-114,yy-35,228,70,a=a*.93)
                    tag(s,x,yy,47,TEAL,a)
                    if n==0:tag('=',530,yy,49,GOLD,a)
                tag('N₂' if n else 'He',x,1076,53,col)
            if k==5:
                tag('2,4 × 10²²',x,607,48,col,r('hai phẩy bốn',.36))
                tag('0,0401 mol',x,1076,41,TEAL)
            if k==6:
                a=r('hai mươi tám',.33) if n else r('bốn gam',.18)
                tag('28 g/mol' if n else '4 g/mol',x,599,49,col,a)
                b=r('một phẩy mười hai',.91,.45,-.25) if n else r('không phẩy mười sáu',.77,.45,-.25)
                tag('1,12 g' if n else '0,16 g',x,1076,47,TEAL,b)
        if k==1:
            q=r('Đặt thẻ',.88,1.13,-.3)
            for j,n in enumerate([1,2,7]):card(d,tag,n,530,(643,804,960+114*q)[j],.92 if n!=7 else 1+.3*q)
        if k==5:
            a=r('Thẻ số một',.88,.7,-.23)
            tag('=',530,862,67,GOLD,1-a)
            if a>.25:card(d,tag,1,530,685+172*a,a,a)
        if k==6:
            card(d,tag,7,530,1073,.96,r('Từng món',.49))
            arrow(d,430,595,620,595,EGG,7,r('hai mươi tám',.33))
        return
    if k==2:
        for n,x in enumerate((308,747)):
            x+=(1-2*n)*(-53)*(1-r('hạt',.17,2.6,-1))
            shade(d,x,1095,222)
            d.rect('B59872/87623B',x-179,656,358,432)
            d.rect('DFCFAC/B99769',x-170,670,340,400)
            count=0
            for j in range(12):
                xx=x-120+80*(j%4)
                yy=737+134*(j//4)
                d.oval('4F3226/977959',xx,yy,38,57)
                t=r('trứng gà' if n else 'trứng cút',.55 if n else .46,.53,-.4+.32*j)
                if t>.01:
                    count+=int(t>.88)
                    with d.group(xx,yy-53*(1-t),s=(.67 if not n else 1)*t):
                        d.oval('FFF4D2/D8A770/996442',0,0,35,51,k=2)
                        d.oval('FFF8DB',-10,-15,10,17,k=3)
                        if not n:
                            for h in range(8):d.oval('593528',24*cos(j+h*2.75),sin(j+h*4)*31,5,3,a=.81)
            tag(count if count else '?',x,594,60,EGG)
        return
    if k==4:
        gas(d,u,241,863,0,.81,0,r('từng nhóm',.06))
        t=r('một phần nghìn',.68,1)
        tag('He',236,619,59,GOLD)
        tag('1 L' if t<.5 else '0,001 m³',243,1063,41,ICE)
        tag('p × V' if t<.45 else '100 000 × 0,001',678,751,47,GOLD)
        d.line(EGG,5,(453,808),(913,808))
        tag('R × T' if t<.45 else '8,314 × 300',678,866,46,ICE,r('chia cho',.31))
        tag('≈ 0,0401 mol',674,1012,54,TEAL,r('Tính ra',.85))
        return
    if k==7:
        a=r('Kéo sang',.57,1.5)
        x=333+389*a
        for h,xx in enumerate((333,722)):
            scale=.46+.54*(a if h else 1-a)
            with d.group(xx,854,s=scale):
                if h:d.rect(CHROME,-91,-17,182,34)
                for m in ([-79,79] if h else [0]):bead(d,m,0,74 if h else 98,AZURE if h else GOLD)
            tag('N₂' if h else 'He',xx,596,59,AZURE if h else GOLD)
        sign=1-2*a
        d.line(BRONZE,54,(x+154*sign,991),(x+268*sign,1112))
        d.oval(TEAL,x,854,193,a=.09)
        arc(d,CHROME,x,854,201,w=21)
        arc(d,ICE,x,854,176,w=8,start=3.72,span=.95,a=.75)
        card(d,tag,2,526,605,.76,r('Số hai',.12))
        return
    for j,(x,n) in enumerate([(239,7),(533,1),(815,2)]):
        shade(d,x,1123,144)
        d.rect('B77F49/935724/583B2F',x-125,912,250,201)
        d.rect(BRONZE,x-132,903,264,19)
        if not j:
            d.rect(CHROME,x-95,754,190,149)
            d.rect(INK,x-81,813,162,68)
            tag('g',x,843,48,TEAL)
            d.rect(BRONZE,x-113,725,226,36)
            bead(d,x,668,58,GOLD)
        else:
            bead(d,x,641,53,GOLD)
            d.rect(CHROME,x-60,789,120,20)
            for m in (-58,58):bead(d,x+m,799,54,AZURE)
            if j==1:arc(d,EGG,x,799,123,69,4)
            else:
                for m in (-58,58):arc(d,EGG,x+m,799,56,60,4,a=r('từng nguyên tử',.72))
        q=r('Đặt nốt',.24,1.2) if j==2 else 1
        card(d,tag,n,x,1009+114*(1-q),1.16)
        lamp(d,x,909,11,TEAL,r(['Cân lên','hòa','lại gấp đôi'][j],[.54,.63,.78][j]))

def draw(img,k,u,D):
    frame(img,k,u,D,scene,0)
