# Module 1: GitHub & Copilot Workflow

In professional robotics, code is never written alone. We use **Git** to track changes and **GitHub Copilot** to help us write and understand code.

## 1. The Git Cycle
Every time you work on a robot feature, you follow this cycle:

1.  **Branch**: Create a new branch for your work (`git checkout -b my-feature`).
2.  **Commit**: Save your changes with a clear message (`git commit -m "Add intake logic"`).
3.  **Push**: Send your changes to GitHub (`git push origin my-feature`).
4.  **PR**: Open a **Pull Request** to ask a mentor to merge your code.

## 2. Using Copilot as a Partner
GitHub Copilot is not just for writing code; it's for **understanding** it.

### Try these prompts in VS Code:
- Highlight a function and press `Ctrl+I`, then type: `/explain How does this work?`
- Highlight a math line and type: `How do I simplify this using numpy?`
- Type a comment like: `# Command to run the intake for 2 seconds` and wait for the suggestion.

!!! warning "The Golden Rule of AI"
    Never accept code from Copilot that you don't understand. If it suggests something new, ask it: *"Why did you use that specific function?"*

## Exercise: The Tiny PR
1. Create a new branch called `setup-check`.
2. Open `constants.py` and find the `Controller` class.
3. Change the `DEADBAND` value slightly (e.g., from `0.15` to `0.16`).
4. Commit your change and push it.
5. Open a Pull Request on GitHub.

!!! info "Feedback Loop"
    Once you push your PR, our **GitHub Actions** will automatically run tests to see if you broke anything. Look for the green checkmark!
