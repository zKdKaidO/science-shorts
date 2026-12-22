"""Ảnh tư liệu thật, cắt dọc theo từng lấy cảnh. Tọa độ máy tính theo ảnh gốc."""
from functools import lru_cache
from pathlib import Path
from PIL import Image
from core.the_chu import ghi_nguon, BV_XBOLD
from core.engine import blit, size_of, text, line
from ..captions import parse, draw_words, HONEY, ICE, LIME, PURPLE, APRICOT

ROOT=Path(__file__).resolve().parents[1]/'assets'
CREDIT={
    'lying':'Derek Duplessis · CC BY', 'doze':'Norrland · CC0',
    'wintering':'D. González Dopico · CC BY',
    'calves':'USFWS', 'family':'Trevor Van Loon · CC BY', 'jump':'Trevor Van Loon · CC BY',
    'wolf':'USFWS', 'mega':'Jason Grant · CC BY', 'range':'Chelsea Arnold / USFWS',
    'river':'Allen Miller / USFWS', 'swim':'Selawik Refuge / USFWS',
    'snow':'Kyle Joly / NPS', 'hills':'A. Bonogofsky / USFWS',
    'graze':'E. & P. Bauer / USFWS', 'grass':'Karen Laubenstein / USFWS',
    'coat':'Kent Miller / NPS', 'run':'Kyle Joly / NPS', 'young':'Matt Cameron / NPS',
    'trot':'Steve Hillebrand / USFWS', 'sky':'Zac Peterson · CC BY',
    'fly':'CDC / L. Bishop & B. Clifton', 'rest':'Suzanne Carriere · CC BY',
    'look':'Matt Muir · CC BY', 'herd':'Lisa Hupp / USFWS', 'craters':'Kyle Joly / NPS',
    'fight':'Brian Gratwicke · CC BY', 'antler':'Artem Abdukakharov · CC BY',
}
SCIENCE={
    'summer':'Fosbury & Jeffery, 2022 · CC BY 4.0',
    'winter':'Fosbury & Jeffery, 2022 · CC BY 4.0',
    'dusk':'Fosbury & Jeffery, 2022 · CC BY 4.0',
    'nose':'Solberg và cs. · CT Casado Barroso · CC BY 4.0',
    'uv':'Dominy, Hobaiter & Harris, 2023 · CC BY 4.0'
}
CROP={
    'summer':('eye.jpg',(40,4,355,242)),
    'winter':('eye.jpg',(40,248,355,488)),
    'dusk':('eye.jpg',(387,246,708,489)),
    'sun':('eye.jpg',(387,1,708,244)),
    'nose':('nose.jpg',(3,41,333,307)),
    'vis':('figure3.png',(343,332,653,498)),
    'uv':('figure3.png',(200,66,420,184))
}

@lru_cache(maxsize=14)
def photo(key):
    if key in CROP:
        name,box=CROP[key]
        return Image.open(ROOT/name).crop(box).convert("RGBA")
    if key in ('base_uv','base_nose'):
        from PIL import ImageFilter
        return photo(key[5:]).filter(ImageFilter.GaussianBlur(34))
    if key=='horns':
        im=photo("sky").copy()
        mask=im.convert("L").point(lambda p: min(255,max(0,(149-p)*6)))
        im.putalpha(mask)
        return im
    im=Image.open(next(ROOT.glob(key+'.*')))
    if key!='calves': im.thumbnail((3480,3000),Image.Resampling.LANCZOS)
    return im.convert('RGBA')

@lru_cache(maxsize=8)
def shade(upper,cold):
    # Keep fur, faces and the centre of each documentary photo unobstructed.
    base=(5,21,36) if cold else (26,18,13)
    im=Image.new('RGBA',(2,1920))
    for y in range(1920):
        top=max(0,min(1,(868-y)/390))
        bot=max(0,min(1,(y-938)/423))
        op=.02+top*(.56 if upper else .27)+bot*(.34 if upper else .62)
        op+=.16*max(0,min(1,(y-1370)/300))
        for x in (0,1): im.putpixel((x,y),base+(int(255*op),))
    return im.resize((1080,1920))

