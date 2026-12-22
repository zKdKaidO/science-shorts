"""Thay các khung kỹ thuật theo shot_plan.md. Mỗi lớp nền có thể tắt riêng."""
from pathlib import Path
from tools.moc_phu_de import cues_tu_moc
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from .captions import phu_de_theo_khung, co_phu_de
TEN = 'Mỏ chim ruồi khép ở giữa, mật hoa đi qua bằng đường nào?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Có một đoạn trong chuyến đi của giọt mật hoa mà mình cứ tưởng chỉ cần một cái ống hút là giải thích xong. Đoạn từ đầu mỏ chim ruồi đến tận cổ họng.', 0.0, 9.883333333333333)], 2: [('Bạn nhìn chiếc mỏ dài, nhỏ, thẳng tắp này xem. Nếu đặt cạnh một bông hoa sâu hun hút, trông nó chẳng khác gì cái ống người ta đã cắm sẵn vào hộp sữa.', 0.0, 10.283333333333333)], 3: [('Bây giờ mình thay bông hoa bằng một máng đựng nước đường trong suốt. Con chim vẫn có thể thò mỏ vào ăn. Chỉ có điều lần này ta được đứng bên kia vách để nhìn. Tua chậm lại, có một thứ còn dài hơn đầu mỏ vừa thò ra. Nó chạm vào nước, thu lại, rồi gần như ngay lập tức đã thò ra lần nữa.', 0.0, 18.5)], 4: [('Đấy là lưỡi chim. Ở đầu lưỡi có những phần rất mảnh có thể mở ra để lấy mật và giữ chất lỏng khi rút về. Vậy là mình đi được nửa đường rồi. Nhưng giờ con chim sắp đưa lưỡi ra ngoài lấy chuyến tiếp theo. Nếu mật vẫn còn nằm ở đầu mỏ, cái lưỡi đi ra chẳng kéo nó theo trở lại hay sao?', 0.0, 19.0)], 5: [('Để theo kịp chuyện xảy ra tiếp theo, một nhóm nghiên cứu đã quay tốc độ cao chim ruồi thuộc sáu loài ở các máng ăn trong suốt. Họ còn đối chiếu với ảnh chụp cắt lớp của các mẫu chim. Mình đánh dấu ba chỗ cho bạn dễ theo dõi. Một chấm ở chót mỏ, một chấm ở giữa, chấm còn lại ngay sát mặt con chim.', 0.0, 19.616666666666667)], 6: [('Khi lưỡi vươn ra, chỉ có chót mỏ hé mở. Lưỡi mang mật về, chót mỏ khép lại. Và đây là lúc bạn để ý chấm sát mặt. Trong khi đoạn giữa hai bên mỏ vẫn áp chặt, phần gốc lại hé ra một chút. Chiếc mỏ dài trông cứng đờ lúc nãy thực ra có thể uốn ở những chỗ khác nhau trong cùng một nhịp.', 0.0, 18.45)], 7: [('Bạn hình dung một ống nhỏ có thành mềm. Mình làm rộng thêm khoang phía trong, chất lỏng từ phía trước có thể được hút về phía khoang ấy. Trong mỏ chim, những khoảng trống phía trong vẫn cho mật đi qua khi mép mỏ khép lại. Nhờ thế, phần mật vừa đem về tiến sâu hơn, còn đầu lưỡi đã rảnh để quay ra lấy thêm.', 0.0, 20.416666666666668)], 8: [('Mình trả đoạn phim về tốc độ thật. Chỉ trong một giây, nhiều loài chim ruồi có thể lặp lại chuỗi động tác ấy từ mười đến mười lăm lần. Giờ bạn thử nhìn chấm nhỏ sát mặt chim lần nữa. Ngay cả khi mắt mình chỉ thấy một cái que đứng im giữa bông hoa, ở hai đầu cái que ấy, hai cánh cửa đang thay nhau mở.', 0.0, 19.333333333333332)]}
DAN_CHU = {1: [['tc', 'word', 'FFE392', 'Có một đoạn trong chuyến|đi của giọt mật hoa'], ['tc', 'word', 'FFE392', 'mà mình cứ tưởng chỉ|cần một cái ống hút'], ['tc', 'word', 'FFE392', 'là giải thích xong.'], ['tc', 'word', 'FFE392', 'Đoạn từ đầu mỏ|chim ruồi đến tận'], ['tc', 'word', 'FFE392', '*cổ họng.']], 2: [['tc', 'word', 'FFE392', 'Bạn nhìn chiếc mỏ dài,|nhỏ, thẳng tắp này xem.'], ['tc', 'word', 'FFE392', 'Nếu đặt cạnh|một bông hoa sâu hun hút,'], ['tc', 'word', 'FFE392', 'trông nó chẳng khác gì cái|*ống'], ['tc', 'word', 'FFE392', 'người ta đã cắm|sẵn vào hộp sữa.']], 3: [['bl', 'word', 'FFE392', 'Bây giờ mình thay|bông hoa bằng một máng'], ['bl', 'word', 'FFE392', 'đựng nước đường trong suốt.'], ['bl', 'word', 'FFE392', 'Con chim vẫn có thể|thò mỏ vào ăn.'], ['bl', 'word', 'FFE392', 'Chỉ có điều|lần này ta được đứng'], ['tc', 'word', 'FFE392', 'bên kia vách để nhìn.'], ['tc', 'word', 'FFE392', '*Tua chậm|lại, có một thứ còn dài'], ['tc', 'word', 'FFE392', 'hơn đầu mỏ vừa thò ra.'], ['tc', 'word', 'FFE392', 'Nó chạm vào nước, thu lại,|rồi gần như ngay lập'], ['tc', 'word', 'FFE392', 'tức đã thò ra lần nữa.']], 4: [['tc', 'word', 'FFE392', 'Đấy là lưỡi chim.'], ['tc', 'word', 'FFE392', 'Ở đầu lưỡi có những phần|rất mảnh có thể mở ra'], ['tc', 'word', 'FFE392', 'để lấy mật và giữ|chất lỏng khi rút về.'], ['tc', 'word', 'FFE392', 'Vậy là mình đi|được nửa đường rồi.'], ['tc', 'word', 'FFE392', 'Nhưng giờ con chim|sắp đưa lưỡi ra'], ['bc', 'word', 'FFE392', 'ngoài lấy chuyến tiếp theo.'], ['bc', 'word', 'FFE392', 'Nếu mật vẫn còn|nằm ở đầu mỏ,'], ['bc', 'word', 'FFE392', 'cái lưỡi đi ra chẳng|*kéo nó'], ['bc', 'word', 'FFE392', 'theo trở lại hay sao?']], 5: [['bl', 'word', 'FFE392', 'Để theo kịp chuyện|xảy ra tiếp theo,'], ['bl', 'word', 'FFE392', 'một nhóm nghiên cứu|đã quay tốc độ cao'], ['bl', 'word', 'FFE392', 'chim ruồi thuộc sáu loài|ở các máng ăn trong suốt.'], ['bl', 'word', 'FFE392', 'Họ còn đối chiếu với ảnh chụp|cắt lớp của các mẫu chim.'], ['tc', 'word', 'FFE392', 'Mình đánh dấu|*ba chỗ'], ['tc', 'word', 'FFE392', 'cho bạn dễ theo dõi.'], ['tc', 'word', 'FFE392', 'Một chấm ở chót mỏ,|một chấm ở giữa,'], ['tc', 'word', 'FFE392', 'chấm còn lại ngay|sát mặt con chim.']], 6: [['tc', 'word', 'FFE392', 'Khi lưỡi vươn ra,|chỉ có chót mỏ hé mở.'], ['tc', 'word', 'FFE392', 'Lưỡi mang mật về,|chót mỏ khép lại.'], ['tc', 'word', 'FFE392', 'Và đây là lúc bạn|để ý chấm sát mặt.'], ['tc', 'word', 'FFE392', 'Trong khi đoạn giữa hai|bên mỏ vẫn áp chặt,'], ['bl', 'word', 'FFE392', 'phần gốc lại|*hé ra'], ['bl', 'word', 'FFE392', 'một chút.'], ['bl', 'word', 'FFE392', 'Chiếc mỏ dài trông cứng đờ|lúc nãy thực ra có thể'], ['bl', 'word', 'FFE392', 'uốn ở những chỗ khác|nhau trong cùng một nhịp.']], 7: [['tc', 'word', 'FFE392', 'Bạn hình dung một ống|nhỏ có thành mềm.'], ['tc', 'word', 'FFE392', 'Mình làm rộng thêm|khoang phía trong, chất lỏng'], ['tc', 'word', 'FFE392', 'từ phía trước có thể được|*hút về'], ['tc', 'word', 'FFE392', 'phía khoang ấy.'], ['tc', 'word', 'FFE392', 'Trong mỏ chim,|những khoảng trống phía trong'], ['bl', 'word', 'FFE392', 'vẫn cho mật đi qua|khi mép mỏ khép lại.'], ['bl', 'word', 'FFE392', 'Nhờ thế, phần mật|vừa đem về tiến sâu hơn,'], ['bl', 'word', 'FFE392', 'còn đầu lưỡi đã rảnh|để quay ra lấy thêm.']], 8: [['bc', 'word', 'FFE392', 'Mình trả đoạn phim|về tốc độ thật.'], ['bc', 'word', 'FFE392', 'Chỉ trong một giây,|nhiều loài chim ruồi có thể'], ['bc', 'word', 'FFE392', 'lặp lại chuỗi động tác ấy|từ mười đến mười lăm lần.'], ['bc', 'word', 'FFE392', 'Giờ bạn thử nhìn chấm|nhỏ sát mặt chim lần nữa.'], ['tc', 'word', 'FFE392', 'Ngay cả khi mắt mình|chỉ thấy một cái que'], ['tc', 'word', 'FFE392', 'đứng im giữa bông hoa,|ở hai đầu cái que ấy,'], ['tc', 'word', 'FFE392', '*hai cánh cửa|đang thay nhau mở.']]}
GIU_CUM = {1: ['mật hoa', 'ống hút'], 2: ['bông hoa', 'hộp sữa'], 3: ['nước đường', 'đầu mỏ', 'có thể'], 4: ['đầu lưỡi', 'chất lỏng', 'có thể'], 5: ['sáu loài', 'cắt lớp', 'độ cao', 'tốc độ'], 6: ['chót mỏ', 'phần gốc', 'có thể'], 7: ['chất lỏng', 'khoảng trống', 'có thể'], 8: ['một giây', 'mười lăm', 'tốc độ', 'có thể']}
CANH = [
    (1, 'Một giọt mật và đầu chim, mắt tròn phản quang, mỏ nhọn.', khung1, 9.883333333333333, False, False),
    (2, 'Chim lơ lửng trước cánh hoa hồng và ống sữa.', khung2, 10.283333333333333, 0.18, False),
    (3, 'Máng kính hẹp, bờ nước và lưỡi mảnh.', khung3, 18.5, 0.18, False),
    (4, 'Hai nhánh đầu lưỡi có dải mép mỏng và mật mắc giữa.', khung4, 19.0, 0.18, False),
    (5, 'Ống kính, lát cắt mỏ và ba mốc.', khung5, 19.616666666666667, 0.18, False),
    (6, 'Hai hàm chim nghiêng và ba mốc giữ cố định.', khung6, 18.45, 0.18, False),
    (7, 'Một ống mềm trong với giọt màu mật.', khung7, 20.416666666666668, 0.18, False),
    (8, 'Chim ruồi ở ống hoa đỏ, đồng hồ ngắn và hàng vạch.', khung8, 19.333333333333332, 0.18, False),
]
GOC = Path(__file__).parent
CUM = phu_de_theo_khung(GOC, CANH, CHIA_CUM)
if DAN_CHU:
    # Whole-scene validation spans are superseded by the actual cards below.
    CHIA_CUM = {k: v for k, v in CHIA_CUM.items() if k not in DAN_CHU}
    from core.chu_dong import bind, layout
    from tools import loi_doc
    marks = loi_doc.nhip_chu(GOC / "voice")
    cards = {}
    for k, _, _, D, *_ in CANH:
        if k in DAN_CHU:
            words = " ".join(text for text, _, _ in CUM[k])
            cards[k] = layout(words, DAN_CHU[k], D, marks.get(f"{k:02d}", ()), keep=GIU_CUM.get(k, ()))
            CUM[k] = [(card.text, card.start, card.end) for card in cards[k]]
    if set(cards) != set(DAN_CHU):
        raise ValueError("DAN_CHU có số khung ngoài CANH")
