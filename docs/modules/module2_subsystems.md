# Module 2: The Muscle (Subsystems)

A robot is made of parts: intakes, shooters, and drivetrains. In code, we call these **Subsystems**.

## 1. What is a Subsystem?
A Subsystem is a Python **Class** that "owns" a piece of hardware. It is responsible for:
- Initializing the motors and sensors.
- Keeping track of the state (Is the intake up or down?).
- Providing methods to move the hardware.

## 2. The FROGSubsystem Standard
On Team 3160, we use a special version of a subsystem called `FROGSubsystem`. It gives us two powerful tools:

### @telemetry
If you put `@FROGSubsystem.telemetry()` above a method, that value is automatically sent to our dashboards.
```python
@FROGSubsystem.telemetry()
def get_speed(self):
    return self.motor.get()
```

### @tunable
If you want to change a value (like motor speed) while the robot is running, use `@tunable`. This creates a slider on the dashboard!

## Assignment: Virtual Intake
In this assignment, you will build an intake from scratch.
1.  **Inherit** from `FROGSubsystem`.
2.  **Instantiate** a `MockMotor`.
3.  **Implement** `run()`, `stop()`, and `get_speed()`.

[Accept the Module 2 Assignment on GitHub Classroom](https://classroom.github.com/a/example_link)
