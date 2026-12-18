from .common import play, BG

SHOTS = [(0, 'cube', 'Một mét khối'), (6.33, 'cubes60', 'Sáu mươi phần cộng lại')]

def khung8(img, add, u, D):
    return play(img, u, D, BG, 8, SHOTS, 8)
