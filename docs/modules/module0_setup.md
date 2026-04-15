# Module 0: The Workshop (Setup)

Before we start building robots, we need to set up our workshop. You have two options: the **Easy Route** (Browser) or the **Professional Route** (Local).

## Option 1: The Easy Route (GitHub Codespaces)
This is the recommended way to start. You don't need to install anything on your computer.

1.  Open your assignment repository on GitHub.
2.  Click the green **Code** button.
3.  Select the **Codespaces** tab and click **Create codespace on main**.
4.  Wait about 60 seconds for the environment to build. Everything you need (Python, WPILib, FROGlib) is already installed!

## Option 2: The Professional Route (Local Setup)
If you want to run the robot code on your own laptop, follow these steps.

### 1. Install VS Code
Download and install [Visual Studio Code](https://code.visualstudio.com/).

### 2. Install Python 3.12
Ensure you have Python 3.12 installed. You can check by running `python --version` in your terminal.

### 3. Essential Extensions
Open VS Code and install these extensions:
- **Python** (Microsoft)
- **Pylance** (Microsoft)
- **GitHub Copilot** (GitHub) - *Requires a GitHub account and student verification!*

### 4. GitHub CLI
The `gh` tool helps us manage our repositories from the terminal. 
- **Windows:** `winget install GitHub.cli`
- **Linux (Pop!_OS):** `sudo apt install gh`

## Your First Mission
Once your environment is ready, your first task is to clone the 2026 robot code and run it in simulation.

1.  Open your terminal.
2.  Run: `gh repo clone FROG3160/2026-rebuilt`
3.  Enter the directory: `cd 2026-rebuilt/roborio`
4.  Run the simulation: `python3 -m robotpy sim`

!!! success "Success Check"
    If the Sim GUI opens and you can see the robot field, your setup is complete!
