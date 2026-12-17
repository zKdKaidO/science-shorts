"""An ideal circular binary. Run through examples.visual03b.verify."""
from functools import lru_cache
from math import tau, cos, sin, pi
from random import Random
from pathlib import Path
from PIL import Image
from core.engine import blit, text, F_SB
from core.the_chu import ghi_nguon, BV_XBOLD
from core.visual import vector_layer, cycle
from core.cong_thuc import draw_formula

GRAVITY = r"F=G\,\frac{m_1m_2}{r^2}"
EQUATIONS = (
    GRAVITY, r"E_k=\frac{1}{2}mv^2",
    r"\vec{F}=q(\vec{E}+\vec{v}\times\vec{B})",
    r"\mathcal{E}=-N\frac{d\Phi_B}{dt}",
    r"\int_0^\pi \sin x\,dx=2",
    r"\frac{1}{1+\frac{1}{x}}",
    r"\sqrt{\sum_{i=1}^{n} x_i^2}",
)


def state(t):
    angle = tau * cycle(t, 6.)
    unit = cos(angle), sin(angle)
    return angle, tuple(-150*a for a in unit), tuple(300*a for a in unit)


@lru_cache(1)
def sky():
    rng = Random(33)
    return [(rng.uniform(0,1080), rng.uniform(0,1920), rng.random()**5*2+.7,
             rng.uniform(.18,.9)) for _ in range(340)]


def label(img, s, y, size, color, bold=False):
    blit(img, text(s, BV_XBOLD if bold else F_SB, size, color), 540, y)


def arc(d, radius, end, span, color, alpha, width):
    samples = [end-span*(1-i/96) for i in range(97)]
    d.line(color, width, *((radius*cos(t), radius*sin(t)) for t in samples), a=alpha)


def star(d, radius, palette, glow, t):
    d.oval(glow,0,0,radius*2.85,a=.56,k=3)
    d.oval(glow,0,0,radius*1.64,a=.84,k=3)
    d.oval(palette,0,0,radius,k=2)
    rng = Random(19)
    for i in range(72):
        a = rng.random()*tau + t*tau/6
        r = rng.random()**.5 * (radius-4)
        d.oval('ffffff',r*cos(a),r*sin(a),rng.uniform(.6,3.3),a=.29)
    for i in range(13):
        angle = i*tau/13
        with d.group(r=angle):
            h = radius*(1.14+.07*sin(t*tau/3+i*16))
            d.line(glow,1.6,(radius-1,-5),(h,-12,h,11,radius-1,7),a=.72)


def arrow(d):
    d.line('061122',14,(0,0),(58,0),a=.7)
    d.line('ffffff',7,(0,0),(51,0))
    d.shape('ffffff',(45,-12),(66,0),(45,12))


def scene(img, add, u, D):
    angle, a, b = state(u)
    with vector_layer(img) as d:
        d.rect('060e20/102845/040b17',0,0,1080,1920)
        d.oval('22457c',230,660,820,1100,a=.31,k=3)
        for x,y,r,opacity in sky():
            d.oval('bbdbff',x,y,r,a=opacity)
        with d.group(540,837):
            for radius,phase,color in [(150,pi,'ffb557'),(300,0,'58cfff')]:
                end = angle+phase
                arc(d,radius,end,tau,color,.42,2)
                arc(d,radius,end,1.9,color,.92,[.3+4*i/96 for i in range(97)])
            for x,y,r,col in [(*a,78,'ffa540'),(*b,55,'28a9ff')]:
                d.oval(col,x,y,r*4.7,a=.23,k=3)
            with d.group(*a):
                star(d,78,'ffffd3/ffdc63/f57323','ff8929',u)
            with d.group(*b):
                star(d,55,'ffffff/83edff/267aff','49bcff',u)
            with d.group(r=angle):
                with d.group(-87,0):
                    arrow(d)
                with d.group(235,0,r=pi):
                    arrow(d)
            d.oval('ffffff',0,0,6)
            d.oval('b4dcff',0,0,12,a=.3)
    label(img,'Hệ sao đôi',337,84,(244,249,255),True)
    label(img,'Hai lực hút cùng độ lớn',430,40,(166,212,250))
    draw_formula(img,GRAVITY,540,1305,size=98,color='#fff2ca',box=(140,1188,940,1410))
    label(img,'r là khoảng cách giữa hai tâm',1442,33,(188,216,243))


@lru_cache(1)
def photo_assets():
    path = Path(__file__).with_name('PIA04921.jpg')
    with Image.open(path) as src:
        image = src.convert('RGBA')
    credit = ghi_nguon('Ảnh tử ngoại NASA/JPL/Caltech',size=29)
    return image, credit


def photo(img, add, u, D):
    image, credit = photo_assets()
    with vector_layer(img) as d:
        d.rect('071326/040815',0,0,1080,1920)
    label(img,'Thiên hà Tiên Nữ',340,62,(246,249,255),True)
    blit(img,image,519,846,scale=846/image.width)
    blit(img,credit,475,1328)


def proof(light):
    """QA specimen sheet only. Production shots use at most one equation."""
    def draw(img, add, u, D):
        with vector_layer(img) as d:
            d.rect('f5f7ff' if light else '07162b',0,0,1080,1920)
        for i,src in enumerate(EQUATIONS):
            y=320+i*176
            draw_formula(img,src,540,y,size=58,color='#132344' if light else '#ffecb7',
                         box=(90,y-82,964,y+82))
    return draw
