from .common import play, BG, TAG_TU

SHOTS = [(0, 'why', 'Lệch một góc rồi dừng'), (5.61, 'sum', 'Tổng hai từ trường'), (11.35, 'angle', 'Góc lệch là phép đo')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
