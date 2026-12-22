"""Dàn cụm lời theo ảnh. * là điểm nhấn, ~ là chú thích âm thanh."""
from functools import lru_cache
from PIL import Image, ImageFont, ImageDraw, ImageFilter, ImageChops
from core.the_chu import BV_BLACK, BV_XBOLD
from core.engine import blit

HONEY = ((255,244,161),(255,181,49))
ICE = ((221,254,255),(97,214,255))
LIME = ((248,255,192),(189,233,87))
PURPLE = ((241,228,255),(195,148,255))
APRICOT = ((255,237,192),(255,153,86))
WHITE = ((255,255,255),(246,245,234))

def ease(p):
    return 1-(1-min(1,max(0,p)))**3

def parse(s):
    rows = []
    for line in s.splitlines():
        t, anchor, phrase = line.split(' ',2)
        rows.append((float(t),anchor,phrase))
    return tuple(rows)

def glyph(line,primary,small):
    # Measure actual ink, including stacked Vietnamese marks. Supersample at 2x.
    font_path=BV_BLACK if primary else BV_XBOLD
    cap=770 if primary else 783
    size=225 if primary else (39 if small else 73)
    shear=.162 if primary else .038
    font=ImageFont.truetype(font_path, size*2)
    l,t,r,b=font.getbbox(line)
    size=min(size,int(size*cap*2/(r-l+shear*(b-t)+12)))
    font=ImageFont.truetype(font_path, size*2)
    l,t,r,b=font.getbbox(line)
    w,h=r-l,b-t
    mask=Image.new("L",(w+int(shear*h)+28,h+18))
    ImageDraw.Draw(mask).text((8-l,7-t),line,font=font,fill=255,
                              stroke_width=2 if primary else 1,stroke_fill=255)
    mask=mask.transform(mask.size,Image.Transform.AFFINE,(1,shear,-h*shear,0,1,0),Image.Resampling.BICUBIC)
    mask=mask.crop(mask.getbbox())
    return mask.resize((round(mask.width/2),round(mask.height/2)),Image.Resampling.LANCZOS)

@lru_cache(maxsize=48)
def lettering(words,anchor,color):
    parts=words.split('|')
    rows=[glyph(w.lstrip('*~'),w.startswith('*'),w.startswith('~')) for w in parts]
    edge=anchor[1]
    gap=15 if len(rows)<3 else 13
    width=max(r.width for r in rows)
    height=sum(r.height for r in rows)+(len(parts)-1)*gap
    pad=46
    pieces=[]
    y=pad
    for i,(w,mask) in enumerate(zip(parts,rows)):
        canvas=Image.new('RGBA',(width+pad*2,height+pad*2))
        hero=w.startswith('*')
        c1,c2=color if hero else WHITE
        align=(.5 if edge=='c' else (0 if edge=='l' else 1))
        if not hero and '*' in words and edge!='c':
            align=.08 if i==0 else .94
        x=pad+round((width-mask.width)*align)
        alpha=Image.new('L',canvas.size)
        alpha.paste(mask,(x,y))
        def ink(rgb,m):
            layer=Image.new('RGBA',canvas.size,rgb)
            layer.putalpha(m)
            canvas.alpha_composite(layer)
        shade=ImageChops.offset(alpha,4,11 if hero else 6).filter(ImageFilter.GaussianBlur(8))
        ink((7,13,22),shade)
        edge_mask=alpha.filter(ImageFilter.MaxFilter(5))
        ink((9,18,27),ImageChops.offset(edge_mask,2,5 if hero else 3).filter(ImageFilter.GaussianBlur(2)))
        ink((20,25,28),edge_mask.point(lambda p:round(.61*p)))
        fill=Image.new("RGBA",(1,2))
        fill.putdata([c1,c2])
        fill=fill.resize(mask.size,Image.Resampling.BILINEAR)
        fill.putalpha(mask)
        canvas.alpha_composite(fill,(x,y))
        y+=mask.height+gap
        if len(anchor)>2:
            canvas=canvas.rotate(4.25 if anchor[2]=='+' else -3.75,
                                 expand=True,resample=Image.Resampling.BICUBIC)
        pieces.append(canvas)
    return tuple(pieces)

# Times relative to cue onset. Support phrases enter with the speaker.
ENTRIES={
    (1,2.02):(.0,.43,1.40),(1,4.80):(0,.32,1.0),
    (2,10.28):(0,1.1),(3,0):(0,.55,1.54),(3,4.06):(0,.18,1.66),
    (3,6.91):(0,.71,1.03),(4,0):(0,.69,1.15),(4,6.15):(0,.25,1.01),
    (5,2.26):(0,.86,1.77),(5,10.56):(0,1.18),
    (6,1.65):(0,.34,.91),(6,5.54):(0,.61,1.25),(6,9.07):(0,.88,1.18),
    (7,4.11):(0,.78,1.15),(7,8.45):(0,.76),
    (8,0):(0,.24,.88),(8,2.26):(0,.64,1.45),(8,12.57):(0,.92),
    (9,3.19):(0,.46),(10,3.40):(0,.75,1.73),
    (11,1.78):(0,.3,.84),(11,3.45):(0,.16,.66),(11,7.34):(0,.8),
    (11,11.62):(0,.89),(11,13.75):(0,1.18),(12,1.70):(0,.58,1.02),
    (12,13.60):(0,.89,1.34),(13,5.20):(0,.38,1.14),
    (13,11.28):(0,.72,1.54),(14,1.64):(0,.67,1.46),
    (14,7.45):(0,1.02),(14,9.85):(0,1.07)
}

def draw_words(img,u,t,anchor,words,color,k):
    pieces=lettering(words,anchor,color)
    art=pieces[0]
    scale=min(1,897/art.width,430/art.height)
    dx=max(0,842-(art.width-75)*scale)*.46
    x=511+{'l':-1,'c':0,'r':1}[anchor[1]]*dx
    y=456 if anchor[0]=='t' else 1207
    if k==5 and 2.26<=t<5.23: y,x,scale=376,646,.756
    if k==11 and (t<7.34 or t>=11.62): y=399
    if k==8 and t==2.26: y=412
    if k==8 and t==14.88: y=395
    if k==11 and t>=11.62: y=359
    if k==6 and t in (4.07,5.54): y,scale=390,scale*.89
    if k==3 and t==6.91: y,scale=378,scale*.93
    if k==4 and t==13.24 or k==5 and t==0 or k==13 and t in (2.10,3.71) or k==14 and t==4.23: y=375
    if (k==4 and t==9.1) or (k==14 and t==0): y,scale=370,scale*.87
    if k==1 and t==4.80: y=1190
    if k==14 and t==4.23: y,scale=401,scale*.92
    delays=ENTRIES.get((k,t),tuple(i*.06 for i in range(len(pieces))))
    if k==1 and t==0: delays=(0,0)
    assert len(delays)==len(pieces)
    for offset,part in zip(delays,pieces):
        elapsed=u-t-offset
        if elapsed<0: continue
        inc=ease(elapsed/.19) if t or offset else 1
        if k==1 and t==0: inc=1
        blit(img,part,x+(1-inc)*(14 if anchor[1]=='r' else -14),y+21*(1-inc),
             a=.70+.30*inc,scale=scale*(.94+.06*inc))
