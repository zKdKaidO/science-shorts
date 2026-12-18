from .. import visuals as G
from ..illustration import *

PD5 = G.cum(0.2, [
    "Vậy thuốc nhuộm [vô can]?",
    "[Không].",
    "Nước đậm màu [chắn mất nắng],",
    "tảo và cây dưới nước",
    "[không quang hợp được],",
    "nên không làm ra [oxygen mới].",
    "Thí nghiệm còn cho thấy",
    "thuốc nhuộm chàm [làm tổn thương mang cá].",
    "Tinh bột [rút cạn oxygen],",
    "còn màu nhuộm [khoá luôn vòi nạp].",
])
PD6 = G.cum(0.2, [
    "Giờ tới [xưởng nhựa].",
    "Trong hoá học, có những chất [đã no],",
    "chẳng buồn [phản ứng].",
    "Như [CO₂]:",
    "carbon đã [nắm đủ oxygen],",
    "nên [không cháy được nữa].",
    "Còn [CO] thì [thiếu oxygen],",
    "vẫn cháy được,",
    "lại [bám rất chặt vào máu]",
    "nên [cực độc].",
    "[Túi nhựa PE] cũng thuộc nhóm hiền,",
    "[gần như trơ].",
    "Nhưng hiền [chưa chắc đã vô hại].",
])
PD7 = G.cum(0.2, [
    "Chính vì [trơ],",
    "vi khuẩn gần như [không ăn nổi nhựa].",
    "Khi bị [xay và rửa],",
    "nhựa vỡ thành [hạt li ti]",
    "trôi theo nước.",
    "Ở một nhà máy tái chế [tại Anh],",
    "các nhà khoa học ước tính:",
    "nếu [không lọc],",
    "lượng vi nhựa thoát ra",
    "có thể lên tới [mười ba phần trăm]",
    "lượng nhựa đem vào.",
])
PD8 = G.cum(0.2, [
    "Hay nhất là [thuốc chữa]",
    "lại chính là [đám vi khuẩn kia].",
    "Nhốt chúng [trong bể],",
    "[bơm không khí] cho đủ thở,",
    "chúng sẽ [ăn gần hết tinh bột]",
    "trước khi nước ra kênh.",
    "Màu và hạt nhựa",
    "thì phải [lọc riêng].",
    "Vậy nên hãy nhớ:",
    "ô nhiễm [không chỉ là chất độc].",
    "Đôi khi, nó là một thứ [hiền lành],",
    "[quá nhiều] và [sai chỗ].",
])

from geometry.hinh_hoc import sphere_mesh,cylinder_mesh
from core.khong_gian import CY3

def kelp(d):
    for i in range(5):
        with d.group(i*37,0,r=.31*sin(i*5)):
            h=-290-170*sin(i*911)**2
            d.shape('b4ed86/26a470/075468',(0,0),(-64,h*.41,48,h*.58,26,h),(93,h*.61,11,h*.27,29,0))
            d.line('c1ffa8',4,(16,-34),(-13,h*.4,57,h*.7,31,h+49),a=.49)

def gills(d,t,a):
    with d.group(367,676,r=.08,s=a):
        d.oval(snow,0,0,219)
        d.oval('421a47/8d3144',0,0,207)
        for j in range(21):
            with d.group(-47,0,r=(j-10)*.132):
                n=208-1.07*(j-10)**2
                d.line('fa7855/ab293e',13,(0,0),(120,4,n,38*sin(j+2*t)))
                for i in range(6):
                    d.line('ffbea5',4,(i*16+61,4),(i*16+68,16))
        d.line('ffb288',31,(-42,-156),(-149,0,-48,152))
        for j in range(4):
            d.oval('911d42',-18+75*cos(j*6),126*sin(j*8),32,18,.89)


@lru_cache(None)
def parts():
    return sphere_mesh(.57,42),cylinder_mesh(.043,1.35,24)

def model(img,u,co):
    cam=look_at((0,0,10),(0,0,0),fov=44,sy=755-CY3)
    m=Mesh3D(cam)
    spin=.49*sin(u*1.5)
    root=G.Rz(.2*sin(u*1.26))@G.Ry(spin)@G.S((1.36 if co else 1)*(.65+.35*E(u,4.65,5.16)))
    ball,stick=parts()
    with lighting(m,'studio'):
        xs=[-.68,.68] if co else [0,1.36,-1.36]
        for i,x in enumerate(xs):
            M=root@G.T((x,0,0))
            m.draw(ball,M,color=(.96,.055,.022) if i else (.22,.33,.46),metal=.28)
            if i:
                for j in ([-1,0,1] if co else [-1,1]):
                    M=root@G.T((0 if co else x*.5,j*(.16 if co else .11),0))@G.Rz(pi/2)
                    m.draw(stick,M,color=(.75,.9,1.),metal=.44)
        m.flush(img)
    for i,x in enumerate(xs):
        X,Y,_=cam.project((root@np.array([x,0,0,1]))[:3])
        word(img,'O' if i else 'C',X,Y,67,snow)
    with vector_layer(img) as d:
        dust(d,u,.45)
        for j in range(2):d.rect('368db4',158+570*j,353,190,4)
    word(img,'CO' if co else 'CO₂',540,351,105,red if co else mint)
    word(img,'Có thể cháy' if co else 'Carbon trong CO₂ (+4)',540,1125,46,sun,
         E(u,10.91,11.32) if co else E(u,5.8,6.22))
    if not co:
        word(img,'CO₂ đậm đặc vẫn gây ngạt',540,465,39,snow,E(u,4.72,5.11))

