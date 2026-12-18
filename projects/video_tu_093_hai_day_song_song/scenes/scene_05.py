from .common import play, BG, TAG_TU

SHOTS = [(0, 'forceR', 'Lực lên dây phải'), (6.81, 'both', 'Cùng chiều thì hút'), (14.25, 'onerev', 'Ngược chiều thì đẩy')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
