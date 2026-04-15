import unittest
from intake import Intake

class TestIntakeSubsystem(unittest.TestCase):
    def setUp(self):
        self.intake = Intake()

    def test_initialization(self):
        # In FROGlib, @telemetry methods become properties!
        # Access them without parentheses.
        self.assertEqual(self.intake.get_speed, 0.0)

    def test_run_forward(self):
        self.intake.run(0.75)
        self.assertEqual(self.intake.get_speed, 0.75)

    def test_run_reverse(self):
        self.intake.run(-0.5)
        self.assertEqual(self.intake.get_speed, -0.5)

    def test_clamping_high(self):
        self.intake.run(1.5)
        self.assertEqual(self.intake.get_speed, 1.0)

    def test_clamping_low(self):
        self.intake.run(-2.0)
        self.assertEqual(self.intake.get_speed, -1.0)

    def test_stop(self):
        self.intake.run(1.0)
        self.intake.stop()
        self.assertEqual(self.intake.get_speed, 0.0)

if __name__ == "__main__":
    unittest.main()
