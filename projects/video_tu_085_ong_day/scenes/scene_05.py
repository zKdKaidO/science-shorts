from .common import play, BG, TAG_TU

SHOTS = [(0, 'contrib', 'Vòng xa góp ít'), (13.19, 'same', 'Số đo gần như cũ')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
