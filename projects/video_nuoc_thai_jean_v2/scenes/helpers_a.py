from .. import visuals as G
from ..illustration import *

PD1 = G.cum(0.2, [
    "Thành phố [Hồ Chí Minh]",
    "vừa [cắt điện năm cơ sở] gây ô nhiễm:",
    "[ba xưởng giặt] quần jean",
    "và [hai xưởng xay rửa nhựa].",
    "Thấy nước thải [đen ngòm],",
    "ai cũng nghĩ tới [chất độc].",
    "Nhưng có một thứ trong đó",
    "vốn [ăn được],",
    "mà vẫn [giết được cả dòng kênh].",
])
PD2 = G.cum(0.2, [
    "Thứ đó là [tinh bột],",
    "cùng loại chất có trong [bát cơm].",
    "Trước khi dệt, [sợi vải jean]",
    "thường được [hồ tinh bột]",
    "cho cứng, khỏi đứt.",
    "Tới lúc [giặt],",
    "lớp hồ ấy [bị rửa trôi].",
    "Nước thải khi đó giống",
    "một [nồi cháo loãng] khổng lồ,",
    "đổ thẳng [ra kênh].",
])
PD3 = G.cum(0.2, [
    "[Vi khuẩn] gặp cháo thì ăn,",
    "[sinh sôi], và [thở].",
    "Chúng thở bằng chính [oxygen của cá].",
    "Mà nước vốn [rất nghèo oxygen]:",
    "một lít nước chỉ chứa",
    "khoảng [một phần ba mươi]",
    "so với một lít [không khí].",
    "Nên cá có thể chết",
    "mà [không hề trúng độc].",
    "Nó [chết ngạt].",
])
PD4 = G.cum(0.2, [
    "Hết oxygen, [một nhóm vi khuẩn khác]",
    "lên thay.",
    "Chúng thở bằng [sulfate]",
    "và nhả ra [khí mùi trứng thối].",
    "Khí này gặp [sắt] trong bùn",
    "thì tạo ra [chất màu đen].",
    "Nên kênh đen [không hẳn vì thuốc nhuộm].",
    "Còn khí ấy khi [quá đậm đặc]",
    "sẽ làm [mũi tê liệt]:",
    "hết ngửi thấy mùi,",
    "nhưng [không hề hết độc].",
])

def jeans(d):
    d.shape('437fcc/21469b/142852',(-116,-161),(116,-161),(146,160),(28,165),(0,-34),(-32,165),(-143,157))
    d.rect('183468',-116,-161,232,32)
    for j in [-1,1]:
        d.line(sun,4,(j*55,-126),(j*62,-69,j*114,-76))
        d.line(sun,4,(j*109,-129),(j*136,146),(j*32,152))
        d.rect('619bd9',j*63-6,-164,12,39)
    d.line(sun,4,(0,-119),(0,-56),(17,-68),(17,-118))
    d.oval(sun,0,-145,9)
    for i in range(11):
        d.line('76b1f4',3,(-106,i*20-86),(-48,i*20-109),a=.24)

def city(d):
    d.rect('454682/f58467/ffde88',-300,-200,1700,1100)
    halo(d,790,493,360,'ffe9a7',.83)
    d.oval('fff0b2/ffc261',790,493,145)
    for i in range(23):
        x=i*58-99;h=99+147*sin(i*43)**2
        d.rect('74466a',x,787-h,55,h,.58)
        if i%4==1:d.rect('74466a',x+24,701-h,4,95,.74)
        for j in range(2):d.rect('ffc682',x+6+j*22,800-h,12,62,.56)
    for i in [89,345,658,983]:
        d.rect('284660/132642',i-20,464,40,330,k=1)
        for j in range(3):d.rect('ff9362',i-20,467+35*j,40,14)
        d.rect(ink,i-24,460,48,11)
    for i in range(5):
        with d.group(10+212*i,850):
            d.shape('2a4c66/112139',(0,0),(0,-171),(204,-264),(204,0))
            d.line('142d46',19,(-7,-171),(210,-267))
            d.line('ffb05d',4,(0,-184),(210,-279))
            d.rect('4f6974',18,-139,164,126)
            for j in range(5):d.rect(ink,24+31*j,-133,26,110)
    d.rect('0c1a36',-400,845,1900,55)
    d.rect('357e91/122c4b/031024',-400,900,1900,1350)
    for i in range(5):
        z=np.arange(29)
        dots(d,'ffaf61',123+i*212+np.sin(z*34)*38,915+z*12,64-1.8*z,.19,3)

