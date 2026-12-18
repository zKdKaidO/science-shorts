from .common import play

SHOTS = [(0, 'co2phase', 'Giản đồ của CO₂'), (9.633, 'co2path', 'Đường đi dưới điểm ba')]

def khung5(img, add, u, D):
    return play(img, u, D, 9, 5, SHOTS)
