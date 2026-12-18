from .common import play, BG, TAG_TU

SHOTS = [(0, 'push1', 'Dây bị đẩy sang bên'), (7.59, 'stall', 'Quay rồi dừng')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
