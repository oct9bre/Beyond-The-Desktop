# Starter Project: Rainfall Summary

## Objective

Build a small command-line tool that takes daily rainfall readings and prints a short summary. You start from a working file, understand it, then extend it yourself.

## Prerequisites

- Functions, lists, dictionaries, f-strings, and `for` loops from [`01 - PYTHON`](<../../01 - PYTHON/README.md>).
- Running a Python file from a terminal; see [`02 - DEVELOPMENT ENVIRONMENT`](<../../02 - DEVELOPMENT ENVIRONMENT/Python%20Setup/Installing%20Python.md>).
- Optional: basic Git, so you can commit each working version.

No third-party packages are needed for the starting version.

## Setup

Open a terminal in this folder and run:

```bash
python3 summary.py     # macOS / Linux
py summary.py          # Windows
```

The output should be:

```
Readings: 6
Total: 65 mm
Mean: 10.8 mm
Maximum: 23 mm
Days above 10 mm: 3
```

Predict the output before running it. If your prediction differs, find out why — that is the first exercise.

## Step 1: read the code

Follow the data from bottom to top:

1. `daily_mm` is a list of readings.
2. `report(daily_mm, threshold=10)` passes that list to the `report` function.
3. `report` calls `summarize(values, threshold)`, which returns a dictionary of statistics.
4. `report` builds a list of strings and joins them with newline characters.

Nothing is hidden. There is no library doing the arithmetic — the calculations are ordinary Python.

Two details worth understanding:

- `f"Mean: {stats['mean']:.1f} mm"` uses `:.1f` to show one digit after the decimal point. The underlying number is unchanged; only its display is shortened.
- `sum(1 for value in values if value > threshold)` counts matching values without building a temporary list. It is a compact version of a loop with an accumulator.

## Step 2: understand the `__main__` guard

The last block reads:

```python
if __name__ == "__main__":
    ...
```

When Python runs a file directly, it sets `__name__` to `"__main__"`. When another file imports the module, `__name__` is the module's name instead, so the block does not run.

This lets the same file be a **script** (run directly) and a **module** (imported for its functions). You will use this when writing tests in Step 4.

## Step 3: identify the weaknesses

This version works for the data in the file, but it has deliberate limits:

- The readings are hard-coded. There is no way to use your own file.
- The threshold is hard-coded in the call.
- An empty list raises `ZeroDivisionError` in `summarize` because `len(values)` is 0.
- There is no test, so a future edit could silently change the numbers.

Write these down. A clear list of limitations is a sign that you understand the program, not a sign that it is bad.

## Step 4: extend it — choose two

Do not do all of these. Pick two, in this order if you are unsure.

### A. Read a CSV file

Use the standard-library [`csv` module](https://docs.python.org/3/library/csv.html):

```python
import csv

with open("rain.csv", newline="") as handle:
    for row in csv.reader(handle):
        print(row)
```

`with` closes the file even if something fails. `newline=""` is the form recommended by the documentation. Decide your file format yourself — one value per line, or a header plus a `flow` column — and document it in the README.

### B. Accept command-line options

Use [`argparse`](https://docs.python.org/3/library/argparse.html):

```python
import argparse

parser = argparse.ArgumentParser(description="Summarise daily rainfall.")
parser.add_argument("file", help="CSV file containing the readings")
parser.add_argument("-t", "--threshold", type=float, default=10.0)
args = parser.parse_args()

print(args.file, args.threshold)
```

`type=float` converts the text from the command line into a number; `default=10.0` supplies a value when the option is omitted. Then pass `args.threshold` into your existing functions — no calculation needs to change.

### C. Handle an empty series

Check the length before dividing, and return a clear message instead of a traceback. Decide whether `summarize` should return `None`, raise an error with your own message, or let `report` handle it. Justify your choice in a comment.

### D. Write one test

Create `test_summary.py`:

```python
import unittest
from summary import summarize

class SummarizeTests(unittest.TestCase):
    def test_mean(self):
        result = summarize([2, 4], threshold=3)
        self.assertEqual(result["mean"], 3)

if __name__ == "__main__":
    unittest.main()
```

Run it with `python3 -m unittest test_summary` (module name, no `.py`). Importing `summary` does not print the hard-coded report because of the `__main__` guard — that is the point of the guard. See the [official `unittest` documentation](https://docs.python.org/3/library/unittest.html).

### E. Save the report to a file

Add an option that writes the report to a file instead of the screen. Keep one function responsible for the string and another for output — mixing the two makes testing harder.

## Explanation of important decisions

- **Functions first.** `summarize` computes; `report` formats. You can change the presentation without touching the arithmetic.
- **No third-party libraries.** The first version teaches the mechanism. Add Pandas later if it genuinely simplifies a project.
- **One working version at each step.** Commit after Step 1, then after each extension. If an edit goes wrong, you know which version to return to.
- **Limitations written down.** They become the to-do list, and they tell a reader what the tool is not for.

## Expected result

After two extensions, your tool should accept real input (a file or an option), produce the same correct summary for the original data, and handle at least one case the starting version failed.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `can't open file 'summary.py'` | You are in a different folder. Use `ls` or `dir`. |
| `ZeroDivisionError` | The readings list is empty. That is the known weakness in Step 3. |
| CSV values are strings | `csv.reader` returns text. Convert with `float()` before summing. |
| Importing `summary` prints the report | The call is outside the `__main__` guard. Move it inside. |
| Test cannot import `summary` | Run the test from the same folder as `summary.py`. |

## Definition of done

- You can describe what each function does without looking.
- The tool runs with your own input.
- At least one test or manual check confirms the numbers.
- `git status` is clean after a commit.
- The README states what the tool does not do.

## Independent challenge

Rewrite this project's README for **your** version using the [Project Template](../Her%20Projects/Project%20Template.md). Replace the example output with actual output from your program. Write the conventions you chose — units, file format, threshold default — and one limitation you are leaving in place.
