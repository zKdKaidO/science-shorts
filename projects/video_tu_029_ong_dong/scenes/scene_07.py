from .common import play, BG, TAG_TU

SHOTS = [(0, 'slit', 'Ống xẻ dọc'), (7.27, 'slitcur', 'Vòng bị cắt'), (13.97, 'three', 'Ba thời gian rơi')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
