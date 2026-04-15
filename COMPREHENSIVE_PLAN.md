# Comprehensive FRC Python Course Plan: The FROG 3160 Path

## 1. Vision & Goals
Transform a beginner student into a contributing member of the FROG 3160 programming team. The course is **self-paced, simulation-first, and production-aligned**, using the `2026-rebuilt` robot code as the primary textbook.

## 2. Pedagogical Framework: "The Living Textbook"
- **Integrated Learning**: No "Hello World". Concepts are taught by modifying and simulating real robot code.
- **AI-Native Workflow**: Deep integration of **VS Code + GitHub Copilot**. Students learn to use AI as a "Pair Programmer" (e.g., "Explain this FROGlib decorator").
- **Simulation-First**: 100% of assignments are testable via `pytest` and RobotPy simulation.
- **FROGlib Standards**: Teaching custom HAL, `@telemetry`, and `_cmd` factory patterns from day one.

## 3. Tooling & Environment
- **Platform**: **GitHub Classroom** for assignments + **GitHub Codespaces** (via Dev Containers) for a zero-install browser-based environment.
- **Documentation**: **MkDocs (Material Theme)** hosted on `frog3160.github.io`, providing a searchable, book-like guide with direct links to the production repo.
- **Feedback**: Automated autograding via GitHub Actions + Mentor Code Reviews on Pull Requests.

---

## 4. Detailed Module Roadmap

### Module 0: The Workshop (Environment & Setup)
*Goal: Get the tools running and run the 2026 robot in simulation.*
- **Setup**: VS Code, Python 3.12, Git, and GitHub CLI.
- **First Run**: Clone `2026-rebuilt`, run `robotpy sim`, and see telemetry in AdvantageScope.
- **Copilot Onboarding**: Prompting Copilot to explain a specific file in the `roborio/` directory.

### Module 1: The Blueprint (Python, OOP & Subsystems)
*Goal: Understand how we encapsulate hardware using FROGlib.*
- **Python**: Variables, Math, Classes, Inheritance (`FROGSubsystem`).
- **Assignments**: 
  - `deadband()` function using joystick constants.
  - `VirtualIntake` subsystem inheriting from `FROGSubsystem` with `@telemetry`.
- **Standards**: Using `constants.py` and initializing hardware in `__init__`.

### Module 2: The Nervous System (Commands & Triggers)
*Goal: Learn event-driven programming and the Command-based framework.*
- **Concepts**: Lambdas, Command Factories, Triggers, Composition (`alongWith`, `andThen`).
- **Assignments**: 
  - Create `_cmd` factory methods for the `VirtualIntake`.
  - Bind Xbox buttons (A, B, X, Y) to actions in `RobotContainer`.
- **Standard**: Every action must be a `Command`.

### Module 3: The Eyes (Vision & Data Processing)
*Goal: Processing sensor data with lists and loops.*
- **Python**: Lists, Loops, Dictionaries, Filtering logic.
- **FRC Application**: Parsing `PhotonTrackedTarget` results.
- **Assignment**: "Target Hunter" - Write a loop to find the best AprilTag or Fuel based on area and confidence, mirroring `vision.py`.

### Module 4: The Secret Sauce (FROGlib Deep Dive)
*Goal: Master the team's custom abstraction layer.*
- **Deep Dives**: 
  - How `@telemetry` and `@tunable` work (Descriptors).
  - `FROGTalonFX` configuration and its built-in `DCMotorSim`.
  - Swerve Kinematics basics.
- **Assignment**: Add a new tunable PID value to a subsystem and observe the change in a simulated response graph.

### Module 5: Pathfinding & Automation (Advanced Logic)
*Goal: Autonomous routines and state-space control.*
- **Concepts**: PathPlanner integration, `DeferredCommand`, and complex command groups.
- **Assignment**: Build a "Score at Tower" sequence that combines pathfinding, aiming (from Module 3), and firing.

### Module 6: The Capstone (Integration & PRs)
*Goal: Deliver a production-ready feature.*
- **Task**: Implement a real feature request from the team's GitHub issues (e.g., "Add unjam routine to Hopper").
- **Process**: Branching, Commit standards, testing in sim, and opening a Pull Request for mentor review.

---

## 5. Recommended Resources for Self-Paced Success
1.  **AdvantageScope Documentation**: Crucial for understanding high-fidelity telemetry.
2.  **WPILib New for 2026**: Keeping students updated on framework changes.
3.  **PathPlanner Wiki**: For understanding how we handle complex motion.
4.  **Team "Code of Conduct" (Style Guide)**: Explicitly documenting the `_cmd` and `constants` naming rules.

## 6. Next Steps for Implementation
1.  **Initialize MkDocs**: Create the `docs/` site structure in the course repo.
2.  **GitHub Classroom Setup**: Create the assignment templates for Modules 1-3.
3.  **Copilot Guide**: Create a "Prompting for FRC" reference sheet for students.
