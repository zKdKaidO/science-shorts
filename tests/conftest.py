"""Cờ dòng lệnh của pytest cho test so ảnh."""


def pytest_addoption(parser):
    parser.addoption("--cap-nhat", action="store_true", default=False,
                     help="Chấp nhận ảnh vừa render làm ảnh chuẩn mới (ghi đè tests/fixtures/images/).")
