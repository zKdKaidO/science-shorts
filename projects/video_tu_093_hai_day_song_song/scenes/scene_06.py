from .common import play, BG, TAG_TU

SHOTS = [(0, 'bothrev', 'Đảo cả hai'), (9.97, 'signs', 'Hai lần đổi dấu')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
