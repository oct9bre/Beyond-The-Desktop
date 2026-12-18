# Verification

Checks, not walkthroughs. Each item tells you what a correct result looks like so you can decide whether a challenge worked. If a check fails, read the relevant guide and investigate — do not guess at commands.

## Challenge 1 — A first repository

- `git status` reports a clean working tree after the commit.
- `git log --oneline` prints exactly one line.
- `.git` exists in the folder (use `ls -a` on macOS/Linux or `dir -Force` in PowerShell).
- You can say what `git add` did that `git save` could not.

## Challenge 2 — Read the history

- `git log --oneline` prints three lines with your messages.
- `git show --stat` for the oldest commit lists only the first file.
- `git diff` after an unstaged edit shows `+` and `-` lines.
- After staging that edit, plain `git diff` shows nothing and `git diff --staged` shows it.

## Challenge 3 — Experiment on a branch

- `git branch --show-current` names your experimental branch while you are on it.
- After switching back, the file added on the branch is absent from the working directory.
- `git log --oneline --graph --all` includes the branch's commit. It may be a straight line (a fast-forward merge) or two lines joining (a merge commit) — either is correct.
- `git status` is clean at the end.

## Challenge 4 — Recover from two mistakes

- After Part A, the file's content matches the last commit and `git status` is clean.
- After Part B, `git log --oneline` has two more lines than before: the original commit and its revert.
- The line you changed is back to its earlier value.
- You did not use `git reset --hard`.

## Challenge 5 — Inspect a real repository

- A `hydro-freq` folder exists locally and contains `README.md`, `LICENSE`, `docs/`, `src/`, and `tests/`.
- `git status` reports a clean working tree — cloning did not change tracked files.
- `git log --oneline -5` shows five recent commits from the project.
- You can name one folder and say what you think it contains.

## Challenge 6 — Publish to GitHub (optional)

- The repository page on GitHub shows your files and the same commit messages as `git log --oneline`.
- `git remote -v` lists `origin` with your repository address.
- After a local commit and `git push`, `git status` is clean and the new commit appears on GitHub.
- No credential, token, or private data appears in any committed file.

## What to do when a check fails

- **Wrong folder:** run `pwd` or `Get-Location`. Most Git failures are location failures.
- **Unexpected files in a commit:** read `git diff --staged` before committing next time; undo the staging with `git restore --staged file.py`.
- **History looks wrong:** read `git log --oneline --graph --all`. It shows all branches, not just the current one.
- **Remote commands fail:** check `git remote -v` and your authentication setup in the [GitHub documentation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github).

A failed check is information, not a verdict. Write down the exact command, the exact message, and what you expected; that is usually enough to find the cause.
