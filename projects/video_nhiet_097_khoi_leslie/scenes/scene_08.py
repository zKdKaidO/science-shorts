from .common import play

SHOTS = [(0, 'flask', 'Bên trong bình giữ nhiệt'), (8.333, 'flaskcut', 'Lớp tráng bạc')]

def khung8(img, add, u, D):
    return play(img, u, D, 13, 8, SHOTS)
