from .common import play

SHOTS = [(0, 'thermal', 'Đổi sang camera nhiệt'), (9.833, 'compareIR', 'Cùng nhiệt độ, khác màu')]

def khung2(img, add, u, D):
    return play(img, u, D, 13, 2, SHOTS)
