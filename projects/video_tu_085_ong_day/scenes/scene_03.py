from .common import play, BG, TAG_TU

SHOTS = [(0, 'c20', '100 vòng trên 20 cm'), (8.23, 'c40', '200 vòng trên 40 cm')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
