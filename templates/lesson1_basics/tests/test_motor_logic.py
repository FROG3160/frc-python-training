import unittest
from motor_logic import calculate_voltage

class TestMotorLogic(unittest.TestCase):
    def test_nominal_speed(self):
        self.assertEqual(calculate_voltage(0.5), 6.0)
        self.assertEqual(calculate_voltage(0.0), 0.0)
        self.assertEqual(calculate_voltage(-0.25), -3.0)

    def test_clamping_high(self):
        self.assertEqual(calculate_voltage(1.0), 12.0)
        self.assertEqual(calculate_voltage(1.5), 12.0)
        self.assertEqual(calculate_voltage(100.0), 12.0)

    def test_clamping_low(self):
        self.assertEqual(calculate_voltage(-1.0), -12.0)
        self.assertEqual(calculate_voltage(-1.1), -12.0)
        self.assertEqual(calculate_voltage(-50.0), -12.0)

if __name__ == "__main__":
    unittest.main()
