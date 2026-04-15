# Course Developer Guide

This guide covers the tools and workflows for creating and maintaining the FROG 3160 Python course. We highly recommend using **Dev Containers** to ensure a consistent environment across Pop!_OS, Windows, and student laptops.

## 1. Host Machine Setup

To use Dev Containers, you need Docker and VS Code installed on your host machine.

### For Pop!_OS (Native Linux)
1.  **Install Docker Engine:** Follow the official Docker documentation for Ubuntu/Debian to install `docker-ce`, `docker-ce-cli`, and `containerd.io`. (Do *not* use Docker Desktop for Linux as it runs in a VM).
2.  **Post-installation steps:** Add your user to the docker group so you don't need `sudo`:
    ```bash
    sudo usermod -aG docker $USER
    ```
    *(You may need to log out and log back in for this to take effect).*
3.  **Install VS Code:** Install via the Pop!_Shop or download the `.deb` from the VS Code website.

### For Windows 11
1.  **Install WSL2 (Ubuntu):** Open PowerShell as Administrator and run: `wsl --install`.
2.  **Install Docker Desktop:** Download from Docker's website. During installation, ensure the **"Use WSL 2 based engine"** option is checked.
3.  **Install VS Code:** Download and install the Windows version of VS Code.

### VS Code Extensions (Both OS)
Install the following extension in your local VS Code:
- **Dev Containers** (`ms-vscode-remote.remote-containers`)

## 2. Using the Dev Container

1. Open this repository (`frc-python-course`) in VS Code.
2. A prompt will appear in the bottom right asking if you want to "Reopen in Container". Click it. (Alternatively, press `Ctrl+Shift+P` and type `Dev Containers: Reopen in Container`).
3. VS Code will build the Docker image. This installs Python 3.12, all FRC RobotPy dependencies, and the GitHub CLI (`gh`) automatically.

Once inside the container, you can run `gh auth login` in the integrated terminal to connect your GitHub account.

---

## 3. Manual Fallback Setup (If not using Dev Containers)

If you prefer to run locally on Pop!_OS or within the Ubuntu WSL terminal, you can set up the environment manually.

### GitHub CLI (`gh`)
Essential for managing repositories and Classroom.
```bash
type -p curl >/dev/null || (sudo apt update && sudo apt install curl -y)
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh -y
```

### Python Environment
Ensure you have Python 3.12 installed, then install the core libraries:
```bash
pip install pytest pytest-mock numpy photonlibpy robotpy-commands-v2
```

## 4. GitHub Classroom Workflow

### Repository Templates
Each assignment should be its own repository template.
Structure:
```
assignment-name/
├── .devcontainer/           <-- Include this so students get the setup too!
│   └── devcontainer.json
├── .github/
│   └── classroom/
│       └── autograding.json
├── tests/
│   └── test_assignment.py
├── assignment.py (Student writes here)
└── README.md (Instructions)
```

### Autograding
We use `pytest` for autograding. The `autograding.json` file should be configured to run:
`python3 -m pytest tests/test_assignment.py`

## 5. Using AI Agents for Development

When developing course templates, using AI agents is highly encouraged. How you interact with them depends on the type of agent:

### In-Editor Agents (e.g., GitHub Copilot, Cline, Continue.dev)
Because these agents are VS Code extensions, they automatically run *inside* the Dev Container. They have seamless access to the Python environment and FRC libraries. No special configuration is needed.

### CLI Agents (e.g., Gemini CLI)
If you use a command-line agent like Gemini CLI, you must run it **inside the VS Code integrated terminal** while connected to the Dev Container. 

The `devcontainer.json` is configured to automatically install Node.js and the Gemini CLI when the container builds. 

**Workflow:**
1. Open VS Code and connect to the Dev Container.
2. Open a new terminal (`Ctrl + ~`). You are now in the container shell.
3. Run `gemini` (or your preferred CLI agent command) here. 

By running the agent inside the container, the agent can correctly execute shell commands like `pytest tests/test_assignment.py` to verify the code it generates before finalizing a template. If you run the CLI agent on your host machine (Pop!_OS or Windows), it will be able to edit files but will fail when trying to test them because the host lacks the FRC dependencies.