def rbc(d):
    d.oval('ff936c/d5273f/851534',0,0,213,146)
    d.oval('8b1331/b52a44/f65856',0,-12,139,75)
    d.line('ffb197',9,(-177,-42),(-117,-141,47,-141,128,-91))
    d.oval('fff5ce',154,-72,11,8)


def wheel(d):
    for j in range(12):
        with d.group(r=j*tau/12):
            d.shape('e0f7eb/608ea3',(-17,-140),(-29,-174),(25,-181),(37,-136))
    for c,r in [('9dbed1/50758f',146),(ink,120),('527185/264b68',112),('effbdc/6195af',54),(ink,31)]:
        d.oval(c,0,0,r)
    for i in range(8):d.oval('112c40',84*sin(i*tau/8),84*cos(i*tau/8),13)

def chips(d,u,h=0):
    for j,c in enumerate(['ff905b','a9fff6','ffdb56']):
        i=np.arange(41)+j*41
        k=(u*.64+.073*i)%1
        x=546+np.sin(i*67.3+u)*(137+394*k)
        y=756-390*h+k*780
        a=(i*6.17+u*5)
        r=5+11*np.cos(i*9)**2
        pts=np.array([[-1,-.7],[.4,-.88],[.72,.7],[.72,.7],[-1,1],[-1,-.7]])
        rot=np.stack([np.cos(a),-np.sin(a),np.sin(a),np.cos(a)],1).reshape(-1,2,2)
        d.paint(((pts@rot)*r[:,None,None]+np.stack([x,y],1)[:,None,:]).reshape(-1,2),c,.95)

def mass(d):
    for i in range(100):
        x=286+i%10*56;y=545+i//10*56
        d.rect('a4f8eb/45b7c7',x-23,y-23,46,46)
        d.rect('defef6',x-23,y-23,46,4)


def tank(d,t,h):
    d.rect('3a9398/12456d',168,565,749,528)
    d.oval('88e2c6',540,565,374,32)
    d.line('a0c4cd',36,(149,508),(149,1092),(930,1092),(930,508))
    d.line('ebf9dc',6,(163,504),(163,1075),(913,1075),(913,504))
    d.line('a3fff3',7,(188,590),(188,1044),a=.71)
    d.line('96c2cc',28,(0,992),(757,992))
    d.rect('244f70',275,958,528,65)
    d.rect('6e9aac',275,958,528,11)
    for j in range(6):
        x=316+89*j
        d.oval(ink,x,962,22,11)
        if h:
            for i in range(4):
                p=(t*.79+.25*i+.13*j)%1
                bubble(d,x+15*sin(9*p+j),953-p*369*h,10+9*p,a=(1-p*.74)*h)
    for i in range(16):
        a=1-E(t,6.25+i*.1,7.39+i*.09)
        put(d,grain,246+(i*73)%586+34*cos(t*3+i),647+(i*39)%227+41*sin(t*2+i),.36*a,i+t)
    for i in range(5):
        cell(d,t+i,282+132*i+29*cos(t+i),749+87*sin(i*14+t*2),.58,.8*cos(i*37+t))

def treatment(d,u):
    for j in range(2):
        x=332+418*j
        with d.group(x,735):
            d.rect('65b5c7/1c5375',-132,-246,264,511)
            d.rect('351884' if not j else '105569',-116,-227,232,182)
            d.rect('5de7ea/087fa8',-116,77,232,176)
            d.rect('b99c8a/6f544d' if not j else 'bccacd/5d7c92',-155,-48,310,121)
            for i in range(10):d.rect(ink,i*29-137,-48,8,121,.55)
            for i in range(19):
                k=(u*1.6+i*.17)%1
                xx=sin(i*39)*87
                if j:d.rect(sun,xx,-216+148*k,17,19)
                else:d.oval('ad7af8',xx,-211+151*k,9)
                d.oval('a4f2ef',xx,88+154*k,5,11,.73)
            k=(u*2.5)%1
            d.oval('a0fff6',0,267+119*k,21-4*k,25,a=1-k)
