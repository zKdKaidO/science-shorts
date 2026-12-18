from .common import play

SHOTS = [(0, 'leaf0', 'Một túi nhựa khô'), (8.96, 'leaf1', 'Nước từ đâu vào túi?')]

def khung1(img, add, u, D):
    return play(img, u, D, 4, 1, SHOTS)
