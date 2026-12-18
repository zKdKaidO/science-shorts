from .common import play, BG, TAG_TU

SHOTS = [(0, 'above', 'Vòng phía trên'), (13.09, 'both', 'Dưới đẩy, trên kéo')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
