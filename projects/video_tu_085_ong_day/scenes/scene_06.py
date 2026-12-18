from .common import play, BG, TAG_TU

SHOTS = [(0, 'c20x2', '10 vòng mỗi cm'), (12.87, 'edge', 'Gần miệng ống')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
