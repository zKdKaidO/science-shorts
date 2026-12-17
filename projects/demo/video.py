"""Sáu cảnh kiểm thử hình học và chuyển động Vật lý THPT (không phải kịch bản bài giảng)."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
TEN='GPU 3D Demo — 6 Physics Scenes'
CORE_MIN=(1,0,0)
BANG_AM='ky_thuat_so'
TU_DONG_AM=True
MB_CHU=False
KHUNG=[(i+1,name,fn,6.,0.3 if i else False,i==5) for i,(name,fn) in enumerate([
 ('Spring oscillator',khung1),('Projectile',khung2),('Electric field',khung3),
 ('Converging lens',khung4),('Ideal gas',khung5),('Electromagnetic induction',khung6)])]
SFX={1:[(1.0,'click')],2:[(2.0,'whoosh')],3:[(2.4,'sparkle')],4:[(3.0,'glass_ping')],
     5:[(1.0,'bubble')],6:[(2.5,'electric_hum')]}
CUES={}
