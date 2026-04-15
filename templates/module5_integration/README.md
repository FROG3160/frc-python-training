# Module 5: The Full System (The Capstone)

## Objective
Congratulations! You've reached the final stage. Your goal is to assemble the individual components you've built into a fully functioning robot program. You will also practice the standard team workflow for submitting your code.

## Concepts Covered
1.  **System Integration:** Wiring subsystems and commands together in `RobotContainer`.
2.  **The Robot Loop:** How `robot.py` coordinates autonomous and teleop modes.
3.  **Git Workflow:**
    - `git add` and `git commit` your changes.
    - `git push` to your GitHub repository.
    - Create a **Pull Request (PR)** for a mentor to review.

## Your Task: The Final Build
You are provided with a complete project structure. However, several critical "wires" are missing:

1.  **Bring your logic:** Copy your implementation logic for the `Intake` (Module 3) and your `find_best_target` logic (Module 4) into the provided files.
2.  **Wiring the Intake:** In `robot_container.py`, map the Xbox controller **A button** to run the intake while held.
3.  **Autonomous Logic:** In `robot_container.py`, create a command factory `get_autonomous_command()` that:
    - Runs the intake at 0.75 speed for 2 seconds.
    - Then stops the intake.
    - Hint: Use `self.intake.run_intake_cmd(0.75).withTimeout(2.0).andThen(self.intake.stop_intake_cmd())`.

## Submission Workflow (The Professional Way)
1.  **Commit your code:** 
    ```bash
    git add .
    git commit -m "Final integration complete"
    ```
2.  **Push to GitHub:**
    ```bash
    git push origin main
    ```
3.  **Create a Pull Request:** Go to your repository on GitHub.com and click "New Pull Request". Assign your mentor as a reviewer.

## Testing
The final test suite will simulate a full robot "flight":
```bash
pytest tests/test_integration.py
```
*(Passing this test means your virtual robot is ready for the field!)*
