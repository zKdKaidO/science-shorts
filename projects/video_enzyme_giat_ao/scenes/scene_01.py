from .common import play

SHOTS = [(0, 'wash0', 'Vết trứng trên áo'), (9.04, 'wash1', 'Bí mật nằm trong bột giặt')]

def khung1(img, add, u, D):
    return play(img, u, D, 2, 1, SHOTS)
