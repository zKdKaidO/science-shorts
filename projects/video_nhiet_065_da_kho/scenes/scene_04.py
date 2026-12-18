from .common import play

SHOTS = [(0, 'waterphase', 'Giản đồ của nước'), (8.013, 'waterpath', 'Làm nóng ở áp suất thường')]

def khung4(img, add, u, D):
    return play(img, u, D, 9, 4, SHOTS)
