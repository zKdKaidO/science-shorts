from .common import play

SHOTS = [(0, 'pair', 'Hai bình khí giống nhau'), (8.193, 'lock', 'Một chốt khóa')]

def khung1(img, add, u, D):
    return play(img, u, D, 11, 1, SHOTS)
