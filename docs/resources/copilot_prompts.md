# The Copilot Prompt Book (for FRC)

GitHub Copilot is your senior pair-programmer. To get the best out of it, you need to ask good questions.

## 1. Code Discovery (The "What" Prompts)
Use these when looking at the `2026-rebuilt` repo for the first time.

- *"Explain what this subsystem does in terms a high schooler would understand."*
- *"Where is the motor configuration for the shooter? Show me the line number."*
- *"How does this command finish? Is there an `isFinished` method?"*

## 2. Refactoring (The "Better" Prompts)
Use these when you have code that works but looks messy.

- *"How do I simplify this if/else block using a list comprehension?"*
- *"Can I replace this math with a function from the `wpimath` library?"*
- *"Add type hints to this function to make it more professional."*

## 3. Debugging (The "Why" Prompts)
Use these when you have a bug or error.

- *"I am getting a `TypeError: 'float' object is not callable`. Look at line 42 and tell me why."*
- *"Why is my `whileTrue` command only running once?"* (Great for learning about command scheduling!)
- *"Create a `pytest` test case that tries to send an invalid speed to this intake."*

## 4. The "FROG Way" (The "Style" Prompts)
Since we have custom standards, tell Copilot about them!

- *"Rewrite this as a FROGlib factory method ending in `_cmd`."*
- *"Add a `@FROGSubsystem.telemetry()` decorator to this getter method."*
- *"Help me configure this `FROGTalonFX` using the standard `get_frog_talon_config()` pattern."*

!!! danger "The AI Rule"
    Copilot will occasionally make up functions that don't exist (Hallucination). Always check the **official WPILib docs** or **FROGlib source code** if something looks suspicious!
