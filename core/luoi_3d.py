"""Gom lệnh vẽ tam giác 3D: CPU chuẩn bị hình học, GPU depth và Blinn-Phong.

Ví dụ: Mesh3D(cam).draw(mesh, color=(.8,.8,.9)).flush(img)
"""
import numpy as np
from .mesh_meta import MeshJob

class Mesh3D:
    """Bộ ghi lệnh GPU mesh (không dựng pixel trên CPU)."""
    def __init__(self,cam,fog0=12.0,fog1=60.0):
        self.cam=cam
        self.jobs=[]
        self.fog0,self.fog1=fog0,fog1

    def draw(self,mesh,xform=None,color=(.8,.8,.8),metal=.0,alpha=1.,glow=.0,wire=False):
        if xform is None: xform=np.eye(4,dtype=np.float32)
        xform=np.asarray(xform,dtype=np.float32)
        if xform.shape!=(4,4): raise ValueError('xform phải là ma trận 4×4')
        self.jobs.append(MeshJob(mesh,self.cam,xform,tuple(color),metal,alpha,glow,wire,self.fog0,self.fog1))

    def flush(self,img):
        if not hasattr(img,'mesh_jobs'):raise TypeError('img phải là Layer của core.engine')
        img.mesh_jobs.extend(self.jobs)
        self.jobs=[]
