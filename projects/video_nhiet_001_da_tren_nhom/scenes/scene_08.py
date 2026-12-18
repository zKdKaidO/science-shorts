from .common import play

SHOTS = [(0, 'plateau', 'Nhận nhiệt mà vẫn ở 0 °C'), (8.833, 'icegrid', 'Mạng tinh thể thay đổi')]

def khung8(img, add, u, D):
    return play(img, u, D, 1, 8, SHOTS)
