"""Run from the repository root on the approved scene WAVs and clips. No source files are overwritten."""
from pathlib import Path
import json, hashlib
from core import pipeline
from core.projects import load_video
from audio.design import tron
import wave, numpy as np
p=Path.cwd()/'projects'/'video_web_987903b8a5aaabb9ab6e0fe5'
b=p/'build'
S=48000
def get(k):
 with wave.open(str(p/'voice'/('khung_%02d.wav'%k)),'r')as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(S,1,2)
  return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype('float32')/32768

# Remove the repeated word in scene 4. The timing of all scenes remains intact.
def mute(x,t1,t2,t3,t4):
 a,b,c,d=[round(t*S) for t in [t1,t2,t3,t4]]
 x[a:b]*=np.cos(np.linspace(0,np.pi/2,b-a))**2
 x[b:c]=0
 x[c:d]*=np.sin(np.linspace(0,np.pi/2,d-c))**2
def clean(k):
 x=get(k)
 if k==4: mute(x,2.805,2.887,3.255,3.295)
 return x

def master():
 out=b/'publish_audio'
 assert out.resolve()==out and not (out/'master.mp4').exists()
 out.mkdir(exist_ok=True)
 assert hashlib.sha256((p/'script.txt').read_bytes()).hexdigest()=='f97bbe5651d55f8938a2e778bfed8ba99f2166a6c480ba5a6677c64c56e398b7'
 assert hashlib.sha256((p/'voice/khung_04.wav').read_bytes()).hexdigest()=='64984ac4c74477a4af8bd7089b45ad0744cb0dcb5525e230cb51ec5151d04af1'
 pipeline.configure(load_video(p),p)
 rows=pipeline.plan()
 assert len(rows)==8 and sum(r['frames'] for r in rows)==7930
 for k in (4,):
  target=out/('khung_%02d.wav'%k)
  a=clean(k)
  assert np.max(np.abs(a))<1 and not target.exists()
  with wave.open(str(target),'wb')as w:
   w.setparams((1,2,S,0,'NONE','not compressed'))
   w.writeframes(np.rint(a*32768).astype('<i2').tobytes())
  rows[k-1]['voice']=target
 tron.prepare_audio_v2(rows,out,pipeline.AM_THANH,p.name,p/'voice',pipeline.SFX,{},pipeline.real_time,
                     True,pipeline.SFX_LEVEL,pipeline.SFX_LEAD,pipeline.SFX_GAIN,None,pipeline.FPS)
 summary=json.loads((out/'am_thanh_v2.json').read_bytes())
 assert not summary['canh_bao'] and abs(summary['tong_s']-7930/60)<.01
 # Protect the short opening transient against overshoot during AAC encoding.
 wav=out/'am_khung_01.wav'
 with wave.open(str(wav),'rb')as w:
  assert w.getnchannels()==2 and w.getframerate()==S and w.getsampwidth()==2
  samples=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').reshape(-1,2).astype('float64')
 n=round(.5*S)
 fade=round(.25*S)
 gain=10**(-2.3/20)
 samples[:n]*=gain
 samples[n:n+fade]*=(gain+(1-gain)*np.sin(np.linspace(0,np.pi/2,fade))**2)[:,None]
 with wave.open(str(wav),'wb')as w:
  w.setparams((2,2,S,0,'NONE','not compressed'))
  w.writeframes(np.rint(samples).astype('<i2').tobytes())
 pipeline.join(b,rows,out/'master.mp4')

if __name__=='__main__':
 master()
