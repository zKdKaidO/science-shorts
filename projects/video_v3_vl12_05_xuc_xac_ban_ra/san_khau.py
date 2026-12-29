"""Một ván có thể đếm lại. Bản lắc riêng ở lượt chốt dùng một gieo mới."""
from core.visual import Surface,surface,vector_layer,ease
from core.engine import text,blit,F_B
from math import sin,cos,pi
from pathlib import Path
from random import Random
r=Random(1435)
ids=list(range(120))
B=[[1+i%5 for i in ids]]
after=[]
for j in range(8):
    q=[r.randint(1,6) for _ in ids]
    ids=[i for i,val in zip(ids,q) if val!=6]
    B.append(q)
    after.append([i for i in q if i!=6])
assert [len(i) for i in after]==[100,85,69,58,49,40,32,28]
assert [a[0] for a in B[1:]]==[3,5,3,5,1,4,4,5]
r=Random(19)
Z=[r.randint(1,6) for _ in range(120)]
assert Z[0]==6
B+=after+[Z]
ledger=[]
for data in B:
    for i in range(0,120,8):
        ledger.append(hex(sum(n<<(j*4) for j,n in enumerate(data[i:i+8])))+'u')
s=(Path(__file__).parent/'tray.frag').read_text(encoding='utf8')
s=s.replace('#define LEDGER','const uint table_['+str(len(ledger))+']=uint[]('+','.join(ledger)+');')
tray=Surface(s)
iv='fff6d9'; gold='ffd858'; ice='97ffe9'
def card(im,x,y,label,k=1.,size=53,col=iv):
    if k<.02:return
    for dx,dy,c in [(2,3,'0a1824'),(0,0,col)]:
        blit(im,text(label,F_B,size,tuple(bytes.fromhex(c))),x+dx,y+dy,a=k)
def small(d,x,y,s,n,col):
    d.rect('172929',x-s-3,y-s-1,2*s+6,2*s+7)
    d.rect(col,x-s,y-s,s*2,s*2)
    for j in range(2):
        for l in range(3):
            if (n==6 or (n>=4 and l!=1) or (n>=2 and j*2==l and n<4)):
                d.oval('27313f',x+(j-.5)*s,y+(l-1)*s*.57,s*.16)
    if n%2:d.oval('27313f',x,y,s*.16)
def draw(im,k,u,D):
    def e(t,w=.52):return ease(u,t,t+w)
    # row 0 initial, 1..8 just rolled, 9..16 kept, 17 separate new first roll
    row=0;shake=pick=show=dim=0.;mark=1.;bright=1.;ten=0;bill=''
    x,y,size,theta=0.,0.,0.,0.
    if k==1:
        mark=e(3.6,.93)
        if u>=6.31:bill='120'
    if k==2:
        row=int(u>=5.17)
        shake=sin(pi*e(4.72,1.01));pick=e(8.39,2.2);show=e(7.46)
        bill='≈ 60' if u<4 else ('100' if u>10.51 else '120')
    if k==3:
        row=1;pick=1.;show=1.
        bill='100' if u<7.1 else ('120 / 6 = 20' if u<13.4 else '100 / 6 ≈ 17')
    if k in (4,6):
        start=1 if k==4 else 4
        times=[.05,3.26,5.48] if k==4 else [.08,2.2,4.6,6.04]
        q=sum(t<=u for t in times)
        row=start+8
        if q:
            j=start+q;t=u-times[q-1]
            shake=sin(pi*ease(t,.0,.82));pick=ease(t,1.03,1.58);show=ease(t,.49,.91)
            if t>.38:row=j
            if t>=1.59:row=j+8;pick=0.
            if (j==4 and t>=1.6) or k==6:ten=1
            bill=str(len(after[j-1] if t>=1.55 else after[j-2]))
        if k==4 and u>10.42:bill='58    ≈    60'
        if k==6 and u>10.9:bill='120   →   58   →   28'
    if k==5:
        row=12;ten=1;dim=e(.4,.8)
    if k==7:
        row=16;ten=1
        h=e(2.3,1.3)-e(12.7,1.2)
        x=243.5+270*h;y=614.5+226*h;size=1.+132*h;bright=1.-e(2.28,.3)+e(13.46,.4)
        theta=(e(4.3,5.6)*2.-e(10.42,2.06)*2.)*pi
        dim=h*.9
        if u>10.86:bill='1 / 6'
    if k==8:
        row=16 if u<4.6 else 0
        ten=int(row==16)
        show=e(8.6,.43)
        if u>8.48:row=17
        shake=sin(pi*e(4.28,1.19))+sin(pi*e(8.15,.83))
        if u>8.6:
            h=e(8.74,.57);f=e(10.2,1.)
            bright=1.-h;x=184.5+320*h;y=614.5+208*h+280*f;size=21.+94*h;theta=-pi*.5*h;dim=.91*h
            bill='6'
        else:bill='120' if u>4.72 else '28'
    surface(im,tray,row=int(row),spin=(float(shake),float(pick),float(mark),float(show)),op=(float(ten),float(bright),float(dim),0.),hero=(float(x),float(y),float(size),float(theta)),t=float(u))
    with vector_layer(im) as d:
        if k in (1,2,3,4,6,7,8):
            if k==8 and u>=8.65:pass
            else:
                d.line('1e1513',74,(447,541),(579,541))
                d.line('905830',65,(447,539),(579,539))
        if k in (2,3):
            for i in range(20):
                x1=46+32*(i//10);y1=644+(i%10)*46
                h=1. if k==3 else e(8.23+.079*i,.72)
                if h>.01:small(d,496+(x1-496)*h,860+(y1-860)*h,13.3*h,6,'ff6845')
        if k==5:
            for j,fv in enumerate([1,2,3,4,5,6]):
                xx=246+108*j;h=e(.25+j*.33)
                if h>.02:small(d,xx,785,46*h,fv,('90edd6' if j<5 else 'ff8264') if u>3.15 else iv)
            f=sum(e(11.04+.68*j,.51) for j in range(4))
            d.rect('365456',188,966,650,42)
            d.rect('ffc24d',188,966,650*(5/6)**f,42)
        if k==8 and u>11.45:
            d.rect('ffe7b3/ffedd2/f9cf89',204,579,252,149)
            d.rect('ffe7b3/ffedd2/f9cf89',547,579,252,149)
    if k==5:
        card(im,511,619,'5 / 6',e(4.03),67,ice)
        card(im,512,1082,'120 × (5/6)⁴ ≈ 58' if u>13.4 else '120 × 5/6',e(8.2),56,gold)
    if bill and k!=5:
        if k==8 and u>8.62:
            card(im,333,654,'≈ 60',e(11.45),63,'5b2b16')
            card(im,675,654,'?',e(11.45),68,'5b2b16')
        else:
            card(im,513,540,bill,1.,51,gold)
