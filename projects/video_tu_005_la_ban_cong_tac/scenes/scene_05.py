from .common import play, BG, TAG_TU

SHOTS = [(0, 'ring8', 'La bàn quanh dây đứng'), (13.33, 'far', 'Ra xa dây')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
