"""35 âm mới tổng hợp trực tiếp bằng NumPy, không phụ thuộc file tải mạng.

Mỗi hàm trả float32 stereo 48 kHz, ngẫu nhiên cố định, đỉnh ~ -1 dBFS.
"""
import math
import numpy as np
from . import am_thanh as base

SR=base.SR

def _shape(x,attack=.003,release=.018):
    x=np.asarray(x,float)
    if not len(x):return np.zeros((0,2),np.float32)
    a=min(len(x),max(1,int(SR*attack)))
    b=min(len(x),max(1,int(SR*release)))
    env=np.ones(len(x));env[:a]*=np.linspace(0,1,a);env[-b:]*=np.linspace(1,0,b)
    x=base._norm(x*env,.891)
    return base._stereo(x)


def _noise(n,seed=23,lo=180,hi=6000):
    rng=np.random.default_rng(seed)
    return base._band(rng.standard_normal(n),lo,hi)


def swish(dur=.28):
    t=base._t(dur);n=len(t)
    x=_noise(n,7,300,6500)*np.sin(math.pi*t/dur)**1.4
    return _shape(x,.009,.025)


def whoosh_rev(dur=.7):return base.whoosh(dur)[::-1].copy()


def downlifter(dur=1.3):
    t=base._t(dur);f=650*np.exp(-2.5*t/dur)+60
    x=np.sin(2*math.pi*np.cumsum(f)/SR)*np.exp(-2.5*t/dur)
    x+=_noise(len(t),33,90,1200)*.13*np.exp(-3*t/dur)
    return _shape(x,.02,.05)


def tape_stop(dur=.6):
    t=base._t(dur);frequency=440*np.maximum(.1,1-t/dur)**2
    x=np.sin(2*math.pi*np.cumsum(frequency)/SR)*np.maximum(0,1-t/dur)
    return _shape(x,.004,.018)


def swoop(dur=.55):
    t=base._t(dur)
    a=_noise(len(t),71,120,2000)*np.sin(math.pi*t/dur)**2
    b=_noise(len(t),72,300,4500)*np.sin(math.pi*np.clip(t/dur-.17,0,1))**2
    return _shape(a+b*.65,.01,.03)


def click():
    t=base._t(.055)
    x=np.exp(-120*t)*(np.sin(2*math.pi*2600*t)+.45*np.sin(2*math.pi*4100*t))
    return _shape(x,.0003,.012)


def blip(pitch=1.0):
    t=base._t(.075);x=np.sin(2*math.pi*1200*pitch*t)*np.exp(-42*t)
    return _shape(x,.002,.014)


def typewriter(chars=6):
    n=int(max(.08,chars*.075)*SR);x=np.zeros(n)
    pulse=click()[:,0];rng=np.random.default_rng(41)
    for i in range(min(40,int(chars))):
        k=int(i*.075*SR+rng.integers(0,120))
        if k<len(x):x[k:min(len(x),k+len(pulse))]+=pulse[:max(0,min(len(x)-k,len(pulse)))]
    return _shape(x,.002,.019)


def stamp():
    t=base._t(.38)
    x=np.sin(2*math.pi*85*t)*np.exp(-25*t)+.14*_noise(len(t),17,400,1800)*np.exp(-40*t)
    return _shape(x,.002,.025)


def paper():
    t=base._t(.36);x=_noise(len(t),19,600,2800)*(
        np.exp(-((t-.08)/.045)**2)+.72*np.exp(-((t-.23)/.038)**2))
    return _shape(x,.006,.027)


def scribble(dur=.6):
    t=base._t(dur);x=_noise(len(t),21,700,3800)*(0.4+0.6*np.sin(2*math.pi*19*t)**2)
    return _shape(x,.014,.035)


def card_flip():
    t=base._t(.4);x=_noise(len(t),22,230,5000)*np.sin(math.pi*t/.4)**3
    x[:min(len(x),int(.03*SR))]+=.4*click()[:min(len(x),int(.03*SR)),0]
    return _shape(x,.01,.02)


