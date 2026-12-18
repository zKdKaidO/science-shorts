from .common import play, BG

SHOTS = [(0, 'finish', 'Đội thắng, hạt bất ngờ')]

def khung8(img, add, u, D):
    return play(img, u, D, BG, 8, SHOTS, 8)
