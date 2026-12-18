# Project Ideas

Each idea gives a goal and constraints, not a solution. Pick one, then change a requirement until it fits something you actually care about. "Beginner" ideas use mainly the standard library; "intermediate" ones use Pandas, NumPy, or Matplotlib.

## 1. Notes search tool — beginner

**Goal:** given a folder of Markdown notes, print the files and lines containing a keyword.

**Constraints:** use `pathlib` to walk the folder; case-insensitive matching; print the filename and line number. No external search library.

**Extension:** support several keywords and require all of them to match.

## 2. Folder inventory — beginner

**Goal:** report how many files of each type are in a folder, their total size, and the largest file.

**Constraints:** no manual recursion — use `pathlib.Path.rglob`; group by file extension; handle empty folders.

**Extension:** write the report to a CSV file.

## 3. Unit-aware calculator — beginner

**Goal:** a CLI that converts between common engineering units (m/ft, mm/in, °C/°F, m³/s/ft³/s).

**Constraints:** one function per conversion; `argparse` for input; print results with units; reject unknown units with a short message.

**Extension:** read conversions from a small JSON config file so adding a unit needs no code change.

## 4. Safe file renaming helper — beginner

**Goal:** rename files matching a pattern after showing exactly what would change.

**Constraints:** a **dry-run mode is the default**; a flag is required to actually rename; never overwrite an existing file.

**Extension:** keep an undo log so the last batch can be reversed.

## 5. Terminal flashcards — beginner

**Goal:** ask questions from a small file, accept answers, keep score, and show a summary.

**Constraints:** use `random` for order; store questions and answers in a simple format you define; handle an empty question set.

**Extension:** repeat questions answered incorrectly at the end.

## 6. Markdown link checker — beginner

**Goal:** find links in your own Markdown files that point to files which do not exist.

**Constraints:** read only local paths; skip `http` links; report the file and the broken target; ignore anchors after `#`.

**Extension:** also check external links with a time limit, and report which ones fail. Be careful: this sends requests to those sites.

## 7. CSV rainfall explorer — intermediate

**Goal:** load daily rainfall from a CSV, print monthly totals, and plot the series.

**Constraints:** Pandas for loading and grouping; Matplotlib for the plot; handle missing values explicitly rather than silently.

**Extension:** compare two years on the same axes with a legend.

## 8. Budget or hours tracker — intermediate

**Goal:** record entries with a date, category, and amount; print totals by category and month.

**Constraints:** CSV storage written with the `csv` module; no database; validate input before saving.

**Extension:** plot a monthly total over time with Matplotlib.

## 9. Log summariser — intermediate

**Goal:** read a text log, count messages by level (INFO, WARNING, ERROR), and show the most recent errors.

**Constraints:** define the expected log line format yourself; ignore lines that do not match but count them; print a short report.

**Extension:** alert when errors exceed a threshold in a time window.

## 10. "Explain" command, Hydro-Freq inspired — intermediate

**Goal:** a `explain <term>` command that prints a plain-language definition from a small dictionary of terms you write.

**Constraints:** support aliases (several names for one term); suggest a close term when one is unknown; print a clean "not found" message instead of a traceback.

**Extension:** add `--list` to show all terms. This idea is **inspired by** the `explain` command in Hydro-Freq — write your own implementation, not a copy of its code.

## How to choose

Pick the idea where you can name a reason to use the result. Then write the "must do / nice to have / out of scope" lists from [Choosing a Project](<./Choosing%20a%20Project.md>) before opening an editor.
