#!/usr/bin/env python3
import commands2
import wpilib
from robot_container import RobotContainer

class MyRobot(commands2.TimedCommandRobot):
    def robotInit(self) -> None:
        # TODO: Instantiate the RobotContainer
        self.container = None 
        self.auto_command = None

    def autonomousInit(self) -> None:
        # TODO: Get the autonomous command from the container
        # and schedule it if it exists.
        pass

    def teleopInit(self) -> None:
        if self.auto_command:
            self.auto_command.cancel()

if __name__ == "__main__":
    wpilib.run(MyRobot)
