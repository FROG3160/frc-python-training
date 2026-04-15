# Recommendations for Course Development

Based on the FROG 3160 codebase and GitHub Classroom capabilities, here are several recommendations to improve the learning experience.

## 1. Implement "Continuous Feedback"
- **GitHub Actions:** Every template should include a GitHub Action that runs `pytest` on every push. This gives students a "green checkmark" dopamine hit when they succeed.
- **Pull Request Reviews:** Use the "Assignee" feature in GitHub Classroom to automatically assign a mentor to review a student's final PR.

## 2. Bridge the Gap to FROGlib
- **Mocking:** Teach students how to use `unittest.mock` early. This is how we test complex systems like `FROGDetector` without having a camera or RoboRIO present.
- **Dependency Management:** Show students how the robot installs libraries (like FROGlib) from GitHub URLs in `pyproject.toml`.

## 3. Emphasize Command-Based Architecture
- **Avoid "Teleop-Only" Thinking:** Many beginners try to put all logic in `teleopPeriodic`. The course should enforce the "Command Factory" pattern (`_cmd` methods) from the start.
- **Composition:** Teach how to combine commands (Sequences, Parallelism).

## 4. Simulation as a Primary Tool
- **Physics.py:** Include a simple `physics.py` in templates so students can see a virtual motor spin or a drivetrain move in the RobotPy Sim.

## 5. AI as a Mentor
- **Prompt Engineering:** Include a guide for students on how to ask AI for help (e.g., "Explain why this WPILib Command isn't finishing" vs. "Write the code for me").
