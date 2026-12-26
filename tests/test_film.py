import unittest
from film import resistance_per_um
class TestFilm(unittest.TestCase):
    def test_no_liner(self):
        r=resistance_per_um(30,40,0,2e-8,1e-7)
        self.assertAlmostEqual(r['ideal_resistance_ohm_per_um'],r['unlined_resistance_ohm_per_um'])
    def test_more_resistive_liner(self):
        r=resistance_per_um(30,40,2,2e-8,1e-7)
        self.assertGreater(r['ideal_resistance_ohm_per_um'],r['unlined_resistance_ohm_per_um'])
