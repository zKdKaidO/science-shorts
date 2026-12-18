from .common import play

SHOTS = [(0, 'sat0', 'Qua kính Hubble'), (8.36, 'sat1', 'Vành đai đâu rồi?')]

def khung1(img, add, u, D):
    return play(img, u, D, 1, 1, SHOTS)
