import os
from math import pi, hypot
import numpy as np
import pytest
from core.engine import Layer
from core import visual as v


def test_geometry():
    np.testing.assert_allclose(v.bezier([(0,0),(1,2),(2,0)],.5),[1,1])
    p=v.spline([(0,0),(1,1),(2,0)])
    np.testing.assert_allclose(p[[0,-1]],[[0,0],[2,0]])
    nodes=[(0,0),(2,0),(2,1),(1,1),(1,2),(0,2)]
    for contour in (nodes,nodes[::-1]):
        a,b,c=v.fill(contour).reshape(-1,3,2).transpose(1,0,2)
        x,y=(b-a).T
        u,w=(c-a).T
        assert np.abs(x*w-y*u).sum()/2==3
    v.path(nodes)[0]=99
    assert v.path(nodes)[0,0]==0
    assert np.ptp(v.strip([(0,0),(1,0)],[1,4])[:,1])==4


def test_groups():
    img=Layer()
    with v.vector_layer(img,(540,960)) as d:
        with d.group(5,6,r=pi/2,anchor=(1,1)):
            with d.group(1,1):
                d.rect('112233',0,0,1,1)
        d.oval('112233/445566',1,1,2,k=3)
    img.put(0,1,1,1,1,(1,1,1))
    np.testing.assert_allclose(img.groups[0][1][:2,:2],[[10,12],[10,14]])
    assert len(img.groups)==2 and img.groups[-1][0] is None
    with pytest.raises(ValueError):
        with v.vector_layer(img) as d:
            d.rect('fff',0,0,1,1)
    assert len(img.groups)==2


def test_animation():
    assert v.scene_time(dict(k='example',D=6.,reference=8.),3.)==(4.,8.)
    assert v.cycle(5,4)==.25 and v.ease(.5,0,1)==.5
    p=np.array([[1,2],[2,3]])
    np.testing.assert_array_equal(v.deform(p,1,lambda x,t:x+t),p+1)
    from examples.visual03a.engine import motion,valve
    for i in range(481):
        t=i/60
        _,x,y,h,_=motion(t)
        assert abs(hypot(x-270,y-h)-260)<1e-7
        assert valve(t,-1)*valve(t,1)<1e-7


def test_lights():
    m=v.Mesh3D(v.look_at((0,0,4),(0,0,0)))
    before=m.den
    with v.lighting(m,'studio'):
        m.draw(object(),vat_lieu='thep_toi')
        assert m.den is not None
    assert m.den is before and len(m.jobs)==1


@pytest.mark.parametrize('call',[
    lambda:v.grid(0,1),lambda:v.cycle(1,0),lambda:v.path([]),
    lambda:v.strip([[0,0],[1,1]],-1),lambda:v.fill([(0,0)]),
    lambda:v.bezier([(1,1)],.5),lambda:v.spline([(0,0),(1,np.nan)]),
    lambda:v.deform([[1,2]],0,lambda p,t:p.T),
    lambda:v.Surface('frag','vert',(np.ones((3,5)),[0,1,3]))])
def test_invalid(call):
    with pytest.raises(ValueError):
        call()


@pytest.mark.skipif(os.getenv('VISUAL_GPU')!='1',reason='Requires an exclusive GPU window')
def test_interleaved():
    from core.gpu_renderer import Renderer
    def scene(img,add,t,duration):
        if t:
            with v.vector_layer(img) as pen:
                pen.rect('ff0000',0,0,1080,1920)
        img.put(0,540,960,100,100,(0,1,0))
    row=dict(k=1,fn=scene,D=1.,fin=False,fout=False)
    with Renderer(motion_samples=1) as r:
        before=bytes(r.frame(row,0))
        pixels=np.frombuffer(r.frame(row,1),np.uint8).reshape(1920,1080,4)
        assert pixels[960,540,1]>pixels[960,540,0]
        assert pixels[200,200,0]>pixels[200,200,1]
        assert bytes(r.frame(row,0))==before
        def white(img,add,t,duration):
            v.display_space(img)
            v.surface(img,v.Surface("#version 330\nout vec4 f; void main(){f=vec4(1.);}"))
        row.update(fn=white)
        assert min(bytes(r.frame(row,0))[:3])>=254
        row.update(fn=scene)
        assert bytes(r.frame(row,0))==before
        gpu=r._visual
    assert r.ctx is None and not gpu.cache

