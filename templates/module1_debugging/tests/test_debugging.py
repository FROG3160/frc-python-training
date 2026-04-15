import unittest
from buggy_math import calculate_motor_output

class TestDebugging(unittest.TestCase):
    def test_within_deadband(self):
        # If input is 0.05 and deadband is 0.1, result should be 0.0
        self.assertEqual(calculate_motor_output(0.05, 0.1), 0.0)

    def test_outside_deadband(self):
        self.assertEqual(calculate_motor_output(0.5, 0.1), 0.5)

if __name__ == "__main__":
    unittest.main()
