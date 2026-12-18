"""Video: THỨ ĂN ĐƯỢC MÀ GIẾT CẢ DÒNG KÊNH — nước thải giặt jean và rửa nhựa.
Móc: TP.HCM cắt điện 5 cơ sở ô nhiễm ở xã Tân Vĩnh Lộc (14/12/2026). Tinh bột hồ vải → vi khuẩn giành oxygen →
cá chết ngạt; khí trứng thối + sắt → kênh đen; màu chàm chắn nắng; chất "đã no" và nhựa trơ → vi nhựa;
vi khuẩn đúng chỗ (bể sục khí) là thuốc chữa. Minh hoạ vector và mesh (chưa có ảnh thật). Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from pathlib import Path

from .scenes import helpers_a as canh_a
from .scenes import helpers_b as canh_b

TEN = "Edible, Yet It Kills a Whole Canal: Denim and Plastic Wastewater"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = False
MB_CHU = False
XF = 5 / 60  # Kết thúc hòa hình trước khi chữ cảnh mới bật lên.

KHUNG = [
    (1, "Thứ ăn được", khung1, 15.4, True, False),
    (2, "Nồi cháo khổng lồ", khung2, 15.1, XF, False),
    (3, "Cá ngạt thở", khung3, 15.9, XF, False),
    (4, "Nước đen không hẳn vì thuốc nhuộm", khung4, 18.5, XF, False),
    (5, "Màu nhuộm che mất nắng", khung5, 15.9, XF, False),
    (6, "Chất đã no thì hiền?", khung6, 19.9, XF, False),
    (7, "Trơ nên không chịu biến mất", khung7, 17.4, XF, False),
    (8, "Thủ phạm cũng là thuốc chữa", khung8, 19.4, XF, True),
]


A, B = canh_a, canh_b
_ROOT = Path(__file__).resolve().parent
try:
    from tools.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4,
                                         5: B.PD5, 6: B.PD6, 7: B.PD7, 8: B.PD8})
except FileNotFoundError:
    CUES = {}

def fx(n,t,am,muc,ly_do):
    return dict(khung=n,t_hh=t,am=am,muc=muc,ly_do=ly_do,can="dinh",lech_dinh=0)

AM_THANH=dict(
    phien_ban=2, giong="ban_B",
    nhac=dict(mood={1:"bi_an",2:"kham_pha",3:"cang_thang",4:"cang_thang",
                    5:"kham_pha",6:"kham_pha",7:"cang_thang",8:"hao_hung"},
              duck_db=-12,muc_db=-1.8,
              lang=[dict(tu=dict(khung=3,t_hh=13.7),den=dict(khung=3,t_hh=15.8),db=-23),
                    dict(tu=dict(khung=8,t_hh=17.2),den=dict(khung=8,t_hh=19),db=-18)]),
    ambience="khong_gian",
    sfx=dict(duck_db=-4,cue=[
        fx(1,.4,"impact",-22,"Mở vào khu xưởng"),
        fx(1,2.46,"click",-20,"Ngắt điện"),
        fx(1,7.45,"downlifter",-29,"Máy hạ đến miệng xả"),
        fx(1,11.45,"question",-25,"Ẩn số trong nước"),
        fx(2,.61,"shimmer",-25,"Hạt cơm hiện ra"),
        fx(2,3.73,"swish",-25,"Kéo sợi"),
        fx(2,11.18,"lib:moi_truong_thanh_pho/water_droplets_01",-21,"Nước hồ rơi"),
        fx(3,1.98,"pop",-24,"Vi khuẩn tách"),
        fx(3,2.57,"pop",-26,"Thế hệ tiếp"),
        fx(3,8.97,"glass_ping",-26,"Một chấm khí trong nước"),
        fx(3,12.42,"heartbeat",-23,"Cá thở gấp"),
        fx(4,4.78,"bubble",-22,"Bọt khí thoát ra"),
        fx(4,8.5,"sub_drop",-20,"Kết tủa đen"),
        fx(4,14.61,"tape_stop",-28,"Tín hiệu khứu giác ngừng"),
        fx(5,2.14,"whoosh_rev",-26,"Màu chàm lan"),
        fx(5,8.73,"sonar",-26,"Soi vùng mang"),
        fx(6,1.56,"warp",-28,"Vào thang phân tử"),
        fx(6,5.12,"ding",-27,"Hiện phân tử CO2"),
        fx(6,12.75,"click",-21,"CO bám vị trí trên Hb"),
        fx(6,15.04,"paper",-25,"Túi rung"),
        fx(7,3.92,"crackle",-23,"Lưỡi xay chạm nhựa"),
        fx(7,5.97,"bubble",-24,"Hạt vào nước"),
        fx(7,13.94,"stamp",-25,"Tô phần khối lượng thất thoát"),
        fx(8,1.78,"reveal",-25,"Trở lại vi sinh vật"),
        fx(8,5.13,"bubble",-21,"Mở khí"),
        fx(8,11.19,"lib:chuyen_canh/glassy_transition_01",-26,"Qua lọc"),
        fx(8,12.74,"sparkle",-30,"Cá bơi trở lại")]),
    master=dict(lufs=-14.,tran_db=-2.3),khep_cuoi_s=.6)

