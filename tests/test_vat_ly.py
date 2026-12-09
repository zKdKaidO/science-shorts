"""Test công thức phổ thông và tính xác định, không cần GPU."""
import unittest,math
import numpy as np
from thu_vien_3d import vat_ly as v

class TestPhysics(unittest.TestCase):
    def test_projectile(self):
        self.assertAlmostEqual(v.tam_xa(20,45),20**2/9.8,places=6)
        pos,vel=v.nem_xien(10,0,t=2)
        self.assertAlmostEqual(pos[0],20,places=6)
        self.assertAlmostEqual(pos[1],-19.6,places=6)
    def test_conservation(self):
        a,b=v.va_cham(2.,4.,1.,-3.)
        self.assertAlmostEqual(2*4+1*-3,2*a+b,places=6)
        self.assertAlmostEqual(.5*2*4**2+.5*1*3**2,.5*2*a*a+.5*b*b,places=6)
        _,_,_,wd,wt,total=v.con_lac_lo_xo(25,1,.6,.2,np.linspace(0,8,30))
        self.assertLess(float(np.ptp(total)),1e-6)
    def test_snell_lens_gas(self):
        self.assertAlmostEqual(math.sin(v.khuc_xa(1,1.5,math.pi/6)),1/3)
        self.assertIsNone(v.khuc_xa(1.5,1,math.pi/3))
        d,m=v.anh_qua_thau_kinh(.1,.3)
        self.assertAlmostEqual(d,.15)
        self.assertAlmostEqual(v.khi_li_tuong(1,300,.025),99773.551416,places=2)
    def test_decay_and_electrics(self):
        self.assertAlmostEqual(float(v.phan_ra(100,5730,11460)),25.)
        e=v.dien_truong([1e-9],[(0,0)],(1,0))
        self.assertTrue(abs(e[0]-8.9875517923)<1e-6)
        i,*_=v.mach_rlc(20,.02,1e-4,120,50,np.linspace(0,1,20))
        self.assertTrue(np.isfinite(i).all())
    def test_particle_deterministic(self):
        a=v.mo_phong_phan_tu(10,300,(2,2,2),1,seed=42)[0]
        b=v.mo_phong_phan_tu(10,300,(2,2,2),1,seed=42)[0]
        self.assertTrue(np.array_equal(a,b))
