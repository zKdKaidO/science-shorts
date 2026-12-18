from .common import play

SHOTS = [(0, 'wash10', 'Đun nóng 10 lít nước'), (9.46, 'wash11', 'Điện dùng để đun nước')]

def khung6(img, add, u, D):
    return play(img, u, D, 2, 6, SHOTS)
