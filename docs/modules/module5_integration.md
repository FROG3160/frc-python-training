# Module 5: The Full System

This is the "Capstone" module. You will take all the individual pieces you've built and wire them into a single, functioning robot.

## 1. RobotContainer: The Wiring Board
In a real robot, `robot_container.py` is the most important file. It's where we:
- Instantiate all Subsystems.
- Connect Buttons to Commands.
- Define our **Autonomous** routines.

## 2. Autonomous Sequences
Autonomous is the first 15 seconds of the match where the robot moves by itself. We use **Command Groups** to link actions together.

```python
# Run intake for 2 seconds, then stop
auto_sequence = intake.run_intake_cmd(0.75).withTimeout(2.0).andThen(intake.stop_intake_cmd())
```

## Assignment: The Final Build
1.  Assemble your `Intake` and `Vision` logic into the provided project structure.
2.  Wire the **A button** for teleop.
3.  Implement a 2-second intake sequence for autonomous.
4.  Run the simulation and watch your virtual robot pass the "Flight Test".

[Accept the Module 5 Assignment on GitHub Classroom](https://classroom.github.com/a/example_link)
