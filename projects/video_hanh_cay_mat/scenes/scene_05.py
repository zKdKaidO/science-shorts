from .common import play

SHOTS = [(0, 'onion8', 'Tín hiệu từ bề mặt mắt'), (9.78, 'onion9', 'Tuyến lệ tiết nước mắt')]

def khung5(img, add, u, D):
    return play(img, u, D, 6, 5, SHOTS)
