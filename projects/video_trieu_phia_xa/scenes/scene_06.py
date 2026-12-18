from .common import play

SHOTS = [(0, 'tide10', 'Vịnh biển ngoài đời'), (11.67, 'tide11', 'Cần bảng triều địa phương')]

def khung6(img, add, u, D):
    return play(img, u, D, 7, 6, SHOTS)
