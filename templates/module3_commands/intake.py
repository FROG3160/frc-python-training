from froglib.subsystem import FROGSubsystem
from commands2 import Command, cmd
import commands2

class MockMotor:
    def __init__(self):
        self._speed = 0.0
    def set(self, speed: float):
        self._speed = max(-1.0, min(1.0, speed))
    def get(self) -> float:
        return self._speed


class Intake(FROGSubsystem):
    def __init__(self):
        super().__init__()
        self.motor = MockMotor()

    @FROGSubsystem.telemetry()
    def get_speed(self) -> float:
        return self.motor.get()

    def set_speed(self, speed: float):
        self.motor.set(speed)

    # --- COMMAND FACTORIES ---

    def run_intake_cmd(self, speed: float) -> Command:
        """
        Returns a command that runs the intake at the given speed.
        We use self.run(lambda: ...) which is inherited from Subsystem.
        It runs the action repeatedly until the command is interrupted.
        """
        # TODO: Implement this using self.run()
        pass

    def stop_intake_cmd(self) -> Command:
        """
        Returns a command that stops the intake.
        We use self.runOnce(lambda: ...) which is inherited from Subsystem.
        It runs the action once and then finishes.
        """
        # TODO: Implement this using self.runOnce()
        pass
