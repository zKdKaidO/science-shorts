from .common import play

SHOTS = [(0, 'co2', 'Carbon dioxide rắn'), (9.353, 'phaseintro', 'Bản đồ trạng thái')]

def khung2(img, add, u, D):
    return play(img, u, D, 9, 2, SHOTS)
