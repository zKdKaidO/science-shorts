"""Test lưới, pháp tuyến và hàm tạo đồ vật."""
import unittest
import numpy as np
from thu_vien_3d import hinh_hoc as h

class TestGeometry(unittest.TestCase):
    def test_mesh_integrity(self):
        cases=(h.sphere_mesh(),h.box_mesh(),h.box_mesh((2,2,1),.1),h.cylinder_mesh(),
               h.loft(((0,0,0,.2,.3),(1,0,0,.5,.4))),
               h.lathe(((.2,-1),(.5,0),(.2,1))),
               h.tube_along(((0,0,0),(0,1,0),(1,2,0))),h.helix_tube(),
               h.arrow3d((0,0,0),(1,1,1)),h.contact_shadow((0,0,0),1))
        for mesh in cases:
            with self.subTest(n=len(mesh.vertices)):
                self.assertEqual(mesh.normals.shape,mesh.vertices.shape)
                self.assertEqual(mesh.indices.shape[1],3)
                self.assertTrue(np.isfinite(mesh.vertices).all())
                self.assertTrue(np.isfinite(mesh.normals).all())
                self.assertLess(mesh.indices.max(),len(mesh.vertices))
    def test_sphere_outward(self):
        mesh=h.sphere_mesh()
        self.assertTrue((np.sum(mesh.vertices*mesh.normals,axis=-1)>-.001).all())
    def test_helix_extent(self):
        mesh=h.helix_tube(.5,.02,5,2)
        self.assertAlmostEqual(mesh.vertices[:,1].max()-mesh.vertices[:,1].min(),2,delta=.1)
