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
TEN = 'Mây che nắng, máy lọc nước lợ lấy điện ở đâu khi chẳng có pin dự trữ?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Trưa nay nắng đẹp, nước từ giếng lợ đang đi vào một chiếc máy chạy bằng điện mặt trời. Mình đặt cốc dưới vòi để bạn xem nước sau khi tách muối.', 0.0, 8.216666666666667)], 2: [('Bỗng một đám mây che ngang dãy tấm thu nắng. Máy chẳng có bộ pin dự trữ điện đáng kể nào. Nếu vẫn cứ bơm nước qua nhanh như lúc nãy, thứ chảy vào cốc sẽ thay đổi ra sao?', 0.0, 11.05)], 3: [('Để tìm câu trả lời, mình mở cái hộp nằm giữa giếng và vòi. Bên trong có nhiều khe nước rất hẹp nằm sát nhau. Thứ tạo vị mặn đang đi qua những khe ấy dưới dạng những hạt mang điện gọi là ion. Có loại dương, có loại âm. Khi đặt chúng trong điện trường, hai loại có xu hướng rời nhau, đi về hai phía trái ngược.', 0.0, 19.3)], 4: [('Điều giúp mình lấy được một dòng nước nhạt hơn là những vách ngăn. Vách bên này cho ion dương đi qua dễ hơn, vách bên kia lại ưu tiên ion âm. Xếp các vách xen kẽ cho đúng, có những khe mất bớt cả hai loại ion, trong khi các khe hàng xóm nhận thêm. Ra cuối hộp, mình gom riêng nước ít muối và nước đậm muối.', 0.0, 19.85)], 5: [('Giờ quay lại đám mây. Khi công suất điện giảm, mỗi giây máy có thể chuyển được ít ion hơn. Nếu trong giây ấy mình vẫn đưa qua từng ấy nước lợ, lượng muối lấy ra trên mỗi cốc có thể giảm. Bạn thử nghĩ đến một quầy soát vé vừa bớt đi một nhân viên, trong khi số khách ùa đến mỗi phút vẫn y như cũ.', 0.0, 18.566666666666666)], 6: [('Cách nhóm kỹ sư chọn là cho cái bơm cùng tham gia. Khi điện ít đi, máy có thể giảm lượng nước đưa qua và điều chỉnh dòng điện cho phù hợp. Vừa ló nắng, có thêm điện, nó lại tăng nhịp làm việc. Hệ điều khiển kiểm tra công suất nhiều lần mỗi giây. Lúc này thứ thay đổi thấy rõ ở vòi là mất bao lâu chiếc cốc mới đầy.', 0.0, 20.25)], 7: [('Trong sáu tháng thử ở New Mexico, có ngày hệ thống cho tới năm nghìn lít nước. Tính trung bình, nó dùng được hơn chín mươi tư phần trăm lượng điện do dãy pin mặt trời tạo ra. Cẩn thận với con số ấy nhé. Nó kể có bao nhiêu điện được tận dụng, còn muốn biết cốc nước đã mất bao nhiêu muối, ta phải đo nước ở hai đầu.', 0.0, 19.0)], 8: [('Vậy buổi tối không còn nắng thì sao? Nếu cả nhà cần nước vào giờ ăn tối, đâu nhất thiết phải đợi đúng giờ ấy mới cho máy lọc chạy. Mình có thể hứng phần nước đã xử lý lúc trời sáng vào bồn để dùng sau. Bạn đi tìm chỗ cất điện từ đầu phim. Có khi thứ đáng dành chỗ để cất trước lại là nước.', 0.0, 17.966666666666665)]}
DAN_CHU = {1: [['tc', 'word', '9CF5F0', 'Trưa nay nắng đẹp,|nước từ giếng lợ'], ['tc', 'word', '9CF5F0', 'đang đi vào một chiếc|máy chạy bằng điện mặt trời.'], ['tc', 'word', '9CF5F0', 'Mình đặt cốc dưới vòi|để bạn xem nước sau khi'], ['tc', 'word', '9CF5F0', '*tách muối.']], 2: [['bc', 'word', 'FFE295', 'Bỗng một đám mây che|ngang dãy tấm thu nắng.'], ['bc', 'word', 'FFE295', 'Máy chẳng có bộ pin|dự trữ điện đáng kể nào.'], ['bc', 'word', 'FFE295', 'Nếu vẫn cứ bơm nước|qua nhanh như lúc nãy,'], ['bc', 'word', 'FFE295', 'thứ chảy vào cốc sẽ|*thay đổi'], ['bc', 'word', 'FFE295', 'ra sao?']], 3: [['tc', 'word', '9CF5F0', 'Để tìm câu trả lời,|mình mở cái hộp'], ['tc', 'word', '9CF5F0', 'nằm giữa giếng và vòi.'], ['tc', 'word', '9CF5F0', 'Bên trong có nhiều khe|nước rất hẹp nằm sát nhau.'], ['tc', 'word', '9CF5F0', 'Thứ tạo vị mặn đang đi|qua những khe ấy dưới dạng'], ['tc', 'word', '9CF5F0', 'những hạt mang điện gọi là ion.'], ['tc', 'word', '9CF5F0', 'Có loại dương, có loại âm.'], ['tc', 'word', '9CF5F0', 'Khi đặt chúng trong|điện trường, hai loại'], ['tc', 'word', '9CF5F0', 'có xu hướng rời nhau,|đi về hai phía'], ['tc', 'word', '9CF5F0', '*trái ngược.']], 4: [['bc', 'word', 'FFE295', 'Điều giúp mình lấy|được một dòng nước nhạt'], ['bc', 'word', 'FFE295', 'hơn là những vách ngăn.'], ['bc', 'word', 'FFE295', 'Vách bên này cho|ion dương đi qua dễ hơn,'], ['bc', 'word', 'FFE295', 'vách bên kia|lại ưu tiên ion âm.'], ['bc', 'word', 'FFE295', 'Xếp các vách xen kẽ cho đúng,|có những khe mất'], ['bc', 'word', 'FFE295', 'bớt cả hai loại ion,|trong khi các khe'], ['bc', 'word', 'FFE295', 'hàng xóm nhận thêm.'], ['bc', 'word', 'FFE295', 'Ra cuối hộp, mình|*gom riêng'], ['bc', 'word', 'FFE295', 'nước ít muối|và nước đậm muối.']], 5: [['tc', 'word', '9CF5F0', 'Giờ quay lại đám mây.'], ['tc', 'word', '9CF5F0', 'Khi công suất điện giảm,|mỗi giây máy có thể'], ['tc', 'word', '9CF5F0', 'chuyển được ít ion hơn.'], ['tc', 'word', '9CF5F0', 'Nếu trong giây ấy mình vẫn|đưa qua từng ấy nước lợ,'], ['tc', 'word', '9CF5F0', 'lượng muối lấy ra trên|mỗi cốc có thể giảm.'], ['tc', 'word', '9CF5F0', 'Bạn thử nghĩ|đến một quầy soát vé'], ['tc', 'word', '9CF5F0', 'vừa bớt đi một nhân viên,|trong khi số khách ùa'], ['tc', 'word', '9CF5F0', 'đến mỗi phút vẫn y như cũ.']], 6: [['bc', 'word', 'FFE295', 'Cách nhóm kỹ sư chọn là|cho cái bơm cùng tham gia.'], ['bc', 'word', 'FFE295', 'Khi điện ít đi,|máy có thể giảm lượng'], ['bc', 'word', 'FFE295', 'nước đưa qua và điều|chỉnh dòng điện cho phù hợp.'], ['bc', 'word', 'FFE295', 'Vừa ló nắng, có thêm điện,|nó lại tăng nhịp làm việc.'], ['bc', 'word', 'FFE295', 'Hệ điều khiển|kiểm tra công suất'], ['bc', 'word', 'FFE295', '*nhiều lần|mỗi giây.'], ['bc', 'word', 'FFE295', 'Lúc này thứ thay đổi|thấy rõ ở vòi là mất'], ['bc', 'word', 'FFE295', 'bao lâu chiếc cốc mới đầy.']], 7: [['tc', 'word', '9CF5F0', 'Trong sáu tháng|thử ở New Mexico,'], ['tc', 'word', '9CF5F0', 'có ngày hệ thống cho|tới năm nghìn lít nước.'], ['tc', 'word', '9CF5F0', 'Tính trung bình,|nó dùng được hơn chín mươi|tư phần trăm lượng điện do'], ['tc', 'word', '9CF5F0', 'dãy pin mặt trời tạo ra.'], ['tc', 'word', '9CF5F0', 'Cẩn thận với con số ấy nhé.'], ['tc', 'word', '9CF5F0', 'Nó kể có bao|nhiêu điện được tận dụng,'], ['tc', 'word', '9CF5F0', 'còn muốn biết cốc nước|đã mất bao nhiêu muối, ta phải'], ['tc', 'word', '9CF5F0', '*đo nước|ở hai đầu.']], 8: [['bc', 'word', 'FFE295', 'Vậy buổi tối|không còn nắng thì sao?'], ['bc', 'word', 'FFE295', 'Nếu cả nhà cần|nước vào giờ ăn tối,'], ['bc', 'word', 'FFE295', 'đâu nhất thiết phải đợi đúng|giờ ấy mới cho máy lọc chạy.'], ['bc', 'word', 'FFE295', 'Mình có thể hứng phần|nước đã xử lý lúc trời'], ['bc', 'word', 'FFE295', 'sáng vào bồn để dùng sau.'], ['bc', 'word', 'FFE295', 'Bạn đi tìm chỗ|cất điện từ đầu phim.'], ['bc', 'word', 'FFE295', 'Có khi thứ đáng dành chỗ|để cất trước lại'], ['bc', 'word', 'FFE295', '*là nước.']]}
GIU_CUM = {1: ['giếng lợ', 'mặt trời'], 2: ['bộ pin'], 3: ['điện trường', 'ion'], 4: ['ion dương', 'ion âm'], 5: ['nước lợ', 'quầy soát vé', 'có thể'], 6: ['dòng điện', 'chiếc cốc', 'có thể'], 7: ['New Mexico', 'điện'], 8: ['buổi tối', 'ăn tối', 'có thể']}
CANH = [
    (1, 'Cốc hứng nước', khung1, 8.216666666666667, False, False),
    (2, 'Bóng mây', khung2, 11.05, 0.18, False),
    (3, 'Hạt điện tích', khung3, 19.3, 0.18, False),
    (4, 'Vách chọn ion', khung4, 19.85, 0.18, False),
    (5, 'Vận tốc chuyển ion', khung5, 18.566666666666666, 0.18, False),
    (6, 'Nhịp bơm', khung6, 20.25, 0.18, False),
    (7, 'Lượng nước và điện', khung7, 19.0, 0.18, False),
    (8, 'Bồn chứa', khung8, 17.966666666666665, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 5.21, 'am': 'bubble', 'muc': -36, 'ly_do': 'Vài giọt nước đầu gặp đáy cốc dưới vòi.'}, {'khung': 3, 't_hh': 14.52, 'am': 'blip', 'muc': -36, 'ly_do': 'Bắt đầu đặt điện trường giữa hai điện cực.'}, {'khung': 5, 't_hh': 10.61, 'am': 'swish', 'muc': -36, 'ly_do': 'Cắt cảnh từ máy lọc sang quầy soát vé.'}, {'khung': 8, 't_hh': 13.87, 'am': 'bubble', 'muc': -36, 'ly_do': 'Nước từ bồn vào cốc buổi tối.'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
