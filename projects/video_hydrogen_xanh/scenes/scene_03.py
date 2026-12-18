from .common import play

SHOTS = [(0, 'hydro4', 'Nước nhường electron'), (14.2, 'hydro5', 'Hai đường đi riêng')]

def khung3(img, add, u, D):
    return play(img, u, D, 8, 3, SHOTS)
