from .common import play, BG, TAG_TU

SHOTS = [(0, 'signal', 'Câu nói qua sợi dây'), (8.59, 'speaker0', 'Chiếc loa')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
