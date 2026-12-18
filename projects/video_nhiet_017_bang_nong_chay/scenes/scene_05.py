from .common import play

SHOTS = [(0, 'noheat', 'Tắt điện, đá vẫn tan'), (8.113, 'twinice', 'Hai phễu giống nhau')]

def khung5(img, add, u, D):
    return play(img, u, D, 3, 5, SHOTS)
