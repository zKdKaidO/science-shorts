from .common import play, BG, TAG_TU

SHOTS = [(0, 'mark', 'Vị trí dây phải'), (8.25, 'tangent', 'Từ trường tại dây phải')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
