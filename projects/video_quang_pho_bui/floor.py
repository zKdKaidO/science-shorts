"""Sàn gỗ, bụi và đầu hút. Hai trạng thái dùng chung vị trí mọi hạt."""
from .art import *
@lru_cache(None)
def boards():
    rng=np.random.default_rng(934)
    y,x=np.mgrid[:1920,:1080].astype('f')
    X=x+.36*y
    Y=y-.36*x
    def noise(w,h):
        return cv2.resize(rng.normal(0,1,(h,w)).astype('f'),(1080,1920),interpolation=cv2.INTER_CUBIC)
    warp=X+12*np.sin(Y*.006)+5*noise(7,5)+1.6*noise(17,12)
    grain=4*np.sin(warp*.19)+3*np.sin(warp*1.29)+8*noise(130,6)+2*noise(540,23)
    grain+=6*noise(5,5)+rng.normal(0,3,y.shape).astype('f')
    grain+=np.where(X%320<4,-45,np.where(X%320<7,19,7*np.sin(X//320*41)))
    hue=(137+grain)*(.48+.52*np.exp(-((x-375)**2+(y-573)**2)/590000))
    floor=hue[:,:,None]*[1,.725,.50]
    beam=np.clip((y-192+.35*x)/550,0,1)*np.clip((1340-y-.14*x)/265,0,1)
    beam*=.55+.45*np.exp(-((y-852)**2)/99000)
    off=art(floor)
    on=art(floor*(1-.74*beam[:,:,None])+((hue+46)*beam)[:,:,None]*[.13,1.02,.23])
    off,on=np.asarray(off.convert('RGB')).copy(),np.asarray(on.convert('RGB')).copy()
    for i in range(1450):
        r=rng.random()**6
        x,y=[int(k) for k in rng.integers(0,[1080,1590])]
        if i==0:x,y,r=510,800,1.45
        b=float(beam[y,x])
        l=int(1.7+r*4.9)
        dx=int((x-818)*.044*r)
        z=on[y,x].astype(float)
        if i%31:
            cv2.line(on,(x,y),(x+dx,y-int(1+30*r)),tuple(z*(1-b*.72)),max(1,l-2),16)
            cv2.ellipse(on,(x,y),(l,max(1,int(l*.68))),i*109,0,360,tuple(z*(1-b)+b*np.array([160+93*r,255,105+131*r])), -1,16)
            cv2.circle(off,(x,y),l//2,tuple(float(k)*1.19 for k in off[y,x]),-1,16)
        else:
            fiber=np.array([(x+j,y+int(sin(.072*j)*10+j*cos(i)*.89)) for j in range(-24,26)],'i')
            cv2.polylines(on,[fiber-[0,9]],False,tuple(z*(1-b*.76)),2,16)
            cv2.polylines(on,[fiber],False,tuple(z*(1-b)+b*np.array([163.,253.,123.])),2,16)
    return art(off),art(on)

def head(d,x,y,s,b):
    with d.group(x,y,s=s,r=.06):
        glow(d,0,14,584,258,'100916',.95)
        d.rect('333345/9497af/25213a',-396,-134,792,257)
        d.rect('111523/36374c',-420,-114,840,212)
        d.rect('305280/6282b7/172943',-350,-127,700,127)
        for i in range(10):
            x1=-345+i*69
            d.shape('652239/fe7368/7b2541',(x1,-127),(x1+26,-127),(x1+61,-102,x1+59,-27,x1+30,0),(x1,0),(x1+32,-32,x1+30,-95,x1,-127))
        d.rect('c8ecff',-348,-108,693,27,a=.36)
        d.rect('414555/c3cad5/393745',-401,-149,802,24)
        for i in [-1,1]:
            with d.group(i*377,0):
                d.rect('303146/8f97ab/1a1a27',-39,-140,78,238,k=1)
                d.oval('101726',0,58,18)
                d.oval('667695',0,58,9)
        d.rect('667082/1a1a2a/080912',-335,1,670,128)
        d.oval('8995ad/141322',0,104,155,103)
        d.rect('121326/79798b/1d1b36',-106,93,212,195,k=1)
        d.rect('1f1320/eab977/6d3e19',-77,279,154,870,k=1)
        for y1 in (117,141,165,189,213):
            d.rect('11112a',-108,y1,216,9,a=.72)
        d.rect('15152a',237,-180,100,97)
        d.rect('93e7c2',248,-182,77,23)
        glow(d,286,-180,182,120,'46ff28',b)
        d.rect('dcffb8',250,-185,73,15,a=b)
def view(img,t,z,b,show=True):
    off,on=boards()
    for im,a in ((off,1),(on,b)):
        if a:blit(img,im,540+30*(z-1),960+160*(z-1),a,z)
    with pen(img) as d:
        if show:head(d,502,1584+165*(z-1)-23*t,z*.94,b)
        glow(d,533,1370,910,345,'0b0910',.73)
    credit(img,'Minh họa',1,1147)
