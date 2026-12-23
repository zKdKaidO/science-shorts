"""Run from the repository root on the approved scene WAVs and clips. No source files are overwritten."""
from pathlib import Path
import json, hashlib
from core import pipeline
from core.projects import load_video
from audio.design import tron
import wave, numpy as np
p=Path.cwd()/'projects'/'video_web_7b5207086a8fbc5b471ba3d3'
b=p/'build'
S=48000
def get(k):
 with wave.open(str(p/'voice'/('khung_%02d.wav'%k)),'r')as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(S,1,2)
  return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype('float32')/32768

# Preserve sample offsets. Scene 4 reuses the identical word from scene 5.
# Scene 8 removes only the unplanned syllable between two clauses.
def mute(x,t1,t2,t3,t4):
 a,b,c,d=[round(t*S) for t in [t1,t2,t3,t4]]
 x[a:b]*=np.cos(np.linspace(0,np.pi/2,b-a))**2
 x[b:c]=0
 x[c:d]*=np.sin(np.linspace(0,np.pi/2,d-c))**2
def clean(k):
 x=get(k)
 if k==8: mute(x,5.958,6.008,6.195,6.216)
 if k==4:
  mute(x,6.301,6.329,6.618,6.647)
  gel=get(5)[round(4.04*S):round(4.349*S)]*.85
  gel[:480]*=np.linspace(0,1,480)
  gel[-960:]*=np.linspace(1,0,960)
  a=round(6.30*S)
  x[a:a+len(gel)]+=gel
 return x

def master():
 out=b/'publish_audio'
 assert out.resolve()==out and not (out/'master.mp4').exists()
 out.mkdir(exist_ok=True)
 assert hashlib.sha256((p/'script.txt').read_bytes()).hexdigest()=='d30901d63c1792f8e8411bb02ab7652ace3e7a554e7e43e0773e0b59edaccd46'
 pipeline.configure(load_video(p),p)
 rows=pipeline.plan()
 assert len(rows)==8 and sum(r['frames'] for r in rows)==8045
 for k in (4,8):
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
 assert not summary['canh_bao'] and abs(summary['tong_s']-8045/60)<.01
 pipeline.join(b,rows,out/'master.mp4')

if __name__=='__main__':
 master()
