from .common import play

SHOTS = [(0, 'wash2', 'Bốn miếng vải giống nhau'), (14.84, 'wash3', 'Chỉ đổi hai yếu tố')]

def khung2(img, add, u, D):
    return play(img, u, D, 2, 2, SHOTS)
