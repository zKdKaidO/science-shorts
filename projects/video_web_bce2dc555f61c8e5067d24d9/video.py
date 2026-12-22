"""Cá voi phun được bọt, sao chưa chắc đã giăng được lưới?

Thiết kế từng khung ở shot_plan.md. Mốc hình và chữ lấy từ WAV đã duyệt trong voice/.
"""
from pathlib import Path
from core.chu_dong import bind, layout
from tools import loi_doc
from .kit import at
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8

TEN = 'Cá voi phun được bọt, sao chưa chắc đã giăng được lưới?'
KIEM_HINH = True
CORE_MIN = (1, 0, 1)
TU_DONG_AM = False
GOC = Path(__file__).parent

# [neo, cách hiện, màu nhấn, lời, tâm tùy chọn]. Dấu | ngắt dòng, * là dòng nhấn.
DAN_CHU = {
    1: [
        ['tc', 'word', '8FF3DF', 'Giữa mặt biển vừa xuất hiện|*một vòng tròn trắng.'],
        ['tc', 'word', '8FF3DF', '*Một chỗ còn hở|bằng đúng khoảng|mình đánh dấu đây.'],
        ['tc', 'word', '8FF3DF', 'Hàng trăm con cá|nhỏ dồn vào giữa.'],
    ],
    2: [
        ['bc', 'word', '8FF3DF', 'Chỉ vài giây nữa một cái|miệng khổng lồ sẽ trồi lên.'],
        ['bc', 'word', '8FF3DF', 'Mình muốn bạn tìm|*chiếc thuyền vừa thả lưới.'],
        ['bc', 'word', '8FF3DF', 'Bạn có thể nhìn|ra tận mép màn hình.'],
        ['bc', 'word', '8FF3DF', 'Cả vùng nước này|*chẳng có chiếc thuyền nào|hết.'],
    ],
    3: [
        ['tc', 'word', '8FF3DF', 'Người giăng lưới|*đang bơi ở bên dưới.'],
        ['tc', 'word', '8FF3DF', 'Một con cá voi lưng gù|vừa đi vòng vừa nhả khí.'],
        ['tc', 'word', '8FF3DF', 'Những đám bọt|nổi lên thành một|*bức màn'],
        ['tc', 'word', '8FF3DF', 'khiến đàn mồi|có xu hướng tụ lại.'],
        ['tc', 'word', '8FF3DF', 'Con cá voi quay|vào giữa để ăn.'],
        ['tc', 'word', '8FF3DF', 'Thế nếu mình biết nhả bọt|và có một cái miệng đủ lớn,'],
        ['tc', 'word', '8FF3DF', 'mình đã có thể săn|theo cách ấy chưa?'],
    ],
    4: [
        ['tc', 'word', '8FF3DF', 'Mình vẽ lại đường bơi,'],
        ['tc', 'word', '8FF3DF', 'đánh dấu|*chỗ bọt đầu tiên|rời khỏi con vật.'],
        ['tc', 'word', '8FF3DF', 'Lúc đuôi nó đi qua,'],
        ['tc', 'word', '8FF3DF', 'những bọt ấy đã nổi|lên được một quãng.'],
        ['tc', 'word', '8FF3DF', 'Trong lúc nó bơi nốt|nửa vòng còn lại,'],
        ['tc', 'word', '8FF3DF', 'đàn cá|cũng đang di chuyển.'],
        ['tc', 'word', '8FF3DF', 'Muốn khép một vòng|gọn quanh đám mồi,'],
        ['tc', 'word', '8FF3DF', 'con vật to bằng một chiếc xe|buýt phải thực hiện|*một cú cua rất gắt.'],
    ],
    5: [
        ['tc', 'word', '8FF3DF', 'Bạn thử cầm đầu|một sợi dây,'],
        ['tc', 'word', '8FF3DF', 'đầu kia buộc cục tẩy mềm,|rồi tưởng tượng mình'],
        ['tc', 'word', '8FF3DF', 'quay cục tẩy thành|vòng tròn trên mặt bàn.'],
        ['tc', 'word', '8FF3DF', 'Đầu dây luôn phải|*kéo nó về phía giữa.'],
        ['tc', 'word', '8FF3DF', 'Cũng ở tốc độ ấy,'],
        ['tc', 'word', '8FF3DF', 'muốn ép nó đi|theo một vòng nhỏ hơn,'],
        ['tc', 'word', '8FF3DF', 'bạn phải|*kéo mạnh hơn.'],
        ['tc', 'word', '8FF3DF', 'Cá voi ở giữa biển|lấy đâu ra sợi dây để|*kéo mình vào tâm?'],
    ],
    6: [
        ['bc', 'word', '8FF3DF', 'Bạn xem|*cặp vây dài|hai bên thân nó.'],
        ['tc', 'word', '8FF3DF', 'Khi con vật đặt vây|nghiêng trong dòng nước'],
        ['tc', 'word', '8FF3DF', 'đang lướt qua, nước|tác động lên vây, giúp|*bẻ hướng bơi.'],
        ['tc', 'word', '8FF3DF', 'Theo tính toán của nhóm|nghiên cứu ở Đại học Hawaii,'],
        ['tc', 'word', '8FF3DF', 'riêng cặp vây ngực ấy|có thể góp'],
        ['tc', 'word', '8FF3DF', '*gần một nửa|lực cần cho cú rẽ.'],
        ['tc', 'word', '8FF3DF', 'Phần còn lại vẫn cần|cả cơ thể phối hợp.'],
    ],
    7: [
        ['tc', 'word', '8FF3DF', 'Để biết cú cua|này có gì đặc biệt,'],
        ['tc', 'word', '8FF3DF', 'các nhà nghiên cứu|đã đối chiếu hàng'],
        ['tc', 'word', '8FF3DF', 'nghìn lượt đổi hướng ở|*bảy loài cá voi tấm sừng.'],
        ['tc', 'word', '8FF3DF', 'Trong dữ liệu ấy,'],
        ['tc', 'word', '8FF3DF', '*chỉ cá voi lưng gù|đạt được kiểu rẽ cần cho màn|giăng lưới một mình này.'],
        ['tc', 'word', '8FF3DF', 'Điều đó để ngỏ|khả năng loài khác'],
        ['tc', 'word', '8FF3DF', 'còn làm được những động|tác ta chưa từng ghi lại.'],
    ],
    8: [
        ['tc', 'word', '8FF3DF', 'Bây giờ nhìn vào|*chỗ hở ban đầu.'],
        ['tc', 'word', '8FF3DF', 'Nó đang hẹp dần,|hai đầu màn bọt gặp nhau.'],
        ['tc', 'word', '8FF3DF', 'Cảnh ngoạn mục nhất|sắp tới là lúc cá voi|*há miệng trồi lên.'],
        ['tc', 'word', '8FF3DF', 'Nhưng nếu được xem|lại từ dưới mặt nước,'],
        ['tc', 'word', '8FF3DF', 'mình sẽ chọn xem|sớm hơn một chút.'],
        ['tc', 'word', '8FF3DF', 'Lúc một chiếc vây nghiêng|đi vừa đủ để cả con vật'],
        ['tc', 'word', '8FF3DF', 'khổng lồ rẽ kịp vào|*khúc cua cuối cùng.'],
    ],
}
GIU_CUM = {1: [], 2: [], 3: [], 4: ['bọt đầu tiên'], 5: [], 6: ['gần một nửa'], 7: ['bảy loài'], 8: []}
CANH = [
    (1, 'vong_trang', khung1, 9.0, False, False),
    (2, 'tim_thuyen', khung2, 12.033333333333333, 0.2, False),
    (3, 'nguoi_giang', khung3, 18.133333333333333, 0.2, False),
    (4, 'duong_boi', khung4, 19.416666666666668, 0.2, False),
    (5, 'cuc_tay', khung5, 18.95, 0.2, False),
    (6, 'cap_vay', khung6, 19.133333333333333, 0.2, False),
    (7, 'bay_loai', khung7, 17.85, 0.2, False),
    (8, 'khep_vong', khung8, 19.15, 0.2, False),
]
LOI = {int(k): " ".join(v["hien_thi"].split()) for k, v in loi_doc.doc(GOC / "voice" / "loi_doc.json")["khung"].items()}
MOC = loi_doc.nhip_chu(GOC / "voice")
cards = {k: layout(LOI[k], DAN_CHU[k], D, MOC.get(f"{k:02d}", ()), keep=GIU_CUM[k]) for k, _, _, D, *_ in CANH}
CUES = {}
KHUNG = [(k, ten, bind(fn, cards[k]), D, vao, ra) for k, ten, fn, D, vao, ra in CANH]


