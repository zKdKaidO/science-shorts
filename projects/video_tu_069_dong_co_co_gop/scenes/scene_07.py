from .common import play, BG, TAG_TU

SHOTS = [(0, 'deadq', 'Đứng yên ở điểm chết?'), (3.57, 'twocoil', 'Nhiều cuộn lệch góc'), (11.91, 'end', 'Cổ góp')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
