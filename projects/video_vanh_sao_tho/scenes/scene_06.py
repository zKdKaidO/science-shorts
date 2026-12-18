from .common import play

SHOTS = [(0, 'sat10', 'Hai điểm sáng'), (11.12, 'sat11', 'Cơ hội tìm vệ tinh')]

def khung6(img, add, u, D):
    return play(img, u, D, 1, 6, SHOTS)
