from .common import play, BG, TAG_TU

SHOTS = [(0, 'groups', 'Hai trăm vòng'), (10.29, 'results', 'Hai kết quả')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
