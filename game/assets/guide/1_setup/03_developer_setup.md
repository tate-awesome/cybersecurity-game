# Developer Setup

To run the app from source, clone the repository, create a Python 3.15 virtual environment at the repository root, and install both requirements files. Complete the Quick Setup steps for your platform first, because Nmap, Npcap and the system settings are still needed.

### 1. Install the tools

- **Python 3.15** from [python.org](https://www.python.org/downloads/). On Windows, tick **Add python.exe to PATH** in the installer.
- **Git** from [git-scm.com](https://git-scm.com/downloads).
- **Linux only:** the packet interception package builds from source, so also run `sudo apt install libnetfilter-queue-dev`.

### 2. Clone the repository

```
git clone https://github.com/tate-awesome/cybersecurity-game.git
cd cybersecurity-game
```

### 3. Create the virtual environment

Create it in the repository root and name it `venv`. The project's type-checker settings in `game/pyproject.toml` expect it there.

```
python -m venv venv
```

Activate your venv.

### 4. Install the requirements

```
cd game
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

- `requirements.txt` holds what the app needs to run. Platform-specific packages, such as pydivert on Windows and netfilterqueue on Linux, will only be installed on their own platform.
- `requirements-dev.txt` holds the developer tools: pyright for type checking and graphifyy for the codebase knowledge graph.

### 5. Run the app

From the `game/` folder, with the venv active:

```
python main.py
```

The app asks for administrator rights and restarts itself with them, as the .exe does. On Windows it's more reliable to open your terminal or editor with **Run as administrator** first.

### Check your setup

- Run `pyright` from the `game/` folder to type-check the code.
- Run `graphify update .` after changing code, to keep the knowledge graph in `graphify-out/` current.
