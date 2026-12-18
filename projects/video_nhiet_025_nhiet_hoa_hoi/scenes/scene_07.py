from .common import play

SHOTS = [(0, 'ratediff', 'Trừ hai công suất'), (9.593, 'lsteam', 'Cân được gì trong một gam?')]

def khung7(img, add, u, D):
    return play(img, u, D, 4, 7, SHOTS)
