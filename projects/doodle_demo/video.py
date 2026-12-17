"""Demo skill ve-tay-doodle: hình doodle vẽ dần làm minh hoạ dự phòng, chữ dùng thẻ chữ thường của kênh."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3

TEN = "Doodle demo"
CORE_MIN = (1, 0, 1)
BANG_AM = "giay_but"
TU_DONG_AM = True
MB_CHU = False
# thời lượng = số tiếng / 3,5 + 0,5 s
KHUNG = [(1, "Hàng icon người", khung1, 6.5, True, False),
         (2, "Sơ đồ ba bước", khung2, 5.0, 0.4, False),
         (3, "Biểu đồ cột", khung3, 4.5, 0.4, True)]
SFX = {1: [(0.8, "scribble")], 2: [(0.3, "scribble")], 3: [(0.3, "scribble")]}
CUES = {}
