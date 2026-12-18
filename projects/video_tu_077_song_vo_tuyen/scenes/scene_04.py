from .common import play, BG, TAG_TU

SHOTS = [(0, 'notpath', 'Không phải quỹ đạo'), (11.47, 'frozen', 'Dãy mũi tên')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
