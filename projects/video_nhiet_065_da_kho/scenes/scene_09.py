from .common import play

SHOTS = [(0, 'co2path', 'Áp suất quyết định đường đi'), (8.893, 'sublimate', 'Từ rắn sang khí')]

def khung9(img, add, u, D):
    return play(img, u, D, 9, 9, SHOTS)
