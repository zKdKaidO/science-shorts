from .common import play

SHOTS = [(0, 'probeB', 'Đo cốc thứ hai'), (8.053, 'both30', 'Cùng chỉ 30 °C')]

def khung2(img, add, u, D):
    return play(img, u, D, 12, 2, SHOTS)
