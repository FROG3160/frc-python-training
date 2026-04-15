# Lesson 1: Motor Speed Controller

## Getting Started

You can complete this assignment entirely in your browser, or locally on your computer.

### Option 1: In the Browser (GitHub Codespaces - Recommended)
1. On your assignment repository page in GitHub, click the green **Code** button.
2. Select the **Codespaces** tab.
3. Click **Create codespace on main**.
4. A VS Code window will open in your browser. Wait a minute for it to finish installing the robot libraries, then proceed to the objective!

### Option 2: Local Setup (No Docker required)
If you prefer to work on your own laptop:
1. Ensure you have [Python 3.12](https://www.python.org/downloads/) installed.
2. Clone this repository to your computer and open it in VS Code.
3. Open the terminal in VS Code and install the required FRC libraries:
   ```bash
   pip install -r requirements.txt
   ```

---

## Objective
Write a function that calculates the voltage to send to a motor based on a percentage input.

## Requirements
In `motor_logic.py`, implement the function `calculate_voltage(percentage: float) -> float`:
1.  The input `percentage` is a value between `-1.0` and `1.0`.
2.  The maximum voltage is `12.0` Volts.
3.  The output should be the `percentage` multiplied by the maximum voltage.
4.  If the input is greater than `1.0`, it should be treated as `1.0`.
5.  If the input is less than `-1.0`, it should be treated as `-1.0`.

## Example
- `calculate_voltage(0.5)` -> `6.0`
- `calculate_voltage(1.2)` -> `12.0`
- `calculate_voltage(-2.0)` -> `-12.0`

## Testing
Run the tests using:
```bash
pytest tests/test_motor_logic.py
```
