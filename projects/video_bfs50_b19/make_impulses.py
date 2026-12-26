"""Sound effects. Excite individual air columns with a turbulent puff.
Each is an isolated experiment, without a score or a recorded performance.
"""
import wave
import numpy as np
from pathlib import Path
ROOT=Path(__file__).resolve().parent/'assets'
fs=48000

def puff(label,length=0,seed=19):
    rng=np.random.default_rng(seed)
    n=int(fs*.81)
    t=np.arange(n)/fs
    flow=rng.normal(size=n)
    f=np.fft.rfftfreq(n,1/fs)
    air=np.fft.irfft(np.fft.rfft(flow)*np.exp(-((f-2600.)/1470.)**2))
    amp=(1-np.exp(-t/.035))**2*np.minimum(1,np.maximum(0,.792-t)/.24)**2
    sig=air
    if length:
        freq=343/(4*length)
        speed=1-.022*np.exp(-t/.08)+rng.normal(0,.016,n)
        phase=2*np.pi*freq*np.cumsum(speed)/fs
        resonance=(1-np.exp(-t/.055))*np.sin(phase)
        resonance+=.083*np.sin(3*phase+.31)+.013*np.sin(5*phase+.55)
        sig=.24*air+resonance
    sig*=amp
    with wave.open(str(ROOT/(label+'.wav')),'wb') as w:
        w.setparams((1,2,fs,0,'NONE',''))
        w.writeframes(np.around(sig*(28000/max(abs(sig)))).astype('<i2').tobytes())

if __name__=='__main__':
    puff("breath")
    puff("deep",.22)
    puff("short",.13)
