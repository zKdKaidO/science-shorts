from .common import play

SHOTS = [(0, 'mars10', 'Ba mét đầu tiên'), (10.4, 'mars11', 'Tự giữ thăng bằng')]

def khung6(img, add, u, D):
    return play(img, u, D, 5, 6, SHOTS)
