from .common import play, BG, TAG_TU

SHOTS = [(0, 'faraday', 'Định luật Faraday'), (3.01, 'open', 'Hở mạch'), (11.41, 'photo', 'Ảnh hay đoạn phim')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
