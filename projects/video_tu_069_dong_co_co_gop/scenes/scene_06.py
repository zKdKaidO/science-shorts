from .common import play, BG, TAG_TU

SHOTS = [(0, 'commutator', 'Cổ góp'), (12.15, 'flip', 'Đảo dòng sau nửa vòng')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
