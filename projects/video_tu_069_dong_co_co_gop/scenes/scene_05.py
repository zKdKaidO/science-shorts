from .common import play, BG, TAG_TU

SHOTS = [(0, 'overshoot', 'Vượt qua rồi bị kéo về')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
