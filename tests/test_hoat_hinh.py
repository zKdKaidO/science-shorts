"""Test easing và thời gian, không cần GPU."""
import unittest
import numpy as np
from core import hoat_hinh as h

class TestAnimation(unittest.TestCase):
    def test_easing_boundaries(self):
        funcs=(h.linear,h.in_quad,h.out_quad,h.in_out_quad,h.in_cubic,h.out_cubic,
               h.in_out_cubic,h.out_quart,h.out_expo,h.in_out_expo,h.out_back,
               h.in_out_back,h.out_elastic,h.out_bounce,h.in_out_sine)
        for fn in funcs:
            with self.subTest(fn=fn.__name__):
                self.assertAlmostEqual(fn(0.),0.,places=5)
                self.assertAlmostEqual(fn(1.),1.,places=5)
    def test_monotone_ease(self):
        for fn in (h.linear,h.in_quad,h.out_quad,h.in_out_cubic,h.out_quart,h.out_expo,h.in_out_sine):
            ys=np.array([fn(v) for v in np.linspace(0,1,100)])
            self.assertTrue((np.diff(ys)>=-1e-8).all())
    def test_keys_and_tween(self):
        self.assertEqual(h.keys(1,[(0,0),(1,9),(2,10)]),9)
        self.assertAlmostEqual(h.tween(0,0,1,1,5),1)
        self.assertAlmostEqual(h.tween(1,0,1,1,5),5)
        self.assertEqual(h.stagger(0,3,1,2),1)
        self.assertEqual(h.stagger(2,3,1,2),3)
    def test_spring_reference(self):
        self.assertEqual(h.spring(0),0.)
        self.assertEqual(h.spring(1),1.)
        self.assertTrue(np.isfinite(h.spring_phys(.5)))
