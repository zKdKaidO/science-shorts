from .common import play

SHOTS = [(0, 'cuterm', 'Phía miếng đồng'), (7.773, 'wterm', 'Phía nước')]

def khung6(img, add, u, D):
    return play(img, u, D, 6, 6, SHOTS)
