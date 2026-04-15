import commands2
from froglib.xbox import FROGXboxDriver
from intake import Intake
from vision import Vision
import constants

class RobotContainer:
    def __init__(self):
        self.intake = Intake()
        self.vision = Vision()

        self.driver_controller = FROGXboxDriver(
            constants.Controller.DRIVER_CONTROLLER_PORT,
            constants.Controller.DEADBAND,
            constants.Controller.DEBOUNCE_PERIOD,
            constants.Controller.TRANSLATION_SLEW,
            constants.Controller.ROT_SLEW
        )

        self.configure_bindings()

    def configure_bindings(self):
        # TODO: Map the 'A' button to run the intake while held at 0.5 speed
        pass

    def get_autonomous_command(self) -> commands2.Command:
        """
        Returns the command to run during autonomous.
        """
        # TODO: Implement the auto command: 
        # Run intake at 0.75 for 2 seconds, then stop.
        return commands2.cmd.none()
