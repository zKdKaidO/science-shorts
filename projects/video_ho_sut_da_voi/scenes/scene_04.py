from .common import play

SHOTS = [(0, 'karst6', 'Đất còn bắc thành vòm'), (9.9, 'karst7', 'Khoảng rỗng lan lên')]

def khung4(img, add, u, D):
    return play(img, u, D, 9, 4, SHOTS)
