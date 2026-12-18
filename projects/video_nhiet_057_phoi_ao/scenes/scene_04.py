from .common import play

SHOTS = [(0, 'evap', 'Bay hơi'), (7.553, 'boil', 'Sôi')]

def khung4(img, add, u, D):
    return play(img, u, D, 8, 4, SHOTS)
