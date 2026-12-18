from .common import play, BG, TAG_TU

SHOTS = [(0, 'molecule', 'Phân tử đứng gần chỗ cũ'), (6.07, 'count', 'Đếm vùng nén')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
