from .common import play

SHOTS = [(0, 'capacity', 'Nhiệt dung của cả vật'), (10.553, 'equalcap', 'Khi nào được chia đôi?')]

def khung8(img, add, u, D):
    return play(img, u, D, 6, 8, SHOTS)
