import unittest
from electraplan import three_phase_current, voltage_drop_percent

class TestElectraPlan(unittest.TestCase):
    def test_current(self):
        self.assertAlmostEqual(three_phase_current(10, 415, 1), 13.91, places=1)

    def test_voltage_drop(self):
        self.assertGreater(voltage_drop_percent(20, 50, 415, 1.15, 0.08, 0.9), 0)

if __name__ == '__main__':
    unittest.main()