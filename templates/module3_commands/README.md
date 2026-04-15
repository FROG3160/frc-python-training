# Module 3: The Nervous System (Commands & Triggers)

## Objective
Learn how to make the robot *act* by using the **Command-based paradigm**. You will transform the basic methods from Module 2 into powerful, reusable Commands and link them to a controller.

## Concepts Covered
1.  **Command Factories:** Methods that return a `Command` object. We use the suffix `_cmd` for these (e.g., `run_intake_cmd()`).
2.  **WPILib Command types:** 
    - `runOnce()`: Executes a single action and finishes immediately.
    - `run()`: Executes an action continuously until the command is interrupted.
    - `startEnd()`: Runs one action when it starts and another when it ends.
3.  **Triggers:** Linking hardware events (like pressing a button on the Xbox controller) to Commands.

## 1. The "_cmd" Standard
In our team's code, Subsystems shouldn't just have methods that "do" things; they should have methods that **return Commands**. 

Example:
```python
def run_cmd(self) -> Command:
    """Returns a command that runs the motor until interrupted."""
    return self.run(lambda: self.motor.set(1.0))
```

## 2. Button Mapping
We use the `RobotContainer` to map buttons to commands.
- `onTrue()`: Runs the command once when the button is pressed.
- `whileTrue()`: Runs the command as long as the button is held.

## Your Task
1.  **Subsystem Commands:** Open `intake.py`. Implement the `run_intake_cmd()` and `stop_intake_cmd()` factories.
2.  **Robot Bindings:** Open `robot_container.py`. Map the **A button** on the Xbox controller to run the intake while held.

## Testing
Verify your command logic and button mapping with:
```bash
pytest tests/test_commands.py
```
