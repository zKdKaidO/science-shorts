from .common import play, BG

SHOTS = [(0, 'ke_equal', 'Nhiệt độ cho biết gì')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 8)
