from .common import play

SHOTS = [(0, 'probeheat', 'Chiếc nhiệt kế cũng nhận nhiệt'), (8.133, 'readprobe', 'Đợi số chỉ ổn định')]

def khung5(img, add, u, D):
    return play(img, u, D, 12, 5, SHOTS)
