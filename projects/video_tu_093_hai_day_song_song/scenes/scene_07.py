from .common import play, BG, TAG_TU

SHOTS = [(0, 'distance', 'Gần hơn, mạnh hơn'), (9.33, 'busbar', 'Kẹp chắc thanh dẫn')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
