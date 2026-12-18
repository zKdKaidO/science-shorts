from .common import play

SHOTS = [(0, 'abc', 'Vì sao là số không?'), (10.393, 'both30', 'Một chuẩn chung')]

def khung9(img, add, u, D):
    return play(img, u, D, 12, 9, SHOTS)
