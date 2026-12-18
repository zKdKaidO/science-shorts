from .common import play

SHOTS = [(0, 'hydro0', 'Hai bình khí giống nhau'), (11.38, 'hydro1', 'Màu xanh ở đâu?')]

def khung1(img, add, u, D):
    return play(img, u, D, 8, 1, SHOTS)
