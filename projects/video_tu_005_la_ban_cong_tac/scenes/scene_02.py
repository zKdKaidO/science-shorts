from .common import play, BG, TAG_TU

SHOTS = [(0, 'wire_off', 'Thủ phạm phía trên'), (10.77, 'wire_on', 'Dòng điện tạo từ trường')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
