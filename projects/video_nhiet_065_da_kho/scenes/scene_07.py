from .common import play

SHOTS = [(0, 'dryfog', 'Làn trắng trên sân khấu'), (7.953, 'fogmicro', 'Sương gồm những gì?')]

def khung7(img, add, u, D):
    return play(img, u, D, 9, 7, SHOTS)
