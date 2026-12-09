"""Test khả năng tạo thẻ chữ và đồng bộ âm thanh từ animation."""
import unittest
from core import the_chu
from core.engine import Layer
from core import hoat_hinh as h
from am_thanh import tu_dong

class TestText(unittest.TestCase):
    def test_cards(self):
        for im in (the_chu.highlight('PHYSICS'),the_chu.strike('NO'),
                   the_chu.bubble('HELLO'),the_chu.badge(5),the_chu.formula_card(('E','=','mc²'))):
            self.assertGreater(im.width,10)
            self.assertGreater(im.height,10)
    def test_animation_trace(self):
        title=the_chu.ribbon('PHYSICS',40)
        the_chu.AUTO_EVENTS=[]
        the_chu.pop_in(Layer(),title,500,300,1.,.5)
        self.assertIn((.5,'pop_in'),the_chu.AUTO_EVENTS)
        the_chu.AUTO_EVENTS=None
