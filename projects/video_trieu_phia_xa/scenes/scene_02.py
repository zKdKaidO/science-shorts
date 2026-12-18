from .common import play

SHOTS = [(0, 'tide2', 'Bỏ đi các lục địa'), (6.14, 'tide3', 'Ba vị trí trên một trục')]

def khung2(img, add, u, D):
    return play(img, u, D, 7, 2, SHOTS)
