"""Original sound design: one unchanged impact routed to two reflection responses.
The demonstration compares impulse tails. It is not a recording or a calibrated room.
"""
from pathlib import Path
import numpy as np, wave
ROOT=Path(__file__).resolve().parent/'assets'
def sound(material):
    fs=48000
    t=np.arange(int(1.36*fs))/fs
    rnd=np.random.default_rng(2501 if material=='cup' else 2502)
    modes=[(1781,1.,.054),(3065,.41,.039),(5252,.22,.021)] if material=='cup' else [(143,.83,.035),(284,.62,.023),(516,.64,.017),(837,.43,.010),(1641,.29,.004)]
    direct=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,a,q in modes)
    direct+=(.47 if material=='cup' else .89)*rnd.normal(size=t.size)*np.exp(-t/.004)
    direct*=np.minimum(1,t/.00028)
    echo=np.zeros_like(direct)
    for at,amp in ((.027,.25),(.038,.19),(.058,.29),(.075,.21),(.091,.18)):
        n=round(fs*at)
        echo[n:]+=direct[:-n]*amp
    impulse=rnd.normal(size=t.size)*np.exp(-t/.21)*np.minimum(1,np.maximum(t-.049,0)/.09)
    diffuse=np.fft.irfft(np.fft.rfft(impulse,2*t.size)*np.fft.rfft(direct,2*t.size))[:t.size]
    diffuse[:int(.049*fs)]=0.
    echo+=diffuse*.55/np.max(abs(diffuse))
    short=direct+echo*.26*np.exp(-t/.12)
    long=direct+echo
    gain=28300/max(np.max(abs(long)),np.max(abs(short)))
    for name,x in [('short',short),('long',long)]:
        p=ROOT/f'{material}_{name}.wav'
        with wave.open(str(p),'wb') as w:
            w.setparams((1,2,fs,0,'NONE',''))
            w.writeframes(np.around(x*gain).astype('<i2').tobytes())
    assert np.array_equal(short[:1200],long[:1200])
if __name__=='__main__':
    sound('cup')
    sound('gate')
