from froglib.subsystem import FROGSubsystem
import commands2

class MockMotor:
    """
    Think of this class as the 'Blueprint' for a motor. 
    It defines what a motor IS and what it can DO.
    """
    def __init__(self):
        self._speed = 0.0

    def set(self, speed: float):
        self._speed = max(-1.0, min(1.0, speed))

    def get(self) -> float:
        return self._speed


class Intake(FROGSubsystem):
    """
    The Intake is a 'Subsystem'. In FROGlib, we use FROGSubsystem 
    instead of the standard WPILib Subsystem because it adds 
    automatic logging and telemetry features.
    """

    def __init__(self):
        # super().__init__() calls the 'parent' (FROGSubsystem) constructor.
        # This is like plugging the subsystem into the robot's main power.
        super().__init__()

        # --- INSTANTIATION ---
        # Here, we create an 'Instance' of a motor. 
        # We are taking the 'MockMotor' blueprint and making a real object 
        # named 'self.motor' that lives inside our Intake.
        
        # TODO: Instantiate a MockMotor object and assign it to self.motor
        # Hint: self.motor = MockMotor()
        pass

    @FROGSubsystem.telemetry()
    def get_speed(self) -> float:
        """
        The @telemetry decorator automatically sends this value 
        to NetworkTables/AdvantageScope so we can see it on a graph!
        """
        # TODO: Return the current speed of the motor object
        return 0.0

    def run(self, speed: float):
        """Sets the intake motor speed."""
        # TODO: Call the 'set' method on your self.motor object
        pass

    def stop(self):
        """Stops the intake motor."""
        # TODO: Set the motor speed to 0.0
        pass
