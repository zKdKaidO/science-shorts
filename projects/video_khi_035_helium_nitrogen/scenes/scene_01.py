from .common import play, BG

SHOTS = [(0, 'two_balloons', 'Helium và nitrogen'), (7.61, 'race', 'Cuộc đua')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 8)
