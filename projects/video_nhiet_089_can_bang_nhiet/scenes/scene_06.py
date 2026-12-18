from .common import play

SHOTS = [(0, 'dropbig', 'Thay cốc bằng một giọt'), (8.933, 'droplow', 'Đầu dò làm mẫu nguội')]

def khung6(img, add, u, D):
    return play(img, u, D, 12, 6, SHOTS)
