from .common import play

SHOTS = [(0, 'rain0', 'Cùng nhìn về phía mưa'), (9.64, 'rain1', 'Có cùng giọt nước?')]

def khung1(img, add, u, D):
    return play(img, u, D, 10, 1, SHOTS)
