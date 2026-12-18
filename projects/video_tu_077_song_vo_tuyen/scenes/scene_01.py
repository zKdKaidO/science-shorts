from .common import play, BG, TAG_TU

SHOTS = [(0, 'space', 'Giọng nói qua chân không'), (12.11, 'mic0', 'Chiếc micro')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
