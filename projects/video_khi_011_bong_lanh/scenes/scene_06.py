from .common import play, BG

SHOTS = [(0, 'kelvin', 'Đổi sang kelvin'), (7.33, 'ratio', 'Thể tích theo T')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 8)
