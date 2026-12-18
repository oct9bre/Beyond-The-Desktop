# Setting Up VS Code

## Objective

Have an editor that can open a project folder, show Python files, and run them with the Python interpreter you installed.

## Prerequisites

Python 3 installed and verified as in [Installing Python](../Python%20Setup/Installing%20Python.md). A small `.py` file to run — any of the [examples](<../../01 - PYTHON/Examples/>) will do.

## What an editor is, and why it is separate

An **editor** writes and displays text. An **interpreter** executes that text. VS Code does not run Python by itself; it asks an interpreter to do so and shows the results. Keeping those roles separate explains most setup problems: installing an extension does not install Python, and having Python does not tell the editor which copy to use.

## Setup

Install VS Code from [code.visualstudio.com](https://code.visualstudio.com/). The site detects your operating system; otherwise choose the version for Windows, macOS, or Linux. Open the installed application.

## Step-by-step instructions

### 1. Open a folder, not a single file

Use **File → Open Folder…** and select `01 - PYTHON` from this learning environment (or a folder of your own).

A folder is the unit of work. When VS Code opens a folder, the Explorer shows all its files, searches cover the whole folder, and terminal commands start there. Opening a single file works, but you lose that context.

### 2. Find the three main areas

- **Explorer** (left): the files and folders in the open folder.
- **Editor** (centre): where you type.
- **Integrated terminal** (bottom): a terminal inside the window, opened with Ctrl+` (backtick). It starts in the open folder, which saves you from typing `cd` every time.

You can hide and show side areas from the View menu. A clean window is easier to think in than one full of panels.

### 3. Create and save a file

In the Explorer, create a file named `hello.py` and type:

```python
print("Hello from VS Code")
```

Save it with Ctrl+S (Cmd+S on macOS). Python reads the saved file on disk, not the unsaved buffer in the editor — an unsaved change is invisible to the interpreter.

### 4. Install the Python extension

Open the Extensions view with Ctrl+Shift+X (Cmd+Shift+X on macOS), search for `Python`, and install the extension published by **Microsoft**. An **extension** is an add-on that teaches the editor about a language: syntax colours, completions, and how to start Python. Check the publisher before installing; names are not unique.

The Python extension also brings Pylance, which provides code completions and information about functions as you hover over them.

### 5. Select the interpreter

Press Ctrl+Shift+P (Cmd+Shift+P) to open the **Command Palette**, type `Python: Select Interpreter`, and choose the Python 3 installation you verified earlier.

If several appear, pick the one matching the version from `py --version` or `python3 --version`. This step answers the question "which Python should VS Code run?" If you skip it, the editor guesses — sometimes correctly, sometimes not.

### 6. Run the file

Use the Run button in the top-right corner, or **Run → Run Without Debugging**. The output appears in the integrated terminal. You can also run the same file by typing the command yourself there:

```bash
py hello.py          # Windows
python3 hello.py     # macOS / Linux
```

All three routes call the same interpreter. The button is a convenience; the command shows you what is actually happening. When something fails, prefer the command — its output is easier to read and share.

## Explanation of important decisions

- **Folder over file:** most real programs consist of several files that refer to each other. Working from a folder matches that reality from the start.
- **Explicit interpreter:** Python installations are not interchangeable. Choosing one removes ambiguity.
- **One essential extension:** the Python extension provides the link between editor and interpreter. Other extensions can wait until you need them.
- **Terminal inside the editor:** it is the same shell as a standalone terminal, just opened in your project folder. Nothing is hidden or special about it.

## Expected result

Running `hello.py` prints `Hello from VS Code` in the integrated terminal. The Explorer shows the files in the open folder, and the status bar shows the selected Python version.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Run button does nothing | The Python extension may not be installed, or no interpreter is selected. |
| Terminal says `command not found` | The interpreter command differs on your system; see [Installing Python](../Python%20Setup/Installing%20Python.md). |
| Old output after editing | Save the file, then run again. |
| Terminal opens in the wrong folder | Check the prompt and use `cd` to move into the project folder. |
| Interpreter list is empty | Python is not installed, or VS Code was opened before installation. Restart VS Code. |
| Red squiggles under valid code | Check which interpreter is selected; Pylance uses it to understand your code. |

## Independent challenge

Open the [`01 - PYTHON/Examples`](<../../01 - PYTHON/Examples/>) folder in VS Code. Run all three files using the Run button, then run one of them again by typing the command in the integrated terminal. Change one line in `01_variables_and_output.py`, save, and run it both ways. Write down which approach made it easier to see what happened.

## If you prefer another editor

The ideas here transfer: an editor writes files, an interpreter runs them, extensions add language support, and a terminal gives direct access. PyCharm, Neovim, Sublime Text, and others implement the same roles differently. The official [VS Code Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial) is written for this editor, but its concepts — selecting an interpreter, running a file, debugging — are not VS Code-specific.
