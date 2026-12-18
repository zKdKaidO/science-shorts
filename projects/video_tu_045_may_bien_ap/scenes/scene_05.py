from .common import play, BG, TAG_TU

SHOTS = [(0, 'measure', '200 vòng và 100 vòng'), (16.45, 'measure4', '400 vòng')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
