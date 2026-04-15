# Module 3: The Nervous System (Commands)

If Subsystems are the muscles, **Commands** are the signals from the brain telling them what to do.

## 1. The Command Paradigm
Instead of writing long, messy loops, we break robot behavior into discrete "Commands". 
- **Example**: "Run Intake" is a command. "Aim and Fire" is a command.

## 2. The _cmd Factory Pattern
We use a specific pattern for creating commands. Every subsystem should have methods that end in `_cmd`. These methods **return** a Command object.

```python
def run_intake_cmd(self, speed: float) -> Command:
    return self.run(lambda: self.set_speed(speed))
```

## 3. Triggers & Buttons
We use the `RobotContainer` to connect these commands to the Xbox controller buttons.
- `onTrue()`: The command runs once when you press the button.
- `whileTrue()`: The command runs as long as you hold the button.

## Assignment: Command & Control
1.  Implement the `run_intake_cmd` in your `Intake` class.
2.  Open `robot_container.py` and map the **A button** to your intake command.

[Accept the Module 3 Assignment on GitHub Classroom](https://classroom.github.com/a/example_link)
