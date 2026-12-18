from .common import play, BG, TAG_TU

SHOTS = [(0, 'tubes0', 'Nhựa và đồng'), (5.61, 'drop2', 'Thả cùng lúc'), (13.59, 'nostick', 'Không dính')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
