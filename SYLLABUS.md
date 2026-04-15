# FROG 3160 Python Robotics Course Syllabus

This course is designed to take a student from zero programming knowledge to being able to contribute to the FROG 3160 robot codebase using RobotPy and FROGlib.

## Module 1: Python Fundamentals for FRC
*Focus: Learning the language basics.*

1.  **Environment Setup**
    *   Installing VS Code and Python.
    *   Using the Terminal.
2.  **Everything is an Object (Interactive Python)**
    *   Using the REPL (Python Shell).
    *   Proving that Strings, Floats, and Integers have methods (`dir()`, `type()`).
    *   *Exercise:* Exploring a `PhotonTrackedTarget` object in the shell.
3.  **Variables & Data Types**
    *   Storing numbers (Int, Float), text (String), and logic (Bool).
    *   *Exercise:* Calculating motor speeds based on percentages.
4.  **Control Flow**
    *   `if`/`elif`/`else` for decision making.
    *   `for` and `while` loops.
    *   *Exercise:* Filtering sensor readings.
5.  **The Detective: Debugging**
    *   Using the VS Code Debugger.
    *   Setting Breakpoints and watching variables.
    *   Using the Debug Console to change robot state live.
6.  **Functions**
    *   Writing reusable code blocks.
    *   Parameters and return values.
7.  **Classes & Objects (OOP)**
    *   Understanding `self`.
    *   Attributes (state) and Methods (behavior).
    *   *Exercise:* Creating a simple `Motor` class.

## Module 2: Git & Collaborative Development
*Focus: Working like a pro.*

1.  **Git Basics**
    *   Commit, Push, Pull.
    *   Branching and Merging.
2.  **GitHub Classroom**
    *   How to accept assignments.
    *   Using Pull Requests for code review.
3.  **Clean Code & Standards**
    *   Naming conventions.
    *   Docstrings (the `_cmd` convention).

## Module 3: WPILib Command-Based Programming
*Focus: How the robot "thinks".*

1.  **The Robot Loop**
    *   `robotInit`, `teleopPeriodic`, etc.
2.  **Subsystems**
    *   Encapsulating hardware.
    *   `periodic()` methods.
3.  **Commands**
    *   `initialize`, `execute`, `isFinished`, `end`.
    *   Factory methods (`run()`, `runOnce()`).
4.  **Triggers & Scheduling**
    *   Binding buttons to commands.

## Module 4: FROGlib & Hardware
*Focus: Using the team's tools.*

1.  **FROGTalonFX & Sensors**
    *   Configuring motors and CANcoders.
2.  **Swerve Drive**
    *   Kinematics and Module states.
3.  **Vision & Detection**
    *   PhotonVision and `FROGDetector`.
4.  **Autonomous**
    *   PathPlanner integration.
