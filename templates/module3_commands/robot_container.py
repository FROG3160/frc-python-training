from froglib.xbox import FROGXboxDriver
from intake import Intake
import constants

class RobotContainer:
    def __init__(self):
        # 1. Instantiate the Subsystem
        self.intake = Intake()

        # 2. Instantiate the Driver Controller (Port 0)
        # FROGXboxDriver requires several parameters for deadband and slew rates
        self.driver_controller = FROGXboxDriver(
            constants.Controller.DRIVER_CONTROLLER_PORT,
            constants.Controller.DEADBAND,
            constants.Controller.DEBOUNCE_PERIOD,
            constants.Controller.TRANSLATION_SLEW,
            constants.Controller.ROT_SLEW
        )

        self.configure_bindings()

    def configure_bindings(self):
        """
        Connects buttons to commands.
        """
        # TODO: Map the 'A' button of the self.driver_controller 
        # to the self.intake.run_intake_cmd(0.5) command.
        # It should run WHILE the button is held (whileTrue).
        pass