def camera(img,key,cx,cy,z,alpha=1):
    im=photo(key)
    sc=max(1080/im.width,1920/im.height)*z
    w,h=im.width*sc,im.height*sc
    x=max(1080-w/2,min(w/2,540+(.5-cx)*w))
    y=max(1920-h/2,min(h/2,960+(.5-cy)*h))
    blit(img,im,x,y,a=alpha,scale=sc)

@lru_cache(maxsize=40)
def legend(label):
    return ghi_nguon(label,size=27)

def label(img,s,y,w=835,a=1,source=False):
    im=legend(s) if source else text(s,BV_XBOLD,33,(236,245,254))
    blit(img,im,513,y,a=a,scale=min(1,w/size_of(im)[0]))

def plate(img,key,u,z):
    if key=='uv':
        # Two authentic camera bands of the same slope. No inferred animal POV.
        for frame,name,y in [('vis','Ánh sáng nhìn thấy',764),('uv','Bộ lọc tử ngoại',1196)]:
            im=photo(frame)
            blit(img,im,513,y,scale=341/im.height)
            label(img,name,y-207)
        return
    im=photo(key)
    if key=='nose':
        blit(img,im,516,957,scale=z*805/im.width)
        label(img,'Ảnh CT · Mặt cắt khoang mũi',1366)
    else:
        blit(img,im,516,937,scale=z*815/im.width)
        label(img,'Lớp phản chiếu sau võng mạc',1340)

def parse_shots(spec):
    rows=[]
    for line0 in spec.splitlines():
        t,key,*pos=line0.split()
        assert len(pos)==6 and (key in CREDIT or key in SCIENCE)
        rows.append((float(t),key,tuple(map(float,pos))))
    return rows

def progress(u,a,b):
    q=min(1,max(0,(u-a)/(b-a)))
    return .53*q+.47*q*q*(3-2*q)

def shot(k,story,lines):
    shots=parse_shots(story)
    blocks=parse(lines)
    def draw(img,add,u,D):
        j=max(i for i,part in enumerate(shots) if part[0]<=max(0,u))
        start,key,pos=shots[j]
        end=shots[j+1][0] if j+1<len(shots) else D
        q=progress(u,start,end)
        cam=[a+(b-a)*q for a,b in zip(pos[:3],pos[3:])]
        t,anchor,words=next(row for row in reversed(blocks) if row[0]<=max(0,u))
        cold=k in (7,8,9,10,11,12) or key in ('snow','range','family')
        col=ICE if cold else HONEY
        if key in ('hills','grass','mega','fly'): col=LIME
        if key in ('lying','doze','rest','wolf','graze','antler'): col=APRICOT
        if key=='summer': col=HONEY
        if k==11 and t>=7.34: col=PURPLE
        if key in ('summer','winter','nose','uv'):
            if key=='nose':
                camera(img,'base_nose',.202,.45,1.6)
            elif key=='uv':
                camera(img,'base_uv',.65,.88,1.75)
            else:
                camera(img,'sun' if key=='summer' else 'dusk',.5,.5,1.07)
            blit(img,shade(True,True),540,960)
            blit(img,shade(False,True),540,960)
            plate(img,key,u,cam[2])
        else:
            camera(img,key,*cam)
            blit(img,shade(anchor[0]=='t',cold),540,960)
        draw_words(img,u,t,anchor,words,col,k)
        if key=='sky':
            camera(img,'horns',*cam)
        if k==13 and key=='mega': label(img,'1.048 cá thể  ·  7 đàn  ·  1995–2017',1312,source=True)
        if key in SCIENCE:
            label(img,SCIENCE[key],1450,source=True)
        else:
            label(img,'Ảnh minh họa  ·  '+CREDIT[key],1470,source=True)
        # Mốc nhận diện kênh ở trên hình, cách xa lời dẫn.
        line(img,(104,171),(146,171),tuple(c/255 for c in col[1]),6,.94)
        blit(img,legend('NHẬT NAM'),245,169,a=.91)
    draw.shots=shots
    draw.words=blocks
    draw.__name__='khung'+str(k)
    return draw