def pipe(d):
    d.rect('284c60/95b6b5/142b4a',-820,-149,763,298)
    d.oval('416078/12243f',-104,0,105,163)
    d.rect('b8d5cb/557d91/21364d',-187,-164,185,328)
    d.oval('daf6e2/53859b',0,0,139,164)
    d.oval('1c3954/071933',8,3,113,142)
    d.line('dae3d0',10,(-808,-97),(-212,-97),a=.7)
    for i in range(9):
        d.oval('315576',124*cos(i*tau/9),151*sin(i*tau/9),7)

def outlet(d,t,pale=False):
    put(d,pipe,405,520)
    c='f9e2b4/c99e75/64908b' if pale else '332945/171832/050d1c'
    d.shape(c,(308,581),(430,469,724,537,773,1065),(476,1115),(548,765,483,705,374,656))
    for i in range(12):
        u=(t*1.35+.31*i)%1
        x=383+298*u-65*u*u+97*sin(i*93)*u
        d.oval('fff9dd' if pale else '80668c',x,572+507*u*u,7,8+43*u,.53)
    d.rect('147889/093850/04112a',-70,1025,1230,1030)
    for j in range(6):
        d.oval('f7d895' if pale else '291d40',628+22*sin(j*23+t),1059+j*33,
               260+j*59+42*cos(t+j),38,.79-j*.1)
    i=np.arange(48)
    u=(i*.276+1.84*t)%1
    dots(d,'ffedc7' if pale else '80dfea',620+np.sin(47*i)*(103+234*u),1049-(68+94*np.cos(i)**2)*4*u*(1-u),3+10*np.cos(91*i)**2,.72)


def rice(d):
    d.oval('05172d',0,254,458,96,.83,3)
    for j in range(2):
        d.line('ce783c',19,(-93,-31+j*25),(359,-372+j*84))
    d.oval('b1e4e0/ffe8ae',0,-38,321,71)
    for i in range(79):
        a=i*2.4;b=(i/79)**.5
        put(d,grain,242*b*cos(a),-90+85*b*sin(a),.96,i)
    d.rect('accdd8/4691ac',-132,208,264,49)
    d.shape('ffffff/9adce1/4595ae',(-320,-28),(0,60,320,-28),(266,338,-260,338,-320,-28))
    for y,w in [(6,302),(27,296),(134,231)]:d.line('13568a',9,(-w,y),(0,y+79,w,y))
    for i in range(9):
        with d.group((i-4)*57,100-(i-4)**2*2,r=(4-i)*.13):
            d.shape('205995',(0,-24),(-18,0),(0,24),(18,0))

def yarn(d):
    for j in range(-10,11):
        x=69*j
        d.shape('77c7fa/2f63b1/0f2c6a',(x,-95),(x+103,-118,x+166,82,x+107,95),(x+27,118,x-56,-78,x,-95))
        d.line('9ecbf1',5,(x+14,-80),(x+62,-52,x+103,28,x+97,61))
        d.line('174a92',3,(x-4,-49),(x+14,29,x+65,77))


def nose(d):
    # Mặt nghiêng, khoang mũi và vùng nhận mùi
    d.shape('ffda9e/e08e69/9e4b58',(288,-336),(-42,-346,-101,-202,-116,-107),
        (-136,-41,-212,35,-252,78),(-288,139,-185,142,-165,147),
        (-168,195,-151,213,-108,214),(-152,245,-116,296,-50,300),(282,303))
    d.shape('923648/631e3d',(-179,128),(-108,40,-143,-66,-51,-94),
            (88,-124,138,-86,148,74),(177,209),(91,214),(49,-1,-128,162))
    d.line('ffd296',14,(-79,-91),(13,-128,83,-84))
    d.line(ink,13,(-96,-149),(-57,-127,-14,-147))
    d.line('7f233a',6,(-157,214),(-92,211,-48,204))
