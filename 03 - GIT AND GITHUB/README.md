# Git and GitHub

This section starts once you have code worth keeping. Git records the history of a project so you can go back, compare versions, and experiment without losing your working state. GitHub is one place to store and share Git repositories — useful, but optional at first.

## What is here

| File | Purpose |
|---|---|
| [`Getting Set Up`](<./Documentation/Getting%20Set%20Up.md>) | Install Git, create and sign in to GitHub, and connect VS Code. Start here. |
| [`What Git Is`](<./Documentation/What Git Is.md>) | Repository, commit, staging area, branch, remote — the concepts behind the commands. |
| [`Everyday Commands`](<./Documentation/Everyday Commands.md>) | `init`, `status`, `add`, `commit`, `log`, `diff`, `clone` with each part explained. |
| [`Branches and Merging`](<./Documentation/Branches and Merging.md>) | Working on an idea separately and bringing it back. |
| [`Recovering from Mistakes`](<./Documentation/Recovering from Mistakes.md>) | A calm workflow for undoing changes without guessing. |
| [`GitHub Basics`](<./Documentation/GitHub Basics.md>) | Remote repositories, pushing, pull requests, and README files. |
| [`Official Resources`](<./Reading/Official Resources.md>) | A short, verified reading list with a suggested starting point. |
| [`Challenges`](<./Challenges/Challenges.md>) | Local-first tasks, with an optional publishing step. |
| [`Verification`](<./Challenges/Verification.md>) | Checks that tell you whether a challenge worked — checks, not walkthroughs. |

## Why this matters

A file named `analysis_final_v2_real.py` is a sign that a version control system is missing. Git replaces that pattern with a recorded history: you can see what changed, when, and why, and you can return to an earlier state without keeping copies everywhere.

The deeper benefit is freedom to experiment. With a commit as a safe point, you can try an idea, keep it if it works, and discard it if it does not. That fits the learning style of this environment: exploration without fear of irreversible damage.

## Prerequisites

- A few Python files you have written. You do not need a large project.
- A terminal you can use to run commands; see [`02 - DEVELOPMENT ENVIRONMENT`](<../02 - DEVELOPMENT ENVIRONMENT/>).
- Git installed and VS Code connected to GitHub — see [`Getting Set Up`](<./Documentation/Getting%20Set%20Up.md>) for Windows, macOS, and Linux.

No GitHub account is needed for most of this section. Publishing is clearly marked as optional.

## Local first, GitHub later

Git works entirely on your own computer. Everything in the core path — adding, committing, branching, inspecting history, recovering — uses local commands. GitHub enters only when you want a second copy elsewhere or want to share work. Learning Git locally first makes the remote parts much easier to understand, because `push` and `pull` then simply mean "copy commits between repositories".

## What comes next

With code organised in a repository, you are ready for [`04 - SCIENTIFIC PYTHON`](<../04 - SCIENTIFIC PYTHON/>). There, virtual environments are introduced when installing packages gives a concrete reason for them. The [Hydro-Freq repository](https://github.com/oct9bre/hydro-freq) can be inspected as a real example once you are comfortable reading a repository tree.
