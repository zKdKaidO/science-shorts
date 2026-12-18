from .common import play, BG, TAG_TU

SHOTS = [(0, 'turns', 'Mỗi vòng góp một phần')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
