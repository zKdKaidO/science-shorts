from .common import play, BG

SHOTS = [(0, 'trap', '20 °C → 40 °C'), (8.91, 'trap_small', 'Chưa tới một phần mười')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 8)
