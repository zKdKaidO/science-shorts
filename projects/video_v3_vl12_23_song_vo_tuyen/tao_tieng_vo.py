"""Tạo tiếng vỗ tay riêng của bài sóng vô tuyến từ năm dải nhiễu.

Dùng py -3.9 tao_tieng_vo.py để phục hồi khi thiếu tệp. Không ghi đè mẫu có sẵn.
"""
from pathlib import Path
from hashlib import sha256
import io

from scipy.signal import butter,sosfilt
import numpy as np,wave
p=Path(__file__).resolve().parent/'assets'
sr=48000
rng=np.random.default_rng(301223)
t=np.arange(int(.176*sr))/sr
def burst(a,b,l,d):
 y=np.maximum(0,t-d)
 n=sosfilt(butter(2,(a,b),fs=sr,btype='bandpass',output='sos'),rng.normal(0,1,t.shape))
 return n/n.std()*np.exp(-y/l)*(1-np.exp(-y/.00009))
x=.69*burst(940,4700,.005,.0003)+.83*burst(560,2200,.008,.0026)+.54*burst(200,900,.009,.0038)+.47*burst(2500,6900,.005,.0055)+.14*burst(580,4900,.034,.008)
x+=1.03*np.exp(-t/.008)*np.sin(2*np.pi*810*t+2*np.sin(618*t))*np.minimum(1,t/.002)
r=x.copy()
for lag,g in ((.0124,.19),(.014,.092),(.028,.051),(.038,.04)):
 i=round(lag*sr)
 x[i:]+=g*r[:-i]
x=np.tanh(.58*x);x=x/np.max(np.abs(x))
buf=io.BytesIO()
with wave.open(buf,'wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
 w.writeframes(np.int16(x*28288).tobytes())
if __name__=='__main__':
    data=buf.getvalue()
    target=p/'vo_tay.wav'
    if target.exists():
        if target.read_bytes()!=data:
            raise SystemExit('Khác bản đã dùng. Tệp hiện có được giữ nguyên.')
    else:
        p.mkdir(exist_ok=True)
        with target.open('xb') as out:
            out.write(data)
    print(target,sha256(data).hexdigest())
