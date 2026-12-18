"""Nền bản đồ tĩnh từ Natural Earth, quỹ đạo kể chuyện chỉ là sơ đồ."""
import json
import cv2
import numpy as np
from PIL import Image
from functools import lru_cache
from core.engine import blit
from core.visual import vector_layer, ease, dots
from .common import ROOT, turbine, grain, label, heading, note, window


@lru_cache(None)
def basemap():
    # Xấp xỉ đẳng cự tại 53 độ Bắc, cửa sông gần Rotterdam → vùng Helgoland.
    mask=np.zeros((1920,1080),np.uint8)
    for ring in json.loads((ROOT/'assets/shore.json').read_text()):
        pts=(np.array(ring)-[4.,52.])*[166,-276]+[180,1100]
        cv2.fillPoly(mask,[np.round(pts).astype(np.int32)],1)
    land=mask>0
    dep=cv2.distanceTransform(1-mask,cv2.DIST_L2,5)
    alt=cv2.distanceTransform(mask,cv2.DIST_L2,5)
    i,j=np.indices(mask.shape)
    rng=np.random.default_rng(764)
    noise=sum(cv2.resize(rng.standard_normal((h,h//2)).astype('f'),(1080,1920),interpolation=cv2.INTER_CUBIC)*w
              for h,w in [(10,6),(44,5),(160,4),(530,3),(1900,3)])
    d=dep+noise*.37
    ocean=np.array([6.,52.,80.])+np.exp(-dep/149)[...,None]*[10.,99.,89.]
    ocean+=np.exp(-dep[...,None]/6.)*[134.,80.,49.]
    ocean+=((np.cos(d*.094)**22)*np.exp(-dep/200))[...,None]*[7,17,13]
    ground=np.array([76,113,90])+noise[...,None]*[1.1,1.,.75]+np.exp(-alt/29)[...,None]*[109,58,13]
    grid=(i%138==0)|(j%166==14)
    rgb=np.where(land[...,None],ground,ocean+noise[...,None]*.46)+grid[...,None]*10
    rgb*=np.clip(1.20-np.abs(i-785)/1470,.36,1)[...,None]
    return Image.fromarray(np.clip(rgb,0,255).astype('uint8')).convert('RGBA')


def route(q):
    return (180-340*q+792*q*q+160*q**3,1100-1105*q+524*q*q)


def chart(img,t,progress,farms=0,compare=0,rewind=0,a=1):
    blit(img,basemap(),540,960,a)
    x,y=route(progress)
    with vector_layer(img) as d:
        # Chen et al., fig. 2 and 5. Points show relative destinations, not tonnages.
        for u in np.linspace(0,1,37):
            xx,yy=route(u)
            d.oval('b0edff',xx,yy,4,a=.54*a)
        if compare>0:
            q=np.linspace(.01,1,80)
            d.line('cefaff',6,*zip(*route(q)),a=.73*a*compare)
        for f in [1.,.36]:
            strength=a*(1 if f==1 else compare)
            cx,cy=route(f)
            d.oval('f9972d',cx,cy,115,94,.58*strength,3)
            r=46+8*np.sin(t*3)
            q=np.linspace(0,2*np.pi,65)
            d.line('ffeabd',3,*zip(cx+r*np.cos(q),cy+r*np.sin(q)),a=.69*strength)
        for i,(tx,ty) in enumerate([(264,772),(350,710),(440,527),(138,643),(235,583),(335,539)]):
            h=ease(farms,i*.084,i*.084+.5)
            if h>0: turbine(d,tx,ty,.175*h,t+i*.9,a*h)
        if progress>.002:
            q=np.linspace(0,progress,76)
            d.line('ffb135',10,*zip(*route(q)),a=a)
            d.line('ffe88d',3,*zip(*route(q)),a=a)
        if compare:
            for end,delay in [(1,0),(.36,.3)]:
                u=((np.arange(8)/8+t*.24+delay)%1)*end
                xx,yy=route(u)
                dots(d,'fff2d8' if end==1 else 'ffb337',xx,yy-3,6,compare*a)
        grain(d,x,y,21,t,a)
    label(img,'Cửa sông Rhine',392,1118,a,32)
    label(img,'Bãi Helgoland',756,410,a,32)
    if compare:
        label(img,'Lắng sớm',437,851,compare*a,34,'713a13')
        label(img,'Đường cũ',591,643,compare*a,31)
    if rewind:
        heading(img,'[TUA NGƯỢC]',rewind*a)
        with vector_layer(img) as d:
            for x0 in (212,257):
                d.shape('ffdc32',(x0,310),(x0+39,282),(x0+39,338),a=rewind*a)
    note(img,'Sơ đồ minh họa  /  Nền bản đồ Natural Earth',a)
