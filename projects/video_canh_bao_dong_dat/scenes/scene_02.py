from .common import play

SHOTS = [(0, 'quake2', 'Trượt dọc đứt gãy'), (7.46, 'quake3', 'Rung động lan ra')]

def khung2(img, add, u, D):
    return play(img, u, D, 3, 2, SHOTS)
