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
TEN = 'Ai nuôi sinh vật đáy biển khi lượng thức ăn đo được chẳng đủ?'
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
CHIA_CUM = {1: [('Bạn đi vắng một tháng, để sẵn ba mươi phần thức ăn cho đàn cá. Về nhà, cá vẫn no, nhưng máy cho ăn ghi lại nó mới thả có một nửa. Hoặc chiếc máy đếm sai, hoặc lúc bạn đi vắng còn ai đó đến cho cá ăn. Dưới đáy đại dương từng có một bài toán khá giống thế.', 0.0, 16.466666666666665)], 2: [('Ở nơi ánh nắng không tới, nhiều sinh vật sống nhờ thức ăn rơi từ phía trên xuống. Mảnh vụn sinh vật, chất thải, xác phù du dính vào nhau thành những bông nhỏ. Bật đèn tàu lặn lên, trông hệt như tuyết. Muốn biết bên dưới nhận được bao nhiêu thức ăn, ta có thể đặt những chiếc bẫy để hứng thứ tuyết ấy.', 0.0, 19.333333333333332)], 3: [('Khi so lượng vật chất hữu cơ thu được với nhu cầu của sinh vật dưới đáy, nhiều lúc các nhà khoa học thấy thiếu. Ở vịnh Monterey, ngoài khơi California, một nhóm nghiên cứu để ý đến những thứ xuất hiện rất nhiều trong video quay dưới nước, nhưng lại rất khó mang về nguyên vẹn trong bẫy. Chỉ cần thiết bị khuấy nước hơi mạnh, thứ đang định bắt đã có thể vỡ ra trước mắt người lái.', 0.0, 24.35)], 4: [('Trông chúng giống mấy túi nhầy nhàu nhĩ, cứ thế chìm xuống. Tua ngược cuộc đời một cái túi, bạn sẽ gặp chủ cũ của nó. Một con vật biển có tên larvacean, trông như nòng nọc, có cái đuôi liên tục quẫy. Quanh mình, nó tự tạo ra cả một căn nhà bằng chất nhầy. Lớp lưới phía ngoài có thể rộng tới một mét.', 0.0, 19.75)], 5: [('Cái đuôi bơm nước xuyên qua nhà. Lớp lưới ngoài giữ những mẩu lớn. Lưới trong thu các hạt nhỏ vừa miệng. Rồi đến lúc bộ lọc bị nghẹt. Bạn đoán nó sẽ dọn nhà thế nào? Nó bơi đi, xây luôn căn khác. Căn cũ xẹp xuống, mang theo cả đống vật chất mắc trong lưới.', 0.0, 17.3)], 6: [('Muốn biết chuyến hàng này đáng giá bao nhiêu, người ta phải lái một robot nặng khoảng ba tấn đi bắt từng cục nhầy đang trôi. Theo lời trưởng nhóm, cứ khoảng bốn lần thử mới được một lần. Họ kiên trì gom hơn một trăm mẫu, rồi đem về đo lượng carbon hữu cơ.', 0.0, 16.3)], 7: [('Từ video, ước tính có bao nhiêu căn nhà xuống tới đáy. Nhân với lượng carbon trung bình của một căn. Riêng những căn nhà bỏ đi ấy đã vận chuyển xuống gần bằng lượng carbon mà các bẫy trầm tích thu được ở vùng nghiên cứu. Tự nhiên, phần thức ăn bị thiếu lại có chỗ để tìm.', 0.0, 17.95)], 8: [('Nếu quay phim về con vật kỳ lạ kia, có lẽ bạn sẽ lia máy đuổi theo nó khi nó bơi đi. Nhưng để biết ai đang nuôi những con vật dưới đáy, lần này phải giữ máy ở lại. Bữa tối của chúng là căn nhà vừa bị bỏ hoang.', 0.0, 13.583333333333334)]}
DAN_CHU = {1: [['tc', 'word', '99F4E9', 'Bạn đi vắng một tháng,|để sẵn ba mươi phần'], ['tc', 'word', '99F4E9', 'thức ăn cho đàn cá.'], ['tc', 'word', '99F4E9', 'Về nhà, cá vẫn no,|nhưng máy cho ăn ghi'], ['tc', 'word', '99F4E9', 'lại nó mới thả có|*một nửa.'], ['bc', 'word', '99F4E9', 'Hoặc chiếc máy đếm sai,|hoặc lúc bạn đi vắng còn'], ['bc', 'word', '99F4E9', 'ai đó đến cho cá ăn.'], ['bc', 'word', '99F4E9', 'Dưới đáy đại dương từng có|một bài toán khá giống thế.']], 2: [['tc', 'word', '99F4E9', 'Ở nơi ánh nắng không tới,|nhiều sinh vật sống nhờ thức'], ['tc', 'word', '99F4E9', 'ăn rơi từ phía trên xuống.'], ['tc', 'word', '99F4E9', 'Mảnh vụn sinh vật,|chất thải, xác phù du'], ['tc', 'word', '99F4E9', 'dính vào nhau thành những|*bông nhỏ.'], ['bc', 'word', '99F4E9', 'Bật đèn tàu lặn lên,|trông hệt như tuyết.'], ['bc', 'word', '99F4E9', 'Muốn biết bên dưới nhận|được bao nhiêu thức ăn,'], ['bc', 'word', '99F4E9', 'ta có thể đặt những chiếc bẫy|để hứng thứ tuyết ấy.']], 3: [['tc', 'word', '99F4E9', 'Khi so lượng vật chất|hữu cơ thu được với nhu'], ['tc', 'word', '99F4E9', 'cầu của sinh vật dưới đáy,|nhiều lúc các nhà'], ['tc', 'word', '99F4E9', 'khoa học thấy thiếu.'], ['tc', 'word', '99F4E9', 'Ở vịnh Monterey,|ngoài khơi California,'], ['tc', 'word', '99F4E9', 'một nhóm nghiên cứu|để ý đến những thứ'], ['bc', 'word', '99F4E9', 'xuất hiện rất nhiều|trong video quay dưới nước,'], ['bc', 'word', '99F4E9', 'nhưng lại rất khó mang|về nguyên vẹn trong bẫy.'], ['bc', 'word', '99F4E9', 'Chỉ cần thiết bị|khuấy nước hơi mạnh,'], ['bc', 'word', '99F4E9', 'thứ đang định bắt đã có thể|vỡ ra trước mắt người lái.']], 4: [['tc', 'word', '99F4E9', 'Trông chúng giống mấy|túi nhầy nhàu nhĩ,'], ['tc', 'word', '99F4E9', 'cứ thế chìm xuống.'], ['tc', 'word', '99F4E9', 'Tua ngược cuộc|đời một cái túi,'], ['tc', 'word', '99F4E9', 'bạn sẽ gặp chủ cũ của nó.'], ['tc', 'word', '99F4E9', 'Một con vật|biển có tên larvacean,'], ['bc', 'word', '99F4E9', 'trông như nòng nọc,|có cái đuôi liên tục quẫy.'], ['bc', 'word', '99F4E9', 'Quanh mình, nó tự tạo ra cả|một căn nhà bằng chất nhầy.'], ['bc', 'word', '99F4E9', 'Lớp lưới phía ngoài|có thể rộng tới'], ['bc', 'word', '99F4E9', '*một mét.']], 5: [['tc', 'word', '99F4E9', 'Cái đuôi bơm|nước xuyên qua nhà.'], ['tc', 'word', '99F4E9', 'Lớp lưới ngoài|giữ những mẩu lớn.'], ['tc', 'word', '99F4E9', 'Lưới trong thu|các hạt nhỏ vừa miệng.'], ['tc', 'word', '99F4E9', 'Rồi đến lúc bộ lọc bị nghẹt.'], ['bc', 'word', '99F4E9', 'Bạn đoán nó|sẽ dọn nhà thế nào?'], ['bc', 'word', '99F4E9', 'Nó bơi đi,|xây luôn căn khác.'], ['bc', 'word', '99F4E9', '*Căn cũ|xẹp xuống, mang theo cả'], ['bc', 'word', '99F4E9', 'đống vật chất mắc trong lưới.']], 6: [['tc', 'word', '99F4E9', 'Muốn biết chuyến hàng này|đáng giá bao nhiêu,'], ['tc', 'word', '99F4E9', 'người ta phải lái một robot|nặng khoảng ba tấn đi'], ['tc', 'word', '99F4E9', 'bắt từng cục nhầy đang trôi.'], ['tc', 'word', '99F4E9', 'Theo lời trưởng nhóm,|cứ khoảng'], ['bc', 'word', '99F4E9', '*bốn lần thử|mới được một lần.'], ['bc', 'word', '99F4E9', 'Họ kiên trì gom|hơn một trăm mẫu,'], ['bc', 'word', '99F4E9', 'rồi đem về đo|lượng carbon hữu cơ.']], 7: [['tc', 'word', '99F4E9', 'Từ video, ước tính có bao|nhiêu căn nhà xuống tới đáy.'], ['tc', 'word', '99F4E9', 'Nhân với lượng carbon|trung bình của một căn.'], ['tc', 'word', '99F4E9', 'Riêng những căn nhà bỏ|đi ấy đã vận chuyển xuống'], ['bc', 'word', '99F4E9', '*gần bằng|lượng carbon mà'], ['bc', 'word', '99F4E9', 'các bẫy trầm tích thu|được ở vùng nghiên cứu.'], ['bc', 'word', '99F4E9', 'Tự nhiên, phần thức ăn bị|thiếu lại có chỗ để tìm.']], 8: [['tc', 'word', '99F4E9', 'Nếu quay phim về|con vật kỳ lạ kia,'], ['tc', 'word', '99F4E9', 'có lẽ bạn sẽ lia|máy đuổi theo nó'], ['tc', 'word', '99F4E9', 'khi nó bơi đi.'], ['tc', 'word', '99F4E9', 'Nhưng để biết ai đang nuôi|những con vật dưới đáy,'], ['bc', 'word', '99F4E9', 'lần này phải giữ máy ở lại.'], ['bc', 'word', '99F4E9', '*Bữa tối|của chúng là căn'], ['bc', 'word', '99F4E9', 'nhà vừa bị bỏ hoang.']]}
GIU_CUM = {1: [], 2: ['sinh vật', 'có thể'], 3: ['sinh vật', 'có thể'], 4: ['có thể'], 5: [], 6: [], 7: [], 8: []}
CANH = [
    (1, 'Cá cạnh máy thả thức ăn', khung1, 16.466666666666665, False, False),
    (2, 'Bông hữu cơ rơi dọc cột nước', khung2, 19.333333333333332, 0.18, False),
    (3, 'Phễu và thước chỉ thấp', khung3, 24.35, 0.18, False),
    (4, 'Khối lưới xẹp đang chìm', khung4, 19.75, 0.18, False),
    (5, 'Các hạt kẹt trên hai vòng lọc', khung5, 17.3, 0.18, False),
    (6, 'Thiết bị lặn có đèn và tay gắp', khung6, 16.3, 0.18, False),
    (7, 'Khung đếm nhà dưới camera', khung7, 17.95, 0.18, False),
    (8, 'Con vật rời lưới', khung8, 13.583333333333334, 0.18, False),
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

AM_THANH = {'phien_ban': 2, 'giong': 'ban_B', 'nhac': {'mood': 'kham_pha', 'duck_db': -12}, 'ambience': None, 'sfx': {'cue': [{'khung': 1, 't_hh': 7.6, 'am': 'bubble', 'muc': -35, 'ly_do': 'Tiếng thả viên'}, {'khung': 2, 't_hh': 12.3, 'am': 'sonar', 'muc': -35, 'ly_do': 'Âm dò nhẹ'}, {'khung': 4, 't_hh': 3.32, 'am': 'whoosh_rev', 'muc': -35, 'ly_do': 'Âm tua ngược'}, {'khung': 5, 't_hh': 10.82, 'am': 'bubble', 'muc': -35, 'ly_do': 'Âm rời lưới'}, {'khung': 6, 't_hh': 3.1, 'am': 'pop', 'muc': -35, 'ly_do': 'Tiếng chốt'}, {'khung': 7, 't_hh': 3, 'am': 'ding', 'muc': -35, 'ly_do': 'Âm so sánh'}], 'duck_db': -4}, 'master': {'lufs': -14.0, 'tran_db': -2.0}, 'khep_cuoi_s': 0.6}
KHUNG[0][2].hold_after = 0.95
KHUNG[1][2].hold_after = 0.7
KHUNG[2][2].hold_after = 0.7666666666666667
KHUNG[3][2].hold_after = 1.15
KHUNG[4][2].hold_after = 1.05
KHUNG[5][2].hold_after = 0.8666666666666667
KHUNG[6][2].hold_after = 1.2
KHUNG[7][2].hold_after = 1.0666666666666667
