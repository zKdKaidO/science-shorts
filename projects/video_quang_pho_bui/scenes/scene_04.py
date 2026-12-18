from ..art import *

def vial(d,x,y,s,level):
    with d.group(x,y,s=s):
        glow(d,0,175,172,42,'020914',.96)
        d.rect('4a758d/a1d6e7/364e6e',-101,-146,202,293,a=.45,k=1)
        d.oval('46667b/86b0b9/244153',0,147,101,31)
        d.oval('293b4a',0,144,89,20)
        h=130*level
        if level>.01:
            d.rect('746864/bea587/544044',-89,144-h,178,h,k=1)
            d.oval('e4c09a/a99079',0,144-h,89,24)
            for j in range(63):
                d.oval('584036' if j%2 else 'f4d1ab',(53*j*j+23*j)%152-76,144-h+(j*67+3*j*j)%23-11,2,a=.6)
        d.oval('8eaabd/293548',0,-146,101,28)
        d.rect('344b52/93acbc/24374b',-73,-209,146,66,k=1)
        d.oval('bdd1dd/8caac7',0,-206,73,16)
        d.oval('152a39',0,-206,63,12)
        for xx,w in [(-93,5),(-81,14),(80,7),(96,3)]:
            d.rect('e2fdff/91bccb',xx,-143,w,285,a=.52)
        for i in range(6):d.rect('ffffff',40,-90+i*23,31 if not i%2 else 17,3,a=.84)
        d.rect('e9e8dc/c0c7ca',-66,-83,96,81)
        d.rect('276578',-66,-83,96,13)
        d.line('123746',8,(-38,-56),(-17,-37),(4,-56))
        d.line('123746',8,(-17,-37),(-17,-14))
        cap=E(level,.87,1)
        if cap:
            with d.group(0,-338+108*cap):
                d.rect('532e1c/fcbd59/b85127',-86,-31,172,71,k=1,a=cap)
                d.oval('ffce71',0,-31,86,16,a=cap)
                for i in range(21):d.rect('431b11',-82+i*8, -19,3,53,a=.46*cap)
def khung4(img,add,u,D):
    if u<3.38:
        mercury(img,u,303+65*E(u,0,3.45),747+40*E(u,1,3.5))
        veil(img,E(u,2.99,3.38))
        return
    bg(img,u)
    fill=E(u,3.61,6.16)
    spread=E(u,6.89,7.94)
    seal=E(u,9.38,10.07)
    with pen(img) as d:
        bench(d,954)
        for dx in (-1,1):
            if spread:vial(d,524+dx*291*spread,771,.96*spread,1)
        vial(d,524,766+30*(1-spread),1.29-.22*spread,fill)
        if 3.64<u<5.39:
            for i in range(69):
                q=((u-3.51)*1.7+i*.61803)%1
                d.oval('d7c19b',524+24*sin(351*i+17*q),366+q*155,2+i%4,a=win(u,3.59,5.39))
        if seal:
            with d.group(520,746,s=seal):
                glow(d,0,0,420,380,'071421',.92)
                ring(d,0,-50,57,GOLD,18,1,pi,2*pi)
                d.rect(GOLD,-66,-51,18,61)
                d.rect(GOLD,48,-51,18,61)
                d.rect('ffe09c/f0a543',-99,-9,198,130)
                d.oval('472e14',0,41,16)
                d.rect('472e14',-7,43,14,44)
    title(img,'[MERCURY Y]',1-E(u,9.22,9.47),279)
    title(img,'CÔNG THỨC [BÍ MẬT]',E(u,9.57,9.93)*(1-E(u,D-.36,D-.1)),313)
    word(img,'Mẫu mô phỏng tạo trên Trái Đất',522,1070,39,WHITE,1-seal)
    credit(img,'Minh họa theo mô tả của ESA và DLR')
    veil(img,1-E(u,3.38,3.68))
