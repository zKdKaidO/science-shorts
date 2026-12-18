from .common import play

SHOTS = [(0, 'tide0', 'Nước dâng phía gần'), (5.58, 'tide1', 'Còn phía bên kia?')]

def khung1(img, add, u, D):
    return play(img, u, D, 7, 1, SHOTS)
