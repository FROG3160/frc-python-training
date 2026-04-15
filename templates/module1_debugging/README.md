# Module 1.5: The Detective (Debugging)

## Objective
Learn how to use **Breakpoints** and the **Debugger** to find logic errors in your code.

## The Mission
We have a function `calculate_motor_output` that is supposed to ignore small joystick movements (a "deadband"). However, it's currently broken—even when the joystick is still, the motor moves!

## Instructions
1.  **Run the Test:**
    ```bash
    pytest tests/test_debugging.py
    ```
    Notice that `test_within_deadband` fails.
2.  **Set a Breakpoint:**
    - Open `buggy_math.py`.
    - Click the space to the left of line 9 (the `if` statement) to set a **red dot**.
3.  **Debug the Code:**
    - Click the "Run and Debug" icon on the left sidebar.
    - Click **"Python Debugger: Current File"**.
    - The code will pause at your red dot.
4.  **Inspect:**
    - Look at the "Variables" pane on the left.
    - Use the "Step Over" (F10) button to move line by line.
    - Notice what happens to the `result` variable when `joystick_input` is small.
5.  **Fix the Bug:**
    - Correct the logic in `buggy_math.py`.
    - Run `pytest` again to confirm all tests pass!

## Submission
Commit and push your fixed code to GitHub.
