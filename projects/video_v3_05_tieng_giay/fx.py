"""Original Foley effects tuned for the narration. Regenerate manually, never during a render."""
from pathlib import Path
import numpy as np
import wave
from scipy.signal import butter, sosfilt

rate=48000
def burst(duration,kind):
    rng=np.random.default_rng(kind+46)
    n=int(duration*rate)
    t=np.arange(n)/rate
    p=t/duration
    hiss=sosfilt(butter(3,[730,8250],fs=rate,btype='bandpass',output='sos'),rng.standard_normal(n))
    bass=sosfilt(butter(2,[180,1300],fs=rate,btype='bandpass',output='sos'),rng.standard_normal(n))
    if kind==0:
        signal=(hiss*.68+bass*1.13)*(.78+.12*np.sin(t*85)+.04*np.sin(t*177))
    else:
        # Rapid glissando over a noisy rubbing transient. Not a pitched phrase.
        freq=[0,1625,2160,2700][kind]
        hz=freq*(.83+.19*np.exp(-((p-.31)/.18)**2)+.08*np.sin(t*89)+.055*rng.standard_normal(n))
        phase=np.cumsum(hz*np.pi*2/rate)
        s=np.sin(phase)+.32*np.sin(2*phase+.3)+.14*np.sin(3*phase)
        signal=(.26*hiss+.41*bass+s)*(.67+.17*np.cos(t*189)+.12*np.cos(t*74))
        if kind==1:
            signal*=np.clip(1-1.6*np.exp(-((p-.61)/.085)**2),.03,1)
            signal+=.58*np.sin(2*np.pi*(128-43*p)*t)*np.exp(-21*t)
    signal*=np.sin(np.pi*p)**.72*np.clip(1.4-p,0,1)
    # Subtle 3-tap small-room tail, no recorded sample.
    for delay,alpha in ([(.032,.24),(.059,.17),(.114,.08)] if kind==1 else [(.021,.17),(.045,.09)]):
        i=round(delay*rate)
        signal=np.pad(signal,(0,i))+alpha*np.pad(signal,(i,0))
    return (.82*32767*signal/np.max(np.abs(signal))).astype("<i2")

if __name__=="__main__":
    for i,(name,dur) in enumerate(zip(["co","san","ngon","rit"],[.35,.35,.245,.205])):
        x=burst(dur,i)
        with wave.open(str(Path(__file__).parent/"assets"/(name+".wav")),"wb") as f:
            f.setparams((1,2,rate,len(x),"NONE",""))
            f.writeframes(x.tobytes())
