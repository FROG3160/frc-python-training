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

    def run_intake_cmd(self, speed: float) -> Command:
        # TODO: Copy your implementation from Module 3
        pass

    def stop_intake_cmd(self) -> Command:
        # TODO: Copy your implementation from Module 3
        pass
