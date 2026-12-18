from .common import play, BG, TAG_TU

SHOTS = [(0, 'hang0', 'Hai dây song song'), (4.17, 'attract', 'Hút nhau'), (8.07, 'repel', 'Đẩy nhau'), (12.27, 'question', 'Đảo cả hai?')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