def glitch(dur=.26):
    n=int(dur*SR);rng=np.random.default_rng(24)
    raw=rng.uniform(-1,1,n)
    gates=(rng.integers(0,8,max(1,n//200+1))>3).repeat(200)[:n]
    x=np.round(raw*16)/16*gates
    return _shape(x,.003,.02)


def thud():
    t=base._t(.7);f=55+35*np.exp(-t/.08)
    return _shape(np.sin(2*math.pi*np.cumsum(f)/SR)*np.exp(-12*t),.002,.025)


def punch():
    t=base._t(.2)
    x=np.sin(2*math.pi*120*t)*np.exp(-26*t)+.16*_noise(len(t),31,500,4000)*np.exp(-60*t)
    return _shape(x,.001,.018)


def gong(dur=2.8):
    t=base._t(dur);partial=(1.,1.41,1.94,2.73,3.89)
    x=sum(np.sin(2*math.pi*145*f*t)*np.exp(-t/(.8+.22*i))/(i+1) for i,f in enumerate(partial))
    return _shape(x,.008,.075)


def glass_ping():
    t=base._t(1.3);x=sum(np.sin(2*math.pi*f*t)*np.exp(-t*k) for f,k in ((1062,6),(1650,9),(2471,15)))
    return _shape(x,.002,.1)


def success():
    dur=.5;t=base._t(dur);x=np.zeros_like(t)
    for i,f in enumerate((523.25,659.25,783.99)):
        start=i*.12;s=t-start
        x+=np.where(s>=0,np.sin(2*math.pi*f*np.maximum(0,s))*np.exp(-s.clip(min=0)*15)*(s>=0),0)
    return _shape(x,.005,.025)


def error_buzz():
    t=base._t(.38);s=np.sin(2*math.pi*140*t)
    gate=((t<.12)|((t>.19)&(t<.33))).astype(float)
    return _shape(np.sign(s)*.5*gate,.002,.018)


def question():
    t=base._t(.36);f=np.where(t<.17,440.,550.)
    return _shape(np.sin(2*math.pi*np.cumsum(f)/SR)*.7,.004,.025)


def reveal():
    t=base._t(.85)
    x=np.sin(2*math.pi*(300*t+430*t*t))*np.clip(t/.35,0,1)*np.exp(-1.8*t)
    return _shape(x,.012,.03)


def geiger(rate=8.0,dur=1.0):
    n=int(max(.08,dur)*SR);x=np.zeros(n)
    rng=np.random.default_rng(101)
    t=0.;pulse=click()[:,0]
    while t<dur:
        t+=rng.exponential(1/max(.1,rate))
        k=int(t*SR)
        if k<n:x[k:min(n,k+len(pulse))]+=.7*pulse[:min(len(pulse),n-k)]
    return _shape(x,.002,.015)


def laser():
    dur=.31;t=base._t(dur)
    f=1800*np.exp(-3*t/dur)+250+60*np.sin(2*math.pi*19*t)
    return _shape(np.sin(2*math.pi*np.cumsum(f)/SR)*np.exp(-8*t),.002,.02)


def electric_hum(dur=1.5):
    t=base._t(dur)
    x=sum(np.sin(2*math.pi*50*k*t)*(.65/k) for k in (1,3,5))
    return _shape(x,.04,.05)


def sparkle(dur=.75):
    n=int(dur*SR);x=np.zeros(n);rng=np.random.default_rng(39)
    for _ in range(16):
        k=int(rng.uniform(0,dur)*SR);L=min(n-k,int(.10*SR))
        if L>0:
            tt=np.arange(L)/SR;x[k:k+L]+=.24*np.sin(2*math.pi*rng.uniform(900,3300)*tt)*np.exp(-38*tt)
    return _shape(x,.01,.03)


def bubble(dur=.8):
    n=int(dur*SR);x=np.zeros(n);rng=np.random.default_rng(43)
    for k in range(6):
        pos=int((k+.1*rng.random())*dur/6*SR);L=min(int(.08*SR),n-pos)
        tt=np.arange(L)/SR
        if L>0:x[pos:pos+L]+=.65*np.sin(2*math.pi*(260*tt+2600*tt*tt))*np.exp(-35*tt)
    return _shape(x,.003,.025)


def sonar():
    t=base._t(1.25);x=np.sin(2*math.pi*850*t)*np.exp(-8*t)
    x+=.25*np.sin(2*math.pi*850*np.maximum(t-.22,0))*np.exp(-9*np.maximum(t-.22,0))*(t>.22)
    return _shape(x,.003,.06)


def monitor_beep():
    t=base._t(.16)
    return _shape(np.sin(2*math.pi*1000*t),.004,.02)


def crackle(dur=.5):
    n=int(dur*SR);x=np.zeros(n);rng=np.random.default_rng(51)
    indices=rng.integers(0,n,50)
    for ix in indices:x[ix]+=.7*rng.uniform(-1,1)
    x=np.convolve(x,np.exp(-np.arange(90)/9),mode='same')
    return _shape(x,.003,.02)


def warp(dur=.75):
    t=base._t(dur)
    f=100+900*np.sin(math.pi*t/dur)**2
    x=np.sin(2*math.pi*np.cumsum(f)/SR)
    x+=.4*np.sin(2*math.pi*np.cumsum(f+50*np.sin(2*math.pi*4*t))/SR)
    return _shape(x,.02,.05)


def clock_tick():
    t=base._t(.35);x=np.sin(2*math.pi*1500*t)*np.exp(-70*t)
    t2=t-.18;x+=(t2>0)*.7*np.sin(2*math.pi*1050*np.maximum(t2,0))*np.exp(-70*np.maximum(t2,0))
    return _shape(x,.001,.025)


def countdown_beep():
    t=base._t(1.7);x=np.zeros_like(t)
    for i,at in enumerate((0,.45,.9,1.35)):
        delta=t-at;g=(delta>=0)&(delta<.17)
        x+=g*np.sin(2*math.pi*(1150 if i==3 else 700)*np.maximum(delta,0))
    return _shape(x,.002,.02)


def count_up(progress=.7):
    t=base._t(.055)
    return _shape(np.sin(2*math.pi*(660+330*progress)*t)*np.exp(-43*t),.001,.01)


def drone(dur=2.0):
    t=base._t(dur);rng=np.random.default_rng(56)
    x=np.sin(2*math.pi*55*t)*.35+np.sin(2*math.pi*55.5*t)*.25
    x+=.06*base._band(rng.normal(size=len(t)),35,160)
    return _shape(x,.12,.1)


def lab_ambience(dur=2.0):
    t=base._t(dur);rng=np.random.default_rng(58)
    x=.04*base._band(rng.normal(size=len(t)),100,2000)+.13*np.sin(2*math.pi*50*t)
    return _shape(x,.08,.09)

NEW_NAMES=("swish","whoosh_rev","downlifter","tape_stop","swoop",
 "click","blip","typewriter","stamp","paper","scribble","card_flip","glitch",
 "thud","punch","gong","glass_ping","success","error_buzz","question","reveal",
 "geiger","laser","electric_hum","sparkle","bubble","sonar","monitor_beep","crackle","warp",
 "clock_tick","countdown_beep","count_up","drone","lab_ambience")
GEN={name:globals()[name] for name in NEW_NAMES}
assert len(NEW_NAMES)==35
