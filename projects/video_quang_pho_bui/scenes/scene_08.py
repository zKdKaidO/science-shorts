from ..art import *
from ..spec import chart

@lru_cache(None)
def sample():
    # Nạp trực tiếp bản gốc qua bộ giải mã. Không sửa ảnh lưu trữ.
    pixels=cv2.imread(str(A/'olivine_usgs.png'),cv2.IMREAD_REDUCED_COLOR_4)
    small=cv2.resize(pixels,(1820,1815),interpolation=cv2.INTER_AREA)
    return Image.fromarray(cv2.cvtColor(small,cv2.COLOR_BGR2RGBA))

@lru_cache(None)
def loupe():
    # Lấy vùng tâm giữa vòng tròn đỏ của USGS, không kèm thước của ảnh toàn cảnh.
    src=cv2.imread(str(A/'olivine_usgs.png'),cv2.IMREAD_REDUCED_COLOR_2)
    lens=cv2.cvtColor(src[2623:3393,2138:2908],cv2.COLOR_BGR2RGBA)
    y,x=np.mgrid[-385:385,-385:385]
    lens[:,:,3]=np.clip((384-np.hypot(x,y))*255,0,255)
    return Image.fromarray(lens)

def envelope(img,u):
    f=E(u,6.42,6.87)
    p=E(u,6.8,7.51)
    with pen(img) as d:
        glow(d,524,864,534,463,'de7d31',.22)
        d.shape('ac592c/eca751',(152,756),(523,756-263*f),(895,756),(895,1111),(152,1111))
        y=796-337*p
        d.rect('fff7db/e5d7b8',220,y,608,min(485,1104-y))
        d.rect('287377',250,y+31,130,8)
        for n in range(3):
            if y+295+33*n<1080:d.rect('afa998',253,y+295+33*n,442-71*n,9)
    word(img,'MERCURY Y',519,y+83,34,'584636')
    word(img,'Olivine',462,y+187,79,'134841')
    with pen(img) as d:
        d.shape('eead4e/ce6e30',(152,756),(523,996),(895,756),(895,1112),(152,1112))
        d.shape('ffe2a0/d9933a',(152,1112),(525,891),(895,1112))
        g=E(u,7.46,7.76)
        ring(d,722,y+184,49,'008560',7,g)
        d.line('008560',13,(696,y+180),(718,y+205),(756,y+151),a=g)
    title(img,'[ĐÚNG RỒI!]',E(u,7.56,7.96))
    credit(img,'Mở đáp án • Minh họa')

def khung8(img,add,u,D):
    bg(img,u)
    if u<2.81:
        chart(img,1,1,False,E(u,.51,1.84))
        title(img,'ĐỐI CHIẾU [MẪU CHUẨN]',1,280,56)
        word(img,'Đường đứt nét là phổ tham chiếu',510,1096,32,LEAF,E(u,.5,1.4))
        veil(img,E(u,2.65,2.81))
    elif u<6.32:
        title(img,'[OLIVINE]',1,278,82)
        word(img,'Thường có màu xanh lục',520,385,41,LEAF,E(u,4.44,4.93))
        s=.34+.034*E(u,2.96,6.35)
        with pen(img) as d:
            glow(d,521,792,517,497,'456c67',.42)
            d.rect('749595',521-910*s-4,792-907.5*s-4,1820*s+8,1815*s+8)
        blit(img,sample(),521,792,1,s)
        p=E(u,3.82,4.72)
        if p>.001:
            r=44+198*p
            cx=521-123*s*(1-p)
            blit(img,loupe(),cx,803,p,r/384)
            with pen(img) as d:
                ring(d,cx,803,r,'132429',15,p)
                ring(d,cx,803,r+4,'ffe79e',5,p)
        credit(img,'Ảnh minh họa, Hawaii • K. Lynn/USGS',1,1200)
        veil(img,1-E(u,2.81,3.05)+E(u,6.19,6.32))
    elif u<8.92:
        envelope(img,u)
        veil(img,1-E(u,6.32,6.44)+E(u,8.62,8.92))
    else:
        t=u-8.92
        mercury(img,t,336-80*E(t,0,4.87),765,516,True)
        veil(img,1-E(t,0,.32))
