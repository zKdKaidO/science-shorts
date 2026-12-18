from .common import play, BG, TAG_TU

SHOTS = [(0, 'wheel', 'Như xoay vô lăng'), (4.61, 'lever', 'Cánh tay đòn')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
