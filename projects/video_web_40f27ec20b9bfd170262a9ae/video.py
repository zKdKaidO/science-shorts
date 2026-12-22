"""Một năm trong cuộc đời của tuần lộc. 6 chương, mốc bám 14 bản thu."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from .scenes.scene_09 import khung9
from .scenes.scene_10 import khung10
from .scenes.scene_11 import khung11
from .scenes.scene_12 import khung12
from .scenes.scene_13 import khung13
from .scenes.scene_14 import khung14

TEN = "Một năm trong cuộc đời của tuần lộc"
CORE_MIN = (1,0,1)
GRAIN = .002
TU_DONG_AM = False
CUES = {}
KHUNG = [
    (1, "Những bước đầu đời", khung1, 568/60, False, False),
    (2, "Theo kịp mẹ", khung2, 785/60, False, False),
    (3, "Hành trình qua Alaska", khung3, 696/60, False, False),
    (4, "Bơi và chạy trốn", khung4, 848/60, False, False),
    (5, "Sườn núi mùa hè", khung5, 822/60, False, False),
    (6, "Khi nằm nhai lại", khung6, 712/60, False, False),
    (7, "Bộ lông mùa đông", khung7, 672/60, False, False),
    (8, "Mũi thu hồi nhiệt", khung8, 1017/60, False, False),
    (9, "Tiếng chân", khung9, 411/60, False, False),
    (10, "Chạng vạng Bắc Cực", khung10, 390/60, False, False),
    (11, "Lớp phản chiếu và tử ngoại", khung11, 1010/60, False, False),
    (12, "Giữ chỗ ăn", khung12, 995/60, False, False),
    (13, "Trở về bãi sinh", khung13, 852/60, False, False),
    (14, "Thế hệ tiếp theo", khung14, 749/60, False, False),
]

def cue(k,t,am,muc,ly_do,*params):
    return dict(khung=k,t_hh=t,am=am,muc=muc,can='dau',ly_do=ly_do,tham_so=list(params))

# Lách cách tái tạo, thưa dần trước khi dẫn giải. Không có âm thanh gốc của NPS.
BUOC = [cue(8,t,"tick",level,"Tái tạo nhịp chân xen nhau sau khi dứt lời",pitch)
        for t,pitch,level in [(15.02,.52,-27),(15.18,.77,-31),(15.53,.61,-26),
                              (15.99,.48,-27),(16.19,.82,-30),(16.61,.56,-27)]]
AM_THANH = dict(
    phien_ban=2, giong="ban_B", xuat_stem=True,
    nhac=dict(mood="kham_pha",duck_db=-12,
              lang=[dict(tu=dict(ranh_gioi=9,lech=-2.12),den=dict(ranh_gioi=9),db=-100)]),
    ambience=dict(loai="gio",muc_lufs=-42,duck_db=-6),
    sfx=dict(cue=[
        cue(1,2.49,"shimmer",-36,"Quãng đường đầu đời"),
        cue(3,6.91,"swish",-34,"Bước xuống sông"),
        cue(4,13.23,"blip",-36,"Cận cảnh muỗi"),
        cue(7,.01,"swish",-36,"Gió lạnh đầu đông"),
        *BUOC,
        cue(11,3.45,"shimmer",-35,"Đổi lớp phản chiếu theo mùa"),
        cue(11,11.63,"glass_ping",-35,"Hai dải ánh sáng cạnh nhau"),
        cue(13,.02,"shimmer",-37,"Trở lại đồng cỏ"),
        cue(14,9.85,"shimmer",-37,"Vòng kể trở lại tuần lộc con")],duck_db=-3),
    master=dict(lufs=-14.,tran_db=-2.4),khep_cuoi_s=.5)
