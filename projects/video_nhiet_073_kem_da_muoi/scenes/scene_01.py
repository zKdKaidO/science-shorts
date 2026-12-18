from .common import play

SHOTS = [(0, 'cream', 'Làm kem không cần tủ đông'), (11.753, 'vanilla', 'Đá và nước ở 0 °C')]

def khung1(img, add, u, D):
    return play(img, u, D, 10, 1, SHOTS)
