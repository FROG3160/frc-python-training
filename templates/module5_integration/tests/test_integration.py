import unittest
import commands2
import wpilib
from robot_container import RobotContainer

class TestIntegration(unittest.TestCase):
    def setUp(self):
        commands2.CommandScheduler.getInstance().cancelAll()
        self.container = RobotContainer()

    def test_autonomous_sequence(self):
        auto_cmd = self.container.get_autonomous_command()
        
        # Verify it's not None
        self.assertIsNotNone(auto_cmd)
        
        # Initialize the command
        auto_cmd.initialize()
        
        # At start, intake should be running (0.75)
        auto_cmd.execute()
        self.assertEqual(self.container.intake.get_speed, 0.75)
        
        # We can't easily test the timeout in a unit test without 
        # mocking the clock, but we can verify it returns a command.
        self.assertIsInstance(auto_cmd, commands2.Command)

    def test_teleop_binding(self):
        # Verify the intake command exists
        cmd = self.container.intake.run_intake_cmd(0.5)
        self.assertIsInstance(cmd, commands2.Command)
        
        # Verify the button binding (manual check of type)
        self.assertIsInstance(self.container.driver_controller.a(), commands2.button.Trigger)

if __name__ == "__main__":
    unittest.main()
