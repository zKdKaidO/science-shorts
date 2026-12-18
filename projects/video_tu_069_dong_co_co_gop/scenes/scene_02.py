from .common import play, BG, TAG_TU

SHOTS = [(0, 'axial', 'Nhìn dọc trục'), (12.41, 'forces', 'Hai lực ngược hướng')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
