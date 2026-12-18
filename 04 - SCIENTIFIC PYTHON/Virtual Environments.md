# Virtual Environments

## Objective

Create an isolated folder of Python packages for one project, install packages into it, and know how to return to it later.

## Prerequisites

Python installed and verified in [Installing Python](../02%20-%20DEVELOPMENT%20ENVIRONMENT/Python%20Setup/Installing%20Python.md). You can run a `.py` file from a terminal.

## Why this exists

Two projects can need different versions of the same package. Installing everything into your system Python makes that impossible: an update for one project can break the other. A **virtual environment** is a self-contained folder with its own Python interpreter link and its own installed packages. Activating it makes your commands use that folder instead of the system installation.

Think of it as a separate toolbox per project. You still have one Python language; you have several sets of tools.

## What problem does it solve?

Imagine installing Hydro-Freq in one project and an older data-analysis tool in another. Without isolation, both try to install their own versions of NumPy and SciPy into the same place. With one environment per project, each keeps the versions it needs, and removing a project means deleting one folder.

## Setup

Decide on a project folder. The examples below assume you are in one. The environment folder will be named `.venv` — a common convention. The leading dot hides it in Unix file listings.

## Step-by-step instructions

### 1. Create the environment

```bash
# Windows (PowerShell)
py -m venv .venv

# macOS / Linux
python3 -m venv .venv
```

`-m venv` means "run the `venv` module from this Python installation". Using the same interpreter that creates the environment avoids ending up with an environment built from a different Python version.

The command creates `.venv/` containing a copy or link of the interpreter and an empty package directory.

### 2. Activate it

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# Windows Command Prompt
.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

Activation does not start Python. It runs a small script that changes your shell's `PATH` so that `python` and `pip` point into `.venv`. Your prompt usually shows `(.venv)` to confirm.

**On Windows PowerShell**, scripts may be blocked by the execution policy. If you see an error about running scripts, either use Command Prompt with the `.bat` file above, or read the [official `Set-ExecutionPolicy` documentation](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy) before changing the policy for your user. Do not disable it globally without understanding what it does.

### 3. Check that it worked

```bash
python --version
python -m pip --version
```

The path shown for `pip` should include `.venv`. After activation, use `python` rather than `python3` on macOS/Linux — the environment provides that name.

### 4. Install packages

```bash
python -m pip install numpy pandas matplotlib scipy
```

`python -m pip` runs pip through the active interpreter. That is more reliable than typing `pip` alone, because it guarantees the packages go into the environment you are using. `pip` downloads packages from PyPI and installs them; see the [official pip install guide](https://pip.pypa.io/en/stable/cli/pip_install/).

If you already have a list of packages, use:

```bash
python -m pip install -r requirements.txt
```

`-r` reads requirements from a file instead of from the command line.

### 5. Record what you installed

```bash
python -m pip freeze > requirements.txt
```

`pip freeze` prints installed package names and exact versions. The `>` symbol **redirects** that output into a file instead of the screen. Anyone with the file can recreate your environment with the `-r` command above. See `pip freeze` in the [official reference](https://pip.pypa.io/en/stable/cli/pip_freeze/).

### 6. Leave and return

```bash
deactivate
```

To return later, run the activation command for your system again. You do not recreate the environment each time.

## Explanation of important decisions

- **One environment per project.** It keeps dependencies independent and makes a project reproducible.
- **Pin exact versions in `requirements.txt`.** "It worked on my machine" becomes "install these versions".
- **Never commit `.venv`.** It contains interpreter files and installed packages — large, platform-specific, and regenerable. Add it to `.gitignore`:
  ```gitignore
  .venv/
  __pycache__/
  *.pyc
  ```
- **Select the interpreter in VS Code.** The editor needs to know about the environment. Open the Command Palette and run `Python: Select Interpreter`, then choose the one whose path includes `.venv`.

## Expected result

With the environment active, `python -m pip list` shows the packages you installed. `deactivate` returns you to the system Python. A `requirements.txt` file records exact versions.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `python` still points outside `.venv` | Activation may have failed. Check for `(.venv)` in the prompt and run the right activation command for your shell. |
| `pip: command not found` inside the environment | Use `python -m pip`, which does not depend on a separate `pip` command being on PATH. |
| PowerShell refuses to run `Activate.ps1` | Use Command Prompt with `activate.bat`, or read the execution policy documentation before changing settings. |
| Packages install but a script cannot import them | You probably ran the script with a different interpreter. Check which Python VS Code or the terminal is using. |
| VS Code does not see the packages | Select the `.venv` interpreter in VS Code and restart the terminal panel. |
| Environment is broken | Delete `.venv` and create it again from `requirements.txt`. Nothing in it is irreplaceable. |

## Independent challenge

Create a project folder with one small Python file that imports NumPy. Create `.venv`, activate it, install NumPy and Pandas, write `requirements.txt` with `pip freeze`, and run your file. Deactivate the environment and run the file again — it should now fail to import NumPy. Explain why. Add `.venv/` to a `.gitignore` file and commit only the source and requirements file.

## Further reading

- [Python: virtual environments](https://docs.python.org/3/library/venv.html) — the official module documentation.
- [Python Packaging Guide: installing packages](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/) — the current recommended workflow.
- [pip documentation](https://pip.pypa.io/en/stable/cli/pip_install/) — reference for installation options.
