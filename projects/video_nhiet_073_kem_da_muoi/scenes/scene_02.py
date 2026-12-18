from .common import play

SHOTS = [(0, 'saltbath', 'Thêm muối bên ngoài'), (9.693, 'creamcold', 'Nhiệt độ có thể xuống −15 °C')]

def khung2(img, add, u, D):
    return play(img, u, D, 10, 2, SHOTS)
