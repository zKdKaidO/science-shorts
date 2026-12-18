from .common import play

SHOTS = [(0, 'sat4', 'Vô số mảnh băng'), (9.4, 'sat5', 'Rộng nhưng rất mỏng')]

def khung3(img, add, u, D):
    return play(img, u, D, 1, 3, SHOTS)
