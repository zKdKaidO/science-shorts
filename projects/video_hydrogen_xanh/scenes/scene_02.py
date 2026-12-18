from .common import play

SHOTS = [(0, 'hydro2', 'Tách nước bằng điện'), (7.82, 'hydro3', 'Đếm từng phân tử')]

def khung2(img, add, u, D):
    return play(img, u, D, 8, 2, SHOTS)
