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
TEN = 'Nước làm phô mai giúp lấy vàng từ máy tính cũ thế nào?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Mình có hai mươi bo mạch máy tính cũ và một bình chất lỏng còn lại sau khi người ta làm phô mai. Nếu bảo trong hai thứ này có vàng, chắc bạn chỉ ngay vào mấy chỗ lấp lánh trên bo mạch.', 0.0, 11.783333333333333)], 2: [('Thế còn bình kia, mình mang tới đây làm gì? Để trả lời, bạn cứ nhìn hạt kim loại nhỏ xíu trên đầu ngón tay trong hình minh họa.', 0.0, 7.8)], 3: [('Hạt thật thu được trong một thí nghiệm ở Thụy Sĩ nặng khoảng bốn trăm năm mươi miligam. Mình sẽ để nó trên cân đến cuối phim, vì lát nữa còn phải trừ đi một chút. Trước hết, muốn lấy được vàng khỏi đám linh kiện này, ta gặp rắc rối ngay ở chỗ chúng chứa rất nhiều kim loại khác, chẳng hạn như đồng.', 0.0, 19.1)], 4: [('Ở phòng thí nghiệm, sau khi tách phần kim loại ra và xử lý bằng hóa chất chuyên dụng, các nhà nghiên cứu có một dung dịch chứa nhiều loại ion kim loại. Bạn hình dung những phần tử mang điện ấy đang bơi lẫn vào nhau. Vàng từng nằm ngay trước mắt trên bo mạch, giờ lại càng khó nhặt ra hơn. Một cái rây thông thường chẳng giúp được mấy.', 0.0, 20.933333333333334)], 5: [('Đến lượt bình nước còn lại từ khâu làm phô mai. Trong đó vẫn có những phân tử đạm. Nhóm nghiên cứu đã biến đổi chúng thành các sợi cực nhỏ đan vào nhau, rồi làm khô để có một miếng xốp nhẹ. Cắt ngang miếng xốp, bạn sẽ thấy vô số lối đi, và men theo mỗi lối lại có rất nhiều bề mặt sợi để dung dịch chạm tới.', 0.0, 19.85)], 6: [('Thường khi dùng miếng xốp rửa bát, ta chỉ muốn nó hút được thật nhiều nước. Ở đây, bí quyết lại nằm ở thứ còn bám trên các sợi sau khi dung dịch đã đi qua. Ion của nhiều kim loại có thể bám vào sợi đạm, nhưng ion vàng bám hiệu quả hơn hẳn. Nhờ vậy, miếng xốp gom được phần giàu vàng từ cả một hỗn hợp.', 0.0, 18.8)], 7: [('Sau một bước xử lý nhiệt trong phòng thí nghiệm, người ta thu được những vảy vàng rồi gom chảy chúng thành hạt kim loại mà bạn đã thấy. Giờ lấy cân ra nhé. Hạt nặng khoảng bốn trăm năm mươi miligam, trong đó chừng chín mươi mốt phần trăm là vàng. Phần còn lại là đồng. Tính ra riêng vàng chỉ khoảng bốn trăm mười miligam.', 0.0, 19.983333333333334)], 8: [('Tất nhiên, hai mươi bo mạch khác có thể cho một lượng khác. Nhưng nếu hỏi trong thí nghiệm này, thứ nào trong bình chất lỏng ban đầu đã biến thành vàng, câu trả lời là chẳng có thứ nào cả. Vàng đã ở trên máy tính của mình từ lâu. Phần đạm người ta giữ lại sau khi làm phô mai chỉ giúp tìm nó giữa rất nhiều kim loại khác.', 0.0, 20.333333333333332)]}
DAN_CHU = {1: [['tc', 'word', 'FFE29E', 'Mình có hai mươi bo mạch|máy tính cũ và một bình'], ['tc', 'word', 'FFE29E', 'chất lỏng còn lại sau|khi người ta làm phô mai.'], ['tc', 'word', 'FFE29E', 'Nếu bảo trong hai thứ này có|*vàng,'], ['tc', 'word', 'FFE29E', 'chắc bạn chỉ ngay vào mấy|chỗ lấp lánh trên bo mạch.']], 2: [['bc', 'word', 'FFE38F', 'Thế còn bình kia,|mình mang tới đây làm gì?'], ['bc', 'word', 'FFE38F', 'Để trả lời,|bạn cứ nhìn hạt'], ['bc', 'word', 'FFE38F', 'kim loại nhỏ xíu trên đầu|ngón tay trong hình minh họa.']], 3: [['tc', 'word', 'FFE288', 'Hạt thật thu được trong một thí|nghiệm ở Thụy Sĩ nặng khoảng'], ['tc', 'word', 'FFE288', 'bốn trăm năm mươi miligam.'], ['tc', 'word', 'FFE288', 'Mình sẽ để nó|trên cân đến cuối phim,'], ['tc', 'word', 'FFE288', 'vì lát nữa còn|phải trừ đi một chút.'], ['tc', 'word', 'FFE288', 'Trước hết, muốn lấy được vàng|khỏi đám linh kiện này,'], ['tc', 'word', 'FFE288', 'ta gặp rắc rối ngay|ở chỗ chúng chứa rất nhiều'], ['tc', 'word', 'FFE288', 'kim loại khác, chẳng hạn như|*đồng.']], 4: [['bc', 'word', 'AEE1F5', 'Ở phòng thí nghiệm,|sau khi tách phần'], ['bc', 'word', 'AEE1F5', 'kim loại ra và xử|lý bằng hóa chất chuyên dụng,'], ['bc', 'word', 'AEE1F5', 'các nhà nghiên cứu|có một dung dịch chứa'], ['bc', 'word', 'AEE1F5', 'nhiều loại ion kim loại.'], ['bc', 'word', 'AEE1F5', 'Bạn hình dung những phần|tử mang điện ấy'], ['bc', 'word', 'AEE1F5', 'đang bơi lẫn vào nhau.'], ['bc', 'word', 'AEE1F5', 'Vàng từng nằm ngay|trước mắt trên bo mạch,'], ['bc', 'word', 'AEE1F5', 'giờ lại càng khó nhặt ra hơn.'], ['bc', 'word', 'AEE1F5', 'Một cái rây thông|thường chẳng giúp được mấy.']], 5: [['tc', 'word', 'FFDE91', 'Đến lượt bình nước còn|lại từ khâu làm phô mai.'], ['tc', 'word', 'FFDE91', 'Trong đó vẫn có|những phân tử đạm.'], ['tc', 'word', 'FFDE91', 'Nhóm nghiên cứu đã biến|đổi chúng thành các'], ['tc', 'word', 'FFDE91', '*sợi|cực nhỏ đan vào nhau,'], ['tc', 'word', 'FFDE91', 'rồi làm khô để có|một miếng xốp nhẹ.'], ['tc', 'word', 'FFDE91', 'Cắt ngang miếng xốp,|bạn sẽ thấy vô số lối đi,'], ['tc', 'word', 'FFDE91', 'và men theo mỗi lối|lại có rất nhiều bề mặt'], ['tc', 'word', 'FFDE91', '*sợi|để dung dịch chạm tới.']], 6: [['bc', 'word', 'FFE28D', 'Thường khi dùng miếng xốp|rửa bát, ta chỉ muốn'], ['bc', 'word', 'FFE28D', 'nó hút được thật nhiều nước.'], ['bc', 'word', 'FFE28D', 'Ở đây, bí quyết|lại nằm ở thứ còn'], ['bc', 'word', 'FFE28D', '*bám|trên các sợi sau'], ['bc', 'word', 'FFE28D', 'khi dung dịch đã đi qua.'], ['bc', 'word', 'FFE28D', 'Ion của nhiều kim loại có thể|*bám'], ['bc', 'word', 'FFE28D', 'vào sợi đạm, nhưng ion vàng|*bám'], ['bc', 'word', 'FFE28D', 'hiệu quả hơn hẳn.'], ['bc', 'word', 'FFE28D', 'Nhờ vậy, miếng xốp|gom được phần giàu vàng'], ['bc', 'word', 'FFE28D', 'từ cả một hỗn hợp.']], 7: [['tc', 'word', 'FFDA7D', 'Sau một bước xử lý nhiệt|trong phòng thí nghiệm, người'], ['tc', 'word', 'FFDA7D', 'ta thu được những vảy vàng|rồi gom chảy chúng thành hạt'], ['tc', 'word', 'FFDA7D', 'kim loại mà bạn đã thấy.'], ['tc', 'word', 'FFDA7D', 'Giờ lấy cân ra nhé.'], ['tc', 'word', 'FFDA7D', 'Hạt nặng khoảng bốn|trăm năm mươi miligam,'], ['tc', 'word', 'FFDA7D', 'trong đó chừng chín mươi|mốt phần trăm là vàng.'], ['tc', 'word', 'FFDA7D', 'Phần còn lại là đồng.'], ['tc', 'word', 'FFDA7D', 'Tính ra riêng vàng chỉ khoảng|bốn trăm mười miligam.']], 8: [['bc', 'word', 'FFD78A', 'Tất nhiên, hai mươi|bo mạch khác có thể'], ['bc', 'word', 'FFD78A', 'cho một lượng khác.'], ['bc', 'word', 'FFD78A', 'Nhưng nếu hỏi|trong thí nghiệm này,'], ['bc', 'word', 'FFD78A', 'thứ nào trong bình chất lỏng|ban đầu đã biến thành vàng,'], ['bc', 'word', 'FFD78A', 'câu trả lời là|*chẳng có'], ['bc', 'word', 'FFD78A', 'thứ nào cả.'], ['bc', 'word', 'FFD78A', 'Vàng đã ở trên máy|tính của mình từ lâu.'], ['bc', 'word', 'FFD78A', 'Phần đạm người ta giữ|lại sau khi làm phô mai'], ['bc', 'word', 'FFD78A', 'chỉ giúp tìm nó giữa|rất nhiều kim loại khác.']]}
GIU_CUM = {1: ['bo mạch', 'phô mai'], 2: ['kim loại', 'ngón tay'], 3: ['miligam', 'Thụy Sĩ', 'kim loại'], 4: ['phòng thí nghiệm', 'ion kim loại', 'kim loại'], 5: ['phô mai', 'miếng xốp', 'bề mặt'], 6: ['sợi đạm', 'ion vàng', 'kim loại', 'có thể'], 7: ['vảy vàng', 'miligam', 'kim loại'], 8: ['bo mạch', 'phô mai', 'kim loại', 'có thể']}
CANH = [
    (1, 'Bo máy tính bên bình whey', khung1, 11.783333333333333, False, False),
    (2, 'Hạt trên ngón tay', khung2, 7.8, 0.18, False),
    (3, 'Cân hạt hợp kim', khung3, 19.1, 0.18, False),
    (4, 'Các ion trong chất lỏng', khung4, 20.933333333333334, 0.18, False),
    (5, 'Đạm trong whey', khung5, 19.85, 0.18, False),
    (6, 'Ion và sợi', khung6, 18.8, 0.18, False),
    (7, 'Cân và thành phần hạt', khung7, 19.983333333333334, 0.18, False),
    (8, 'Truy lại nơi chứa vàng', khung8, 20.333333333333332, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 3.47, 'am': 'glass_ping', 'muc': -35, 'ly_do': 'Đáy bình tới mặt bàn'}, {'khung': 1, 't_hh': 10.31, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Lóe sáng ở đầu nối bo'}, {'khung': 2, 't_hh': 4.61, 'am': 'swish', 'muc': -35, 'ly_do': 'Tiến sát hạt đầu ngón'}, {'khung': 3, 't_hh': 2.51, 'am': 'blip', 'muc': -35, 'ly_do': 'Màn cân hiện khối lượng tổng'}, {'khung': 4, 't_hh': 6.02, 'am': 'bubble', 'muc': -35, 'ly_do': 'Tới góc cận dung dịch'}, {'khung': 5, 't_hh': 6.43, 'am': 'swish', 'muc': -35, 'ly_do': 'Từ cuộn đạm tới sợi mảnh'}, {'khung': 6, 't_hh': 1.28, 'am': 'bubble', 'muc': -35, 'ly_do': 'Miếng xốp hút giọt'}, {'khung': 7, 't_hh': 5.68, 'am': 'reveal', 'muc': -35, 'ly_do': 'Các mảnh gom về hạt kim loại'}, {'khung': 7, 't_hh': 9.17, 'am': 'blip', 'muc': -35, 'ly_do': 'Cân trở lại 450 miligam'}, {'khung': 8, 't_hh': 16.1, 'am': 'shimmer', 'muc': -35, 'ly_do': 'Vàng đi từ tiếp điểm tới sợi'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
