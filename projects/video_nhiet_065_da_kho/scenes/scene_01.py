from .common import play

SHOTS = [(0, 'twoice', 'Hai khối trắng'), (10.693, 'dryfog', 'Một bên không có vũng nước')]

def khung1(img, add, u, D):
    return play(img, u, D, 9, 1, SHOTS)
