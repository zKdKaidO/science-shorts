from .common import play

SHOTS = [(0, 'hydro10', 'Điện đến vào giờ nào?'), (9.58, 'hydro11', 'Hai cách sản xuất')]

def khung6(img, add, u, D):
    return play(img, u, D, 8, 6, SHOTS)