def _cue(k, moc, am, muc, ly_do):
    return dict(khung=k, t_hh=round(at(k, moc) if isinstance(moc, str) else moc, 3), am=am, muc=muc, ly_do=ly_do)


AM_THANH = {
    "phien_ban": 2, "giong": dict(preset="ban_B", loc_click=True),
    "nhac": dict(mood={1: 'khong_gian', 2: 'khong_gian', 3: 'khong_gian', 4: 'khong_gian', 5: 'khong_gian', 6: 'khong_gian', 7: 'khong_gian', 8: 'khong_gian'}, duck_db=-12, chuyen_giong=0, seed=296),
    "ambience": None,
    "sfx": dict(cue=[
        _cue(1, 'vòng tròn', 'bubble', -33, 'bọt nối thành vòng'),
        _cue(1, 'còn hở', 'glass_ping', -35, 'khoanh chỗ hở'),
        _cue(2, 'một cái miệng', 'whoosh', -36, 'bóng tối dâng lên'),
        _cue(2, 'Bạn có thể', 'sonar', -36, 'ô tìm kiếm quét ra mép'),
        _cue(3, 'Những đám', 'bubble', -33, 'màn bọt nổi lên'),
        _cue(3, 'quay vào giữa', 'whoosh', -34, 'cá voi lao vào'),
        _cue(4, 'chỗ bọt', 'bubble', -33, 'bọt đầu tiên rời ra'),
        _cue(4, 'chiếc xe buýt', 'thud', -36, 'xe buýt đặt vào'),
        _cue(4, 'cú cua', 'swish', -33, 'cung cua siết lại'),
        _cue(5, 'quay cục', 'swish', -34, 'cục tẩy bắt đầu quay'),
        _cue(5, 'vòng nhỏ hơn', 'swish', -33, 'vòng siết lại'),
        _cue(5, 'giữa biển', 'bubble', -35, 'mặt bàn hóa thành biển'),
        _cue(6, 'nghiêng trong', 'swish', -34, 'vây xoay nghiêng'),
        _cue(6, 'gần một nửa', 'shimmer', -35, 'vòng lực đầy tới gần nửa'),
        _cue(7, 'đối chiếu', 'sonar', -37, 'lượt quét qua bảy con'),
        _cue(7, 'chỉ cá voi', 'reveal', -35, 'con lưng gù sáng lên'),
        _cue(8, 'gặp nhau', 'bubble', -32, 'hai đầu bọt chạm nhau'),
        _cue(8, 'trồi lên', 'whoosh', -33, 'cá voi trồi lên'),
        _cue(8, 'chiếc vây', 'glass_ping', -36, 'vây nghiêng sáng lên'),
    ], chuyen_khung=None, duck_db=-4),
    "master": dict(lufs=-14., tran_db=-2.), "khep_cuoi_s": .6,
}
