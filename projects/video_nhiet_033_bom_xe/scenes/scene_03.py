from .common import play

SHOTS = [(0, 'particles', 'Nội năng'), (9.173, 'qsign', 'Dấu của nhiệt lượng')]

def khung3(img, add, u, D):
    return play(img, u, D, 5, 3, SHOTS)
