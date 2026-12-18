"""Mercury Y • Animation times in seconds, re-timed only once by core.timeline."""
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
from .scenes.scene_08 import khung8

TEN = 'Vì sao phải soi một nhúm bụi bằng nhiều loại ánh sáng?'
CORE_MIN = (1,0,1)
TU_DONG_AM = False
GOC = Path(__file__).parent
CANH = [
 (1,'Sàn sạch?',khung1,5.9,False,False),
 (2,'Chiếu sát sàn',khung2,9.06,.19,False),
 (3,'Bụi gì?',khung3,6.98,.24,False),
 (4,'Mercury Y',khung4,11.30,.32,False),
 (5,'Ít sắt',khung5,10.05,.21,False),
 (6,'Nhiệt',khung6,8.50,.19,False),
 (7,'Dấu vân tay',khung7,12.17,False,False),
 (8,'Mở đáp án',khung8,14.11,.16,True)]
# Chia tại chỗ ngắt nghĩa. Mốc ASR không tin cậy dùng giây tự kiểm trên WAV.
chunks = [
 [(0,'Sàn trông [sạch bong.]'),(1.77,'Bật [đèn xanh]'),(2.61,'trên [máy hút bụi] lên,'),(3.9,'[bụi] ở đâu ra mà [nhiều thế?]')],
 [(0,'Ở một số [đầu hút,]'),(.93,'ánh sáng [chiếu sát mặt sàn]'),(2.77,'khiến từng hạt bụi [đổ bóng dài.]'),(4.61,'Mắt ta lại [rất nhạy]'),(5.76,'với ánh sáng [xanh lá,]'),(7.15,'nên [bụi] càng [nổi bật.]')],
 [(0,'Đèn xanh giúp bạn thấy [bụi ở đâu.]'),(2.12,'Nhưng nếu muốn biết [đấy là bụi gì,]'),(4.37,'liệu chỉ nhìn [ánh sáng] từ nó'),(5.76,'có [đủ] không?')],
 [(0,'Để thử cách tìm [khoáng vật]'),(1.32,'trên [Sao Thủy,]'),(2.4,'các nhà khoa học'),(3.72,'pha một loại [bột mô phỏng]'),(5.48,'bề mặt [hành tinh này.]'),(7.05,'Họ [gửi mẫu] đến'),(8.05,'nhiều [phòng thí nghiệm,]'),(9.42,'nhưng [giấu kín công thức.]')],
 [(0,'Dùng [tia X,]'),(.69,'họ biết trong mẫu có [rất ít sắt.]'),(3.37,'Đo thêm [ánh sáng]'),(4.44,'[hắt lại] từ bụi,'),(5.78,'họ [thu hẹp] được danh sách,'),(7.45,'nhưng vẫn chưa [gọi tên] được'),(8.76,'từng [khoáng vật.]')],
 [(0,'[Một nhóm khác]'),(.64,'làm nóng [mẫu bụi]'),(1.77,'rồi dùng [máy dò]'),(2.71,'để thu [tia hồng ngoại]'),(4.05,'do [chính nó] phát ra.'),(5.64,'Trên [biểu đồ,]'),(6.47,'những [chỗ lõm] hiện rõ.')],
 [(0,'Vì sao lại [lõm?]'),(1.3,'Trong mỗi [khoáng vật,]'),(2.27,'các [nguyên tử] sắp xếp'),(3.44,'và [rung động] theo cách riêng.'),(5.46,'Vì thế, khoáng vật'),(6.65,'[phát xạ kém hơn]'),(7.59,'ở một số [bước sóng.]'),(9.22,'Những [chỗ lõm] ấy'),(10.1,'tạo thành một [dấu vân tay.]')],
 [(0,'So những [chỗ lõm] ấy'),(1.13,'với các [mẫu đã biết,]'),(2.36,'họ nhận ra [olivine,]'),(3.86,'một [khoáng vật]'),(4.77,'thường có [màu xanh lục.]'),(6.36,'Mở [đáp án] ra,'),(7.51,'[đúng là có!]'),(8.77,'Bằng cách ấy, ta có thể'),(10.08,'tìm [khoáng vật] trên [Sao Thủy]'),(11.73,'mà chẳng cần [mang bụi]'),(13.04,'về [Trái Đất.]')]]
CHIA_CUM = {k:[(txt,a,ds[i+1][0] if i+1<len(ds) else CANH[k-1][3])
                 for i,(a,txt) in enumerate(ds)] for k,ds in enumerate(chunks,1)}
CUM = phu_de_theo_khung(GOC,CANH,CHIA_CUM)
CUES = cues_tu_moc(GOC / 'voice',CUM)
# Mốc đầu câu sau khoảng nghỉ được căn theo tai, ASR hay gán cả khoảng nghỉ vào từ đầu.
for k in (1,2,3,4,5,7,8):
    CUES[k] = [(a,a) for _,a,_ in CUM[k][1:]]
KHUNG = [(k,ten,co_phu_de(fn,CUM[k]),D,fin,fout) for k,ten,fn,D,fin,fout in CANH]

def fx(k,t,name,db,why):
    return dict(khung=k,t_hh=t,am=name,muc=db,ly_do=why,can='dinh',lech_dinh=0)
AM_THANH=dict(phien_ban=2,giong='ban_B',
    nhac=dict(mood={1:'bi_an',2:'kham_pha',3:'bi_an',4:'khong_gian',5:'kham_pha',6:'kham_pha',7:'bi_an',8:'khong_gian'},duck_db=-12,muc_db=-1.6),
    ambience=None, xuat_stem=True,master=dict(lufs=-14.,tran_db=-2.4),khep_cuoi_s=.7,
    sfx=dict(duck_db=-3,cue=[
    fx(1,1.93,'tick',-28,'Bật đèn'),fx(1,3.79,'whoosh',-31,'Tiến sát bụi'),
    fx(2,3.54,'pop',-31,'Bóng dài ra'),fx(2,6.42,'shimmer',-33,'Mắt bắt sáng'),
    fx(3,1.14,'glass_ping',-31,'Khóa vòng ngắm'),fx(3,5.8,'riser',-32,'Từ hạt lên quỹ đạo'),
    fx(4,3.17,'whoosh',-31,'Vào phòng thí nghiệm'),fx(4,7.54,'pop',-31,'Chia mẫu'),fx(4,9.97,'tick',-29,'Khóa công thức'),
    fx(5,2.08,'glass_ping',-32,'Kết quả nguyên tố'),fx(5,6.58,'tick',-30,'Gạch ứng viên'),
    fx(6,1.26,'whoosh',-33,'Gia nhiệt'),fx(6,7.17,'shimmer',-32,'Đánh dấu phổ'),
    fx(7,2.1,'pop',-32,'Cấu trúc tinh thể'),fx(7,9.97,'whoosh',-32,'Mở vân tay'),
    fx(8,3.15,'glass_ping',-30,'Soi tinh thể'),fx(8,7.53,'ding',-30,'Đúng đáp án'),
    fx(8,9.14,'whoosh',-31,'Về quỹ đạo')]))
