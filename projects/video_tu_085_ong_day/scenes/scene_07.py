from .common import play, BG, TAG_TU

SHOTS = [(0, 'resist', 'Điện trở tăng'), (10.77, 'ask', 'Hỏi thêm ba điều')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
