from .common import play

SHOTS = [(0, 'karst10', 'Nếu lớp phủ là cát?'), (7.52, 'karst11', 'Còn hố giữa phố?'), (12.0, 'karst0', 'Nhìn sâu xuống dưới'), (15.65, 'karst8', 'Dưới bãi cỏ')]

def khung6(img, add, u, D):
    return play(img, u, D, 9, 6, SHOTS)
