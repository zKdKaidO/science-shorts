"""Kiểm thử thời lượng, CUES và GPU renderer có điều kiện."""
import importlib.util
import unittest
from pathlib import Path
from core.timeline import scene_time,real_time
from core.engine import W,H,FPS
import render

class TestTimeline(unittest.TestCase):
    def test_mapping(self):
        r=dict(k=1,D=10,reference=8)
        self.assertEqual(scene_time(r,5),(4,8))
        self.assertAlmostEqual(real_time(r,4),5.)
    def test_project_listing(self):
        self.assertIn('video_demo',[p.name for p in render.projects()])
        self.assertIn('video_mau',[p.name for p in render.projects()])
    def test_video_dung_xong_nam_o_thu_muc_chung(self):
        from core import pipeline
        self.assertEqual(pipeline.THANH_PHAM,render.THANH_PHAM)
    def test_dimensions(self):
        self.assertEqual((W,H,FPS),(1080,1920,60))

@unittest.skipUnless(importlib.util.find_spec('moderngl') and importlib.util.find_spec('glfw'),
                    'GPU không có trong môi trường kiểm thử')
class TestGPU(unittest.TestCase):
    def test_context_and_shader(self):
        try:
            from core.gpu_renderer import Renderer
            with Renderer(motion_samples=0) as renderer:
                self.assertIn('NVIDIA',renderer.device.upper())
        except RuntimeError as exc:
            self.skipTest('NVIDIA GPU không khả dụng: '+str(exc))
