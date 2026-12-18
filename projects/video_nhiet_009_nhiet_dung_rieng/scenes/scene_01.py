from .common import play

SHOTS = [(0, 'heater', 'Đo nhiệt dung riêng'), (11.653, 'cwater', 'Mốc tham chiếu')]

def khung1(img, add, u, D):
    return play(img, u, D, 2, 1, SHOTS)
