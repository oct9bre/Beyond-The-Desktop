# Python Packages

Two questions, kept separate because they get confused:

1. **How do I install one?** — six commands, below.
2. **Which ones should I install?** — almost none, yet.

## What a package is

Python arrives with a standard library: `os`, `json`, `csv`, `pathlib`, `math`,
`random`. You do not install those — they are already on your machine.

Everything else is a **package**: code someone else wrote and published to a
public index, which you download. `pip` is the program that does the
downloading.

## The six commands

| Command | What it does |
|---|---|
| `python3 -m pip install numpy` | download and install a package |
| `python3 -m pip list` | show what is installed here |
| `python3 -m pip show numpy` | version, location, what it depends on |
| `python3 -m pip uninstall numpy` | remove it |
| `python3 -m pip freeze > requirements.txt` | write your package list to a file |
| `python3 -m pip install -r requirements.txt` | install everything in that file |

**Why `python3 -m pip` and not just `pip`:** it installs into the Python you
actually named, not into whichever `pip` happens to be first on your PATH. On a
machine with two Pythons, plain `pip` can install into the wrong one, and then
`import numpy` fails in a way that makes no sense. On Windows, `python3` is
usually just `python`.

## The three errors you will meet

**`pip: command not found`** — pip is not on your PATH. Use `python3 -m pip`;
it works wherever Python works.

**`error: externally-managed-environment`** — the system Python is refusing to
be modified. This is a guard rail, not a bug. Make a virtual environment
instead of forcing it.

**`ModuleNotFoundError: No module named 'numpy'`** — the package is installed,
but not in the environment you are running. Nearly always a virtual environment
you forgot to activate.

## A virtual environment in three lines

```bash
python3 -m venv .venv          # create a folder called .venv
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows
```

While it is active, `python3 -m pip install ...` installs into `.venv` only.
`deactivate` leaves. Deleting the folder removes everything you installed for
that project.

One project, one environment. Full walkthrough, including what activation
actually changes:
[`Virtual Environments`](<../../04 - SCIENTIFIC PYTHON/Virtual Environments.md>).

## The four packages you will meet

Do not install these now. Install one when a problem needs it.

| Package | What it is for | What it is not |
|---|---|---|
| `numpy` | arrays of numbers, and maths applied to all of them at once | a spreadsheet |
| `pandas` | tables with named columns; reading and writing CSV, Excel, SQL | a database |
| `matplotlib` | drawing charts | a chart generator — you still choose what to draw |
| `scipy` | statistics, optimisation, interpolation, equation solving | a substitute for understanding the method |

Each has its own folder in
[`04 - SCIENTIFIC PYTHON`](<../../04 - SCIENTIFIC PYTHON/>), in that order.

Before any of them, do the file and CSV chapters of
[Python by Example](<../../08 - A REAL NOTEBOOK/3 - The book behind the basics.md>).
Those four packages do by default what you will first do by hand — and doing it
by hand is how you learn to notice when the automatic version is wrong.

## The rule

**Do not install a package until something you are writing needs it.**

A package installed "to have it ready" is a package you have not learned,
sitting in a list you cannot explain. The list grows, the understanding does
not, and a year later you cannot tell which of the forty your project actually
uses.

The one exception: a tutorial tells you to install something. Do it — inside a
virtual environment made for that tutorial, and delete the environment when you
are done with it.
