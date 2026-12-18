# What Git Is

## What is it?

Git is a **version control system**: a program that records the history of a folder's contents. A folder whose history Git is tracking is a **repository**. Each recorded state is a **commit**.

A commit is a snapshot of the tracked files at one moment, together with a message, an author, a time, and a link to the previous commit. Links between commits form a history you can walk backwards and forwards through. Git is **distributed**: your local repository contains the full history, not just the latest files.

## Why does it exist?

Software changes constantly, and changes interact. Git exists so that you can:

- return to a version that worked;
- see exactly what changed between two versions;
- keep experimental work separate from stable work;
- combine changes from different places;
- share a project without emailing archives of files.

It is not primarily a backup service, though a remote copy helps with that. Its real purpose is making change understandable.

## What problem does it solve?

Without version control, people copy folders and rename files: `report.py`, `report_v2.py`, `report_final.py`, `report_final_fixed.py`. Nobody can say which is current, what changed, or why. Restoring an earlier good state means finding the right copy and hoping it was complete.

With Git there is one working folder and a history behind it. "Go back to yesterday's version" becomes a command, not an archaeological dig.

## How does it work?

### The three areas

Git tracks files in three places:

1. **Working directory** — the files you see and edit.
2. **Staging area** (or *index*) — a prepared set of changes for the next commit.
3. **Repository** — the stored history of commits.

The usual flow is: edit files → `git add` to stage chosen changes → `git commit` to store them as a snapshot. Staging is an extra step, but it gives you control: you can include one file and leave another for later.

### Commits and hashes

Each commit has an identifier — a long string of letters and numbers produced from its contents. Shortening it to the first seven characters, such as `a3f9c21`, is enough for everyday reference. Because the identifier is derived from the content, changing an old commit changes its identifier too. Git history is therefore difficult to alter silently.

### Branches and HEAD

A **branch** is a name pointing to a commit. The default branch is often `main`. **HEAD** is a pointer to the branch you are currently on. When you commit, the branch pointer moves forward.

This is lighter than it sounds: creating a branch does not copy files. It creates a new pointer. That is why branching is fast and why experimenting on a branch is cheap.

### Local and remote

A **remote** is another copy of the repository, usually on a service such as GitHub. `push` sends your commits to it; `pull` brings in commits from it. Neither is required to use Git. A repository with no remote is perfectly valid.

## Practical examples

This short sequence creates a repository and records one commit. Read it as a story, not a list to memorise:

```bash
git init                          # start tracking this folder
git status                        # see what Git notices
git add hello.py                  # put this file in the staging area
git commit -m "Add hello program" # store a snapshot with a message
git log --oneline                 # look at the history
```

`git init` creates a hidden `.git` folder containing the repository data. `git status` tells you what is untracked, modified, or staged. `git add` does not save a commit — it selects what the next commit will contain. `git commit` creates the snapshot. `git log --oneline` prints one commit per line with its short identifier and message.

After the commit, `git status` should report a clean working tree. That message means the tracked files match the latest commit.

## Common mistakes and misconceptions

- **"Git is GitHub."** Git is the program; GitHub is one service that hosts Git repositories. You can use Git with no account and no internet connection.
- **"Committing is the same as saving."** Saving changes a file on disk. Committing records a permanent point in history that you can return to.
- **"A commit stores only the changes."** Git stores a snapshot of the whole tracked tree, efficiently sharing unchanged files. Thinking of it as a snapshot explains why switching branches can change many files at once.
- **"Staging is pointless."** It lets you choose what belongs in a commit. A commit should contain one coherent idea, not everything that happens to be modified.
- **"Deleting `.git` just cleans up."** It removes the entire history. The working files remain, but every commit becomes unreachable.
- **"I must push after every commit."** No. Pushing is about sharing or off-site copies, not about commits being valid.

## Further reading and official documentation

- [Pro Git, Chapter 1: Getting Started](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) — the official book's conceptual introduction.
- [Pro Git, Chapter 2: Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository) — snapshots, staging, and commits in more depth.
- [Git reference documentation](https://git-scm.com/docs) — precise descriptions of every command.
- [GitHub: about Git](https://docs.github.com/en/get-started/using-git/about-git) — how GitHub describes the relationship between Git and GitHub.

## Small exploration tasks

1. In a scratch folder, run `git init`, then `ls -a` (Unix) or `dir -Force` (PowerShell) to see the hidden `.git` folder. Do not delete it yet.
2. Create a file, run `git status` before and after `git add`, and describe how the output changes. The difference is the staging area becoming visible.
3. Make two commits and run `git log --oneline`. Identify which commit is older. Then run `git show --stat` with the short identifier of one commit.
4. Write your own one-sentence definitions of *repository*, *commit*, and *staging area*, without looking at this guide.