# Mốc trong cards đã theo thời gian thực. Chỉ ánh xạ phần còn lại.
legacy = {k: v for k, v in CUM.items() if k not in DAN_CHU}
CUES = cues_tu_moc(GOC / "voice", legacy) if legacy else {}
KHUNG = [(k, ten, bind(fn, cards[k]) if k in DAN_CHU else co_phu_de(fn, CUM[k]), D, vao, ra)
         for k, ten, fn, D, vao, ra in CANH]

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'nhe_nhang', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 1.95, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Giọt mật bắt sáng'}, {'khung': 2, 't_hh': 4.86, 'am': 'swish', 'muc': -35, 'ly_do': 'Chuyển từ hoa thật về góc ngang'}, {'khung': 2, 't_hh': 8.66, 'am': 'tick', 'muc': -35, 'ly_do': 'Ống hút chạm hộp'}, {'khung': 3, 't_hh': 1.95, 'am': 'click', 'muc': -35, 'ly_do': 'Máng kính vào chỗ'}, {'khung': 3, 't_hh': 13.06, 'am': 'blip', 'muc': -35, 'ly_do': 'Chạm mặt nước'}, {'khung': 4, 't_hh': 4.32, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Đầu lưỡi xòe'}, {'khung': 4, 't_hh': 10.88, 'am': 'swish', 'muc': -35, 'ly_do': 'Lùi về chót mỏ'}, {'khung': 5, 't_hh': 2.37, 'am': 'click', 'muc': -35, 'ly_do': 'Mở máy ghi hình'}, {'khung': 5, 't_hh': 12.96, 'am': 'tick', 'muc': -35, 'ly_do': 'Đánh dấu chót'}, {'khung': 5, 't_hh': 14.6, 'am': 'tick', 'muc': -35, 'ly_do': 'Đánh dấu giữa'}, {'khung': 5, 't_hh': 16.27, 'am': 'tick', 'muc': -35, 'ly_do': 'Đánh dấu gốc'}, {'khung': 6, 't_hh': 4.4, 'am': 'click', 'muc': -35, 'ly_do': 'Đầu mỏ khép'}, {'khung': 6, 't_hh': 11.05, 'am': 'blip', 'muc': -35, 'ly_do': 'Khoang gốc mở'}, {'khung': 7, 't_hh': 4.52, 'am': 'swish', 'muc': -35, 'ly_do': 'Thành ống nở'}, {'khung': 7, 't_hh': 14.9, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Mật về sâu'}, {'khung': 8, 't_hh': 2.76, 'am': 'tick', 'muc': -35, 'ly_do': 'Đủ một giây'}, {'khung': 8, 't_hh': 9.62, 'am': 'swish', 'muc': -35, 'ly_do': 'Trở lại cận cảnh'}, {'khung': 8, 't_hh': 17.49, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Chốt hai đầu mở luân phiên'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.95
KHUNG[1][2].hold_after = 0.8166666666666667
KHUNG[2][2].hold_after = 1.0166666666666666
KHUNG[3][2].hold_after = 1.1333333333333333
KHUNG[4][2].hold_after = 1.1666666666666667
KHUNG[5][2].hold_after = 1.2333333333333334
KHUNG[6][2].hold_after = 1.15
KHUNG[7][2].hold_after = 1.05
