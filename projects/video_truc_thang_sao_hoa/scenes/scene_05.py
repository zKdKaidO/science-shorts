from .common import play

SHOTS = [(0, 'mars8', 'Hai tầng cánh quạt'), (10.62, 'mars9', 'Càng xa trục càng nhanh')]

def khung5(img, add, u, D):
    return play(img, u, D, 5, 5, SHOTS)
