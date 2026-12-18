from .common import play, BG, TAG_TU

SHOTS = [(0, 'reaction', 'Lực lên nam châm'), (11.25, 'grams', 'Cân ghi gam')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
