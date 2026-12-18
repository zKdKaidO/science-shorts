from .common import play

SHOTS = [(0, 'quake4', 'Sóng P đi trước'), (16.42, 'quake5', 'Sóng S theo sau')]

def khung3(img, add, u, D):
    return play(img, u, D, 3, 3, SHOTS)
