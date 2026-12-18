from .common import play, BG, TAG_TU

SHOTS = [(0, 'receive', 'Anten thu'), (11.67, 'silence', 'Chặng đường im lặng')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
