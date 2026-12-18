from .common import play

SHOTS = [(0, 'escape', 'Thoát khỏi mặt nước'), (9.793, 'return', 'Có cả chiều ngược lại')]

def khung3(img, add, u, D):
    return play(img, u, D, 8, 3, SHOTS)
