"""Biển Bắc — bản 2 đã duyệt. Thời gian cục bộ theo từng WAV, không đổi tốc độ giọng."""
from pathlib import Path
from tools.moc_phu_de import cues_tu_moc
from .captions import phu_de_theo_khung, co_phu_de
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7

TEN = "Tua-bin gió làm bùn dưới đáy biển đổi chỗ thế nào?"
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
MB_CHU = False
XF = .10
GOC = Path(__file__).resolve().parent
CANH = [
    (1, "Bùn đi đâu mất?", khung1, 9.99, True, False),
    (2, "Hạt bùn ra biển", khung2, 8.99, XF, False),
    (3, "Tua ngược hành trình", khung3, 11.65, XF, False),
    (4, "Xoáy nước ở chân trụ", khung4, 9.15, XF, False),
    (5, "Gió trộn hai lớp nước", khung5, 14.51, XF, False),
    (6, "Hạt bùn dừng giữa đường", khung6, 11.44, XF, False),
    (7, "Bãi bùn ở xa", khung7, 14.29, XF, True),
]

BANG = {
1:[(0,"Những [cánh quạt] này"),(.76,"chẳng hề [chạm vào nước]."),
   (2.36,"Vậy mà tận [dưới đáy biển],"),(4.1,"một bãi bùn [cách đó rất xa]"),
   (6.01,"lại có thể nhận được [ít bùn hơn]."),(8.26,"Thế [bùn đi đâu mất]?")],
2:[(0,"Thử đi theo [một hạt bùn]"),(1.17,"vừa trôi từ [sông ra biển]."),
   (2.8,"Hạt bùn [nhỏ xíu],"),(4.03,"chìm [rất chậm]."),(5.24,"Trong lúc nó còn [lơ lửng],"),
   (6.72,"dòng nước đã kịp đưa nó [đi xa].")],
3:[(0,"Cứ thế, nó có thể"),(1.02,"trôi [dọc bờ biển],"),(2.14,"đến tận [bãi bùn này]"),
   (3.39,"rồi mới [lắng xuống]."),(4.72,"Giờ thử [tua ngược lại]."),(6.47,"Vẫn [hạt bùn ấy],"),
   (7.62,"nhưng lần này,"),(8.55,"trên đường đi có thêm"),(9.69,"cả một rừng [tua-bin gió].")],
4:[(0,"Nước chảy qua [chân trụ],"),(1.73,"cuộn thành những [xoáy nhỏ],"),
   (3.04,"có thể [cuốn cả bùn]"),(4.39,"[dưới đáy lên]."),(5.62,"Ơ, thế thì hạt bùn"),
   (7.08,"lại càng dễ [trôi xa] chứ nhỉ?")],
5:[(0,"Nhưng còn [gió] thì sao?"),(1.52,"Ở [cửa sông],"),(2.43,"nước ngọt [nhẹ hơn]"),
   (3.47,"nên nổi trên [nước mặn]."),(5.23,"Bình thường, gió [khuấy mặt biển],"),
   (7.27,"giúp hai lớp nước [trộn vào nhau]."),(9.58,"Phía sau [tua-bin],"),
   (10.84,"gió [yếu đi],"),(11.62,"nên hai lớp nước"),(12.67,"cũng [ít trộn vào nhau hơn].")],
6:[(0,"Ở một số nơi,"),(.71,"khi hai lớp nước"),(1.61,"[tách nhau rõ hơn],"),
   (2.57,"dòng chảy [sát đáy]"),(3.55,"cũng [chậm lại]."),(5.03,"Nước chảy chậm,"),
   (6.21,"bùn dễ [lắng xuống hơn]."),(8.05,"Nhìn kìa, [hạt bùn] của mình"),(9.79,"đã [dừng lại giữa đường].")],
7:[(0,"Khi đưa hàng loạt"),(.84,"[trang trại điện gió]"),(1.77,"vào mô hình [Biển Bắc],"),
   (3.13,"các nhà khoa học thấy"),(4.26,"một phần bùn [lắng lại]"),(5.48,"quanh các [tua-bin]."),
   (6.87,"Thế là [ít bùn]"),(7.91,"trôi tới [bãi ở xa]."),(9.78,"Hóa ra, [bùn chẳng biến mất]."),
   (11.91,"Nó chỉ [lắng xuống sớm hơn] thôi.")],
}
CHIA_CUM = {k:[(s,t,lines[i+1][0] if i+1<len(lines) else D-.14)
               for i,(t,s) in enumerate(lines)]
            for k,_,_,D,_,_ in CANH for lines in [BANG[k]]}
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
CUES = cues_tu_moc(GOC / "voice", CUM)
KHUNG = [(k,ten,co_phu_de(fn,CUM[k]),D,vao,ra) for k,ten,fn,D,vao,ra in CANH]


def fx(k,t,name,level,reason,start=False):
    return dict(khung=k,t_hh=t,am=name,muc=level,ly_do=reason,
                can="dau" if start else "dinh",lech_dinh=0)


WIND = "lib:moi_truong_thanh_pho/wind_gust_01"
AM_THANH = dict(
    phien_ban=2, giong="ban_B", xuat_stem=True,
    nhac=dict(mood={1:"bi_an",2:"kham_pha",3:"kham_pha",4:"bi_an",
                    5:"kham_pha",6:"nhe_nhang",7:"nhe_nhang"},duck_db=-12,muc_db=-1.5),
    ambience=None,
    sfx=dict(duck_db=-4,cue=[
        fx(1,.04,WIND,-31,"Gió trên mặt biển",True),
        fx(1,3.27,"whoosh",-29,"Lặn qua mặt biển"),
        fx(1,8.45,"question",-32,"Dấu hỏi dưới biển"),
        fx(2,2.84,"bubble",-36,"Thu vào hạt bùn"),
        fx(2,6.44,"swish",-31,"Dòng nước đẩy hạt"),
        fx(3,4.13,"glass_ping",-29,"Đến bãi lần đầu"),
        fx(3,5.47,"whoosh_rev",-28,"Đường đi tua ngược"),
        fx(3,9.78,"pop",-29,"Trụ mọc trên bản đồ"),
        fx(4,3.87,"bubble",-29,"Bùn cuộn lên"),
        fx(4,5.85,"question",-32,"Dấu hỏi cạnh hạt"),
        fx(5,5.31,WIND,-30,"Gió làm nước trộn",True),
        fx(5,9.78,"swish",-31,"Trở về cánh quạt"),
        fx(6,2.91,"downlifter",-32,"Máy hạ sát đáy"),
        fx(6,8.73,"ding",-31,"Hạt chạm đáy"),
        fx(7,4.81,"reveal",-31,"Lộ ra hai điểm dừng"),
    ]),master=dict(lufs=-14.,tran_db=-2.3),khep_cuoi_s=.65)
