from .common import play

SHOTS = [(0, 'answer35', 'Đáp án 35 °C'), (9.833, 'linear', 'Nội suy tuyến tính')]

def khung7(img, add, u, D):
    return play(img, u, D, 7, 7, SHOTS)
