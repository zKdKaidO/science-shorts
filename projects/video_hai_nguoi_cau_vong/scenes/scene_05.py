from .common import play

SHOTS = [(0, 'rain8', 'Nếu bước sang bên?'), (12.2, 'rain9', 'Hai vị trí, hai góc nhìn')]

def khung5(img, add, u, D):
    return play(img, u, D, 10, 5, SHOTS)
