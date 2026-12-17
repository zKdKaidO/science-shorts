"""Chứa mô tả lệnh vẽ mesh, không phụ thuộc GPU để kiểm thử hình học."""
from dataclasses import dataclass,field

@dataclass
class MeshJob:
    mesh: object
    camera: object
    xform: object
    color: tuple
    metal: float=0.0
    alpha: float=1.0
    glow: float=0.0
    wire: bool=False
    fog0: float=12.0
    fog1: float=60.0
    vl: object=None        # VatLieu (core/vat_lieu.py) hoặc None
    den: object=None       # BoDen (core/anh_sang.py) hoặc None; cả hai None -> công thức chiếu sáng cũ

@dataclass
class MeshCollector:
    jobs: list=field(default_factory=list)
    def clear(self): self.jobs.clear()
