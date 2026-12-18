# Python Examples

Three small programs. Each one uses only ideas from the [Basics](../Basics/) guides. The point is not to admire the code — it is to run it, predict it, and change it.

## Before you start

You do not need a configured editor or a project setup for these. A terminal and any Python 3 installation are enough. The full environment setup comes in section 02; this folder is deliberately simpler.

## How to run an example

Open a terminal in **this folder**. If you are not already there, move to it with `cd` ("change directory"):

```bash
# macOS / Linux
cd "path/to/01 - PYTHON/Examples"
ls                       # list files here — check that you see the .py files

# Windows (Command Prompt or PowerShell)
cd "path\to\01 - PYTHON\Examples"
dir                      # list files here
```

Then run one file:

```bash
# macOS / Linux
python3 01_variables_and_output.py

# Windows
py 01_variables_and_output.py
```

`python3` / `py` is the interpreter; the filename tells it which source file to read. Use the same pattern for the other two examples.

If you prefer, you can open the `.py` file in an editor and run it from there. The editor is just a text writer — Python still executes the saved file.

## Example 1 — `01_variables_and_output.py`

**What it shows:** variables, meaningful names, booleans from a comparison, and several values passed to `print`.

Run it and look at the output. Notice that `warning_active` is a `bool` produced by `water_level_m > threshold_m`, not a piece of text. The value is computed once and reused.

**Change it:** add a second gauge with its own level, and print a warning for each. Keep the threshold in one place so you can change it once.

## Example 2 — `02_guessing_game.py`

**What it shows:** `for` over a range, conditions, `break`, and a **flag** — a variable (`won`) that records whether something happened so a later line can check it.

The loop gives the player five attempts. `range(1, max_attempts + 1)` produces 1 through 5 because the end is excluded. When the guess is correct, `break` leaves the loop immediately. After the loop, `won` tells us which message to print.

**Try this:** type a letter instead of a number. `int("abc")` raises a `ValueError`. That is not a bug in the program — it is Python refusing to guess what you meant. Read [Reading Errors](../Basics/Reading%20Errors.md) and look up how `try`/`except` works in the official [errors tutorial](https://docs.python.org/3/tutorial/errors.html) if you want to handle it gracefully. Researching a new construct because your program needs it is exactly the habit this environment is building.

**Change it:** give the player a hint after two wrong guesses, or count how many attempts were used and report it.

## Example 3 — `03_word_frequency.py`

**What it shows:** strings, a dictionary used as a counter, and looping over `.items()`.

The sentence is lowered and its periods removed so that `Rain` and `rain` are counted together — a small example of cleaning data before analysis. The key line is:

```python
counts[word] = counts.get(word, 0) + 1
```

`.get(word, 0)` returns the current count, or `0` for a word not seen yet. This avoids a `KeyError` on the first occurrence.

**Change it:** remove the cleaning line and see what happens to the counts. Then add comma removal. Which words change, and why?

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| `command not found` / `'py' is not recognized` | Python is not installed, or the command name differs on your system. Try `python` as well as `python3`. |
| `can't open file ...` | You are in a different folder than the file. Use `ls` or `dir` to check. |
| Nothing changed after editing | You edited a different copy, or you did not save the file. |
| `ValueError: invalid literal for int()` | Example 2 received text where a number was expected. Type digits only. |

## Independent challenge

Write a fourth file that combines the three ideas: store a list of five rainfall readings, classify each with a function, count how many are high, and print a short report. Use only what the Basics guides cover. When it works, change one requirement — for example, report the maximum instead of the count — and notice how little of the program has to change.
