from .common import play

SHOTS = [(0, 'onion4', 'Vết cắt phá màng'), (9.3, 'onion5', 'Phản ứng đầu tiên')]

def khung3(img, add, u, D):
    return play(img, u, D, 6, 3, SHOTS)
