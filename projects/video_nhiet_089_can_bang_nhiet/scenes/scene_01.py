from .common import play

SHOTS = [(0, 'twocup', 'Hai cốc ở hai đầu bàn'), (9.593, 'probeA', 'Vật trung gian')]

def khung1(img, add, u, D):
    return play(img, u, D, 12, 1, SHOTS)
