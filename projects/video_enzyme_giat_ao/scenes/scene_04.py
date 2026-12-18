from .common import play

SHOTS = [(0, 'wash6', 'Enzyme cắt ở đâu?'), (8.68, 'wash7', 'Từng mảnh nhỏ rời ra')]

def khung4(img, add, u, D):
    return play(img, u, D, 2, 4, SHOTS)
