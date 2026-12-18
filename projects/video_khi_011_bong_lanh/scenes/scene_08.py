from .common import play, BG

SHOTS = [(0, 'balloon_end', 'Quay lại quả bóng')]

def khung8(img, add, u, D):
    return play(img, u, D, BG, 8, SHOTS, 8)
