from .common import play

SHOTS = [(0, 'delta', 'Độ tăng nhiệt độ'), (9.453, 'offset', 'Hai mốc, cùng bước chia')]

def khung9(img, add, u, D):
    return play(img, u, D, 7, 9, SHOTS)
