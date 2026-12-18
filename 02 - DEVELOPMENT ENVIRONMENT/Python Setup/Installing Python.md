# Installing Python

## Objective

Have a working Python 3 installation that you can start from a terminal and use to run a `.py` file.

## Prerequisites

You know what a `.py` file is and have written at least one small program. Read [How Python Runs Code](<../../01 - PYTHON/Basics/How Python Runs Code.md>) first if not.

## What an interpreter is, briefly

Python source code is text. An **interpreter** is the program that reads that text and carries out the instructions. Installing Python means installing an interpreter, a standard library, and the `pip` tool that installs additional packages.

You can have more than one interpreter on a computer. That is normal. What matters is knowing which one a command starts, because a program written for Python 3 will not run under Python 2.

## Setup: check what already exists

Open a terminal and type one command, then press Enter:

```bash
# Windows (PowerShell)
py --version
python --version

# macOS / Linux
python3 --version
```

`--version` is a **flag**: an extra instruction that asks the command to report its version instead of doing its usual work. A result such as `Python 3.13.2` means Python is already installed. A message such as `command not found` or `'py' is not recognized` means either that Python is missing or that it is installed somewhere your terminal does not look.

If you get a version beginning with `2`, use `python3` (macOS/Linux) or `py -3` (Windows) — `py -3` asks the Windows launcher specifically for Python 3.

## Step-by-step instructions

### Windows

1. Open the [Python downloads for Windows](https://www.python.org/downloads/windows/) page and choose the latest Python 3 installer.
2. Run the installer. **Tick "Add python.exe to PATH"** before clicking Install Now. This is the step that lets you type `py` or `python` in any terminal.
3. Open a new terminal (an old one will not notice the change) and run `py --version`.

Windows has a small helper called the **Python launcher**, invoked as `py`. It finds installed Python versions for you. `py -3` selects Python 3 explicitly.

### macOS

1. Use the [Python downloads for macOS](https://www.python.org/downloads/macos/) installer, or install with [Homebrew](https://brew.sh/) by running `brew install python`.
2. Open a new terminal and run `python3 --version`.

macOS ships with a system Python intended for the operating system, not for your work. Installing your own copy avoids conflicts. If macOS asks you to install developer tools when you run Python, use one of the two options above rather than relying on the system copy.

### Linux

Python 3 is often already installed on Linux distributions. Check with `python3 --version`. If it is missing, use your distribution's package manager. For example, on Debian or Ubuntu:

```bash
sudo apt update
sudo apt install python3 python3-pip
```

On Fedora use `sudo dnf install python3 python3-pip`; on Arch use `sudo pacman -S python python-pip`. Then run `python3 --version` again.

`sudo` runs a command with administrator rights. It is needed to install software for all users. Type your account password when asked — the terminal will not show the characters as you type, which is normal.

## Explanation of important decisions

### Why `python3` and not `python`?

On many Unix systems `python` historically referred to Python 2, while `python3` refers to Python 3. Using the explicit name avoids running the wrong interpreter. On Windows the `py` launcher handles this distinction for you.

### What PATH means

When you type a command, the operating system searches a list of folders for a program with that name. That list is an environment variable called `PATH`. "Add python.exe to PATH" adds the folder containing Python to that list. Without it you would have to type the full path to the program every time.

### Why a new terminal?

A terminal reads its environment when it starts. After installing Python or changing PATH, open a fresh terminal so it picks up the change.

### Why not install several versions yet?

Different projects sometimes need different Python versions. That becomes relevant when you install packages — see `04 - SCIENTIFIC PYTHON`, where virtual environments are introduced. Right now one current Python 3 installation is enough.

## Expected result

You should be able to run:

```bash
# Windows
py --version

# macOS / Linux
python3 --version
```

and see a Python 3 version number. Then test that it actually runs code:

```bash
# Windows
py -c "print('Python works')"

# macOS / Linux
python3 -c "print('Python works')"
```

`-c` means "run the following code string instead of a file". The output should be `Python works`.

Finally, open a terminal in the folder containing one of your `.py` files and run it:

```bash
py hello.py          # Windows
python3 hello.py     # macOS / Linux
```

## Troubleshooting

| Symptom | What to check |
|---|---|
| `command not found` / `'py' is not recognized` | Python may not be installed, or PATH was not updated. Restart the terminal and try again. |
| `python --version` shows Python 2 | Use `python3` on macOS/Linux or `py -3` on Windows. |
| Installer says Python is already installed | Fine. Check the version; if it is Python 3, you are done. |
| Windows: `python` opens the Microsoft Store | Use `py`, or enable the app execution alias setting described in the [official Windows setup guide](https://docs.python.org/3/using/windows.html). |
| File not found when running a script | You are in a different folder. Use `ls` (macOS/Linux) or `dir` (Windows) to see where you are, then `cd` into the right folder. |
| macOS asks to install developer tools | Use the python.org installer or Homebrew instead of the system Python. |

## Independent challenge

Install Python if needed, then run all three examples from [`01 - PYTHON/Examples`](<../../01 - PYTHON/Examples/>) from a terminal — not from an editor. After each run, change one number in the file and run it again. Write down the exact command you used and the output you got.

## Further reading

- [Python: using Python on Windows and Unix](https://docs.python.org/3/using/index.html) — official platform-specific setup details.
- [Python downloads](https://www.python.org/downloads/) — installers for all supported platforms.
- [Pro Git: installing Git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git) — the same "check the version first" habit applies to Git in the next section.
