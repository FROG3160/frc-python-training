# Module 1.5: The Detective (Debugging)

When your robot doesn't behave, you don't just stare at the code. You become a detective. We use the **VS Code Debugger** to stop time and look inside the robot's brain.

## 1. Breakpoints: Stopping Time
A **Breakpoint** tells Python: "Stop right here! I want to look around."

1.  Open any Python file.
2.  Click the space just to the left of the line numbers. A **red dot** will appear. 
3.  When you run the "Debug" command, Python will freeze when it hits that dot.

## 2. The Debug Console
While Python is frozen, you can use the **Debug Console** (at the bottom of VS Code) to talk to the robot.

- You can type variable names to see their value.
- You can even **change** the value! If the motor speed is `0.5`, you can type `self.speed = 1.0` and hit Enter. When you resume, the robot will use the new value.

## 3. Step By Step
Once frozen, use the controls at the top of VS Code:
- **Step Over (F10)**: Go to the next line.
- **Step Into (F11)**: Dive inside a function to see how it works.
- **Continue (F5)**: Let the code run until it hits the next breakpoint.

!!! success "Copilot as a Detective"
    If you get an error message (a "Traceback"), copy the whole thing and paste it into Copilot with:
    *"Explain this error and tell me which line I should put a breakpoint on to find the cause."*

!!! activity "Assignment: The Bug Hunt"
    1. Open the [Module 1.5 Template](https://classroom.github.com/a/example_link).
    2. Follow the instructions in the `README.md` to use the debugger to fix `buggy_math.py`.
    3. Run `pytest` to confirm your fix.
    4. Submit a Pull Request with your solution.
