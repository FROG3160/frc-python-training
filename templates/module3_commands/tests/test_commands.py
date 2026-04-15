import unittest
from unittest.mock import MagicMock
from robot_container import RobotContainer
import commands2

class TestCommandsAndBindings(unittest.TestCase):
    def setUp(self):
        # We need to initialize the CommandScheduler for these tests
        commands2.CommandScheduler.getInstance().cancelAll()
        self.container = RobotContainer()

    def test_run_intake_command(self):
        # Test the command factory directly
        command = self.container.intake.run_intake_cmd(0.8)
        
        # Commands don't do anything until they are scheduled
        command.initialize()
        command.execute()
        
        self.assertEqual(self.container.intake.get_speed, 0.8)
        command.end(False)

    def test_stop_intake_command(self):
        self.container.intake.set_speed(1.0)
        command = self.container.intake.stop_intake_cmd()
        
        command.initialize()
        command.execute()
        
        self.assertEqual(self.container.intake.get_speed, 0.0)

    def test_button_binding(self):
        # Verify the command returns the right type
        self.assertIsInstance(self.container.intake.run_intake_cmd(0.5), commands2.Command)

if __name__ == "__main__":
    unittest.main()
