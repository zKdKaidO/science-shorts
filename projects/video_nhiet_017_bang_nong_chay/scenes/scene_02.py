from .common import play

SHOTS = [(0, 'scaleice', 'Cân vẫn tăng'), (9.473, 'plateau', 'Nhiệt độ đứng yên')]

def khung2(img, add, u, D):
    return play(img, u, D, 3, 2, SHOTS)
