from .common import play

SHOTS = [(0, 'eqmix', 'Tìm điểm cân bằng'), (8.193, 'mixpoint', 'Gần phía nước lạnh')]

def khung7(img, add, u, D):
    return play(img, u, D, 6, 7, SHOTS)
