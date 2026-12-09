"""Nội suy chuyển động dùng chung; mọi hàm thuần theo thời gian, Python 3.9.

Ví dụ: tween(0.5, 0, 1, 0, 100) -> 87.5 (out_cubic).
"""
import math
import numpy as np


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def seg(t, a, b):
    return clamp((t-a)/(b-a)) if b>a else float(t>=a)


def lerp(a, b, p):
    if isinstance(a, (tuple, list, np.ndarray)) or isinstance(b, (tuple, list, np.ndarray)):
        return np.asarray(a) + (np.asarray(b)-np.asarray(a))*p
    return a+(b-a)*p


def remap(v,a,b,c,d):
    return lerp(c,d,seg(v,a,b))


def smoothstep(x):
    x=clamp(x)
    return x*x*(3-2*x)


def linear(x): return clamp(x)
def in_quad(x): x=clamp(x);return x*x
def out_quad(x): x=clamp(x);return x*(2-x)
def in_out_quad(x): x=clamp(x);return 2*x*x if x<.5 else 1-(-2*x+2)**2/2
def in_cubic(x): x=clamp(x);return x**3
def out_cubic(x): x=clamp(x);return 1-(1-x)**3
def in_out_cubic(x): x=clamp(x);return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def out_quart(x): x=clamp(x);return 1-(1-x)**4
def out_expo(x): x=clamp(x);return 1 if x==1 else 1-2**(-10*x)
def in_out_expo(x):
    x=clamp(x)
    if x in (0,1): return x
    return 2**(20*x-10)/2 if x<.5 else (2-2**(-20*x+10))/2

def out_back(x,s=1.70158):
    x=clamp(x)-1
    return 1+(s+1)*x**3+s*x*x

def in_out_back(x):
    x=clamp(x);c=1.70158*1.525
    if x<.5: return ((2*x)**2*((c+1)*2*x-c))/2
    return ((2*x-2)**2*((c+1)*(2*x-2)+c)+2)/2

def out_elastic(x):
    x=clamp(x)
    if x in (0,1): return x
    return 2**(-10*x)*math.sin((10*x-.75)*2*math.pi/3)+1

def out_bounce(x):
    x=clamp(x)
    if x<1/2.75: return 7.5625*x*x
    if x<2/2.75:
        x-=1.5/2.75;return 7.5625*x*x+.75
    if x<2.5/2.75:
        x-=2.25/2.75;return 7.5625*x*x+.9375
    x-=2.625/2.75;return 7.5625*x*x+.984375

def in_out_sine(x): return -(math.cos(math.pi*clamp(x))-1)/2

def spring(x,bounce=.9):
    """Công thức giữ tương thích phiên bản typography tham chiếu."""
    x=clamp(x)
    return 1-math.exp(-6.5*x)*(math.cos(bounce*10.5*x)+0.55*math.sin(bounce*10.5*x)) if 0<x<1 else float(x>=1)

def spring_phys(t,freq=2.2,damping=.55):
    """Đáp ứng bước dao động tắt dần; t tính bằng giây."""
    t=max(0.,t);w=2*math.pi*freq;z=clamp(damping,0.0,.99999)
    wd=w*math.sqrt(1-z*z)
    return 1-math.exp(-z*w*t)*(math.cos(wd*t)+z*w/wd*math.sin(wd*t))

def tween(u,t0,dur,v0,v1,ease=out_cubic):
    return lerp(v0,v1,ease(seg(u,t0,t0+dur)))

def keys(u, entries):
    """Danh sách (time, value, easing_for_segment_after_key); easing mặc định linear."""
    if not entries: raise ValueError('keys không được rỗng')
    if u<=entries[0][0]: return entries[0][1]
    for left,right in zip(entries,entries[1:]):
        t0,v0=left[:2];t1,v1=right[:2]
        if t1<=t0: raise ValueError('Thời điểm keys phải tăng')
        if u<=t1:
            easing=left[2] if len(left)>2 and left[2] is not None else linear
            return lerp(v0,v1,easing(seg(u,t0,t1)))
    return entries[-1][1]

def stagger(i,n,t0,total):
    return t0 if n<=1 else t0+clamp(i/(n-1))*total

def hold_pulse(u,t0,period,amp):
    return amp*math.sin(2*math.pi*max(0.0,u-t0)/max(.001,period))

def follow(u,path_fn,lag):
    return path_fn(max(0.0,u-max(0.0,lag)))


# Bí danh tương thích code cũ (engine.ease_out / engine.ease_io) — để mọi easing import được từ một chỗ.
def ease_out(x):
    """= out_cubic (không kẹp đầu vào, giống engine.ease_out)."""
    return 1 - (1 - x) ** 3


def ease_io(x):
    """smoothstep 3x² − 2x³ (giống engine.ease_io)."""
    return x * x * (3 - 2 * x)
