from .common import play

SHOTS = [(0, 'abc', 'Định luật số không'), (11.213, 'net', 'Không truyền nhiệt ròng')]

def khung4(img, add, u, D):
    return play(img, u, D, 12, 4, SHOTS)
