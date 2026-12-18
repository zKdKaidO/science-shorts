from .common import play

SHOTS = [(0, 'mirrorcam', 'Phòng mát hiện trong gương'), (9.213, 'shift', 'Nhiệt độ biểu kiến')]

def khung6(img, add, u, D):
    return play(img, u, D, 13, 6, SHOTS)
