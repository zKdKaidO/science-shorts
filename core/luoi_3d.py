"""Gom lệnh vẽ tam giác 3D: CPU chuẩn bị hình học, GPU depth và Blinn-Phong.

Ví dụ: Mesh3D(cam).draw(mesh, color=(.8,.8,.9)).flush(img)
"""
import numpy as np
from .mesh_meta import MeshJob

class Mesh3D:
    """Bộ ghi lệnh GPU mesh (không dựng pixel trên CPU)."""
    def __init__(self,cam,fog0=12.0,fog1=60.0,anh_sang=None):
        self.cam=cam
        self.jobs=[]
        self.fog0,self.fog1=fog0,fog1
        from . import design_tokens
        ten=anh_sang if anh_sang is not None else getattr(design_tokens,"ANH_SANG",None)
        self.den=None
        if ten: self.anh_sang(ten)

    def anh_sang(self,bo,nang=1.0,t=None,**chinh):
        """Chọn bộ đèn cho các lệnh draw SAU lời gọi này (core/anh_sang.py). None = tắt (công thức cũ)."""
        from .anh_sang import bo_den
        self.den=None if bo is None else bo_den(bo,nang=nang,t=t,**chinh)
        return self

    def draw(self,mesh,xform=None,color=(.8,.8,.8),metal=.0,alpha=1.,glow=.0,wire=False,vat_lieu=None):
        """vat_lieu: tên trong core.vat_lieu.VAT_LIEU / tên màu gốc / VatLieu. Có bộ đèn mà không có vat_lieu
        -> color, metal tự đổi sang vật liệu tương đương."""
        if xform is None: xform=np.eye(4,dtype=np.float32)
        xform=np.asarray(xform,dtype=np.float32)
        if xform.shape!=(4,4): raise ValueError('xform phải là ma trận 4×4')
        vl=None
        if vat_lieu is not None:
            from .vat_lieu import vat_lieu as _vl
            vl=_vl(vat_lieu)
        elif self.den is not None:
            from .vat_lieu import tu_mau
            vl=tu_mau(color,metal)
        self.jobs.append(MeshJob(mesh,self.cam,xform,tuple(color),metal,alpha,glow,wire,self.fog0,self.fog1,vl,self.den))

    def flush(self,img):
        if not hasattr(img,'mesh_jobs'):raise TypeError('img phải là Layer của core.engine')
        img.mesh_jobs.extend(self.jobs)
        self.jobs=[]
