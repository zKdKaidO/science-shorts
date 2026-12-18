from .common import play

SHOTS = [(0, 'cucap', 'Một kilôgam đồng'), (8.833, 'wcap', 'Một kilôgam nước')]

def khung3(img, add, u, D):
    return play(img, u, D, 6, 3, SHOTS)
