"""Kiểm thử bộ 46 âm và biến tấu, không cần GPU."""
import unittest
import numpy as np
from am_thanh import am_thanh as a
from am_thanh import bo_sung as b

class TestAudio(unittest.TestCase):
    def test_total_46(self):
        self.assertEqual(len(a.NAMES),46)
        self.assertEqual(len(set(a.NAMES)),46)
    def test_clean_samples(self):
        for name in a.NAMES:
            with self.subTest(name=name):
                sig=a.sound(name)
                self.assertEqual(sig.shape[1],2)
                self.assertTrue(np.isfinite(sig).all())
                self.assertLessEqual(np.abs(sig).max(),1.)
    def test_new_sounds_fade(self):
        for name in b.NEW_NAMES:
            with self.subTest(name=name):
                sig=a.sound(name)
                self.assertLess(np.max(np.abs(sig[0])),.002)
                self.assertLess(np.max(np.abs(sig[-1])),.01)
    def test_variant_determinism(self):
        sig=a.sound('pop')
        v1=a._variant(sig,'pop',1.,'test')
        v2=a._variant(sig,'pop',1.,'test')
        self.assertTrue(np.array_equal(v1,v2))
    def test_duck(self):
        voice=np.zeros((48000,2),np.float32)
        voice[5000:35000]=.45
        result=a.duck(voice,.6)
        self.assertLess(result[25000,0],result[0,0])
