"""Generate the short, unpitched mechanism impact in our own project."""
import wave
from pathlib import Path
import numpy as np

if __name__ == "__main__":
    r=np.random.default_rng(81)
    sample=48000
    t=np.arange(int(.24*sample))/sample
    x=t*0
    for start,level in [(0.,.57),(.033,1.),(.081,.18)]:
        dt=np.maximum(0.,t-start)
        q=r.standard_normal(len(t))
        shot=.63*(q-np.roll(q,1))*np.exp(-dt*505)
        for hz,power,decay in ((147,.55,97),(729,.38,81),(1838,.26,93),(3101,.31,156),(4217,.24,97)):
            shot+=power*np.sin(dt*hz*2*np.pi)*np.exp(-dt*decay)
        x+=level*shot*(1-np.exp(-dt*3750))
    x=x/np.abs(x).max()
    with wave.open(str(Path(__file__).parent/"assets"/"van.wav"),"wb") as f:
        f.setparams((1,2,sample,0,"NONE","not compressed"))
        f.writeframes((x*30000).astype("<i2").tobytes())
