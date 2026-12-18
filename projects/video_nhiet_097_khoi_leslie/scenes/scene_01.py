from .common import play

SHOTS = [(0, 'cube', 'Khối Leslie'), (10.573, 'turnfaces', 'Bốn bề mặt')]

def khung1(img, add, u, D):
    return play(img, u, D, 13, 1, SHOTS)
