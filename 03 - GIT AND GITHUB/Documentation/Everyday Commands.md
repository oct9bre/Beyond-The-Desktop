# Everyday Git Commands

## Objective

Track a small folder of files with Git and make a few commits you can inspect.

## Prerequisites

Git installed — check with `git --version`. If it is missing, follow the [official installation guide](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git). You should also understand [What Git Is](<./What Git Is.md>), especially the working directory, staging area, and repository.

## Setup: tell Git who you are

Git records an author on every commit. Set your name and email once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

`--global` stores the setting for your user account, so you only do this once. Use an email address you are comfortable seeing in commit history. If you plan to publish to GitHub, use the address associated with that account — see [GitHub Basics](<./GitHub%20Basics.md>).

Check the settings with `git config --list`.

## Step-by-step instructions

### 1. Start a repository

Move into a folder containing a small Python file and run:

```bash
git init
```

Git reports that it initialised an empty repository. Nothing else changes visually; the hidden `.git` folder now holds the history.

If you see `fatal: not a git repository`, you are in the wrong folder. Use `pwd` or `Get-Location` to check.

### 2. See what Git notices

```bash
git status
```

Untracked files are listed. **Untracked** means Git sees the file but has never been told to record it. Git does not automatically commit everything in a folder.

### 3. Stage a file

```bash
git add hello.py
```

Now `git status` shows the file under "Changes to be committed". `git add` updates the staging area: it prepares a snapshot but does not record it yet.

To stage everything, `git add .` works, but use it deliberately. It also stages files you may have meant to leave out. There is no hurry — staging a single file is clearer.

### 4. Commit

```bash
git commit -m "Add first hello program"
```

`-m` supplies the commit message on the command line. Without it, Git opens a text editor for the message. A good message says what the commit does: "Add rainfall summary function", not "stuff" or "fix".

### 5. Inspect the history

```bash
git log --oneline
```

Each line shows a short commit identifier and its message. `--oneline` is a flag that shortens the default, much longer output.

```bash
git show --stat
```

This shows the most recent commit's message and a summary of files changed. Add a short identifier to inspect an older commit: `git show a3f9c21`.

### 6. See changes you have not committed

Edit `hello.py` without staging it, then:

```bash
git diff
```

The output shows added lines prefixed with `+` and removed lines prefixed with `-`. This is how you check what you are about to commit. After `git add`, `git diff` shows nothing for that file — use `git diff --staged` to see the staged version.

### 7. Work with an existing repository

To make a local copy of a repository hosted elsewhere:

```bash
git clone https://github.com/oct9bre/hydro-freq.git
```

`git clone` creates a new folder, initialises a repository inside it, and downloads the full history. It needs no account for a public repository. The [Hydro-Freq repository](https://github.com/oct9bre/hydro-freq) is a useful one to inspect — you do not need to run the tool to learn from its structure.

If you later add a remote to a local repository, the two commands for exchanging commits are:

```bash
git pull    # bring in commits from the remote
git push    # send your commits to the remote
```

Both are optional until you have a remote. See [GitHub Basics](<./GitHub%20Basics.md>).

## Explanation of important decisions

- **Stage then commit.** The extra step lets you build a coherent snapshot. A commit containing one idea is far easier to understand later than one containing ten unrelated edits.
- **Check `status` often.** It answers "where am I and what has changed?" before you act. Experienced Git users run it constantly.
- **Use `diff` before committing.** It catches accidental changes, such as a trailing edit in a file you did not mean to touch.
- **Read `log` to understand history.** Commit messages are notes to your future self. Writing them well is part of the work.

## Expected result

After the steps above, `git status` reports a clean working tree and `git log --oneline` shows your commit. You can edit a file, see the edit in `git diff`, stage it, commit it, and see a second line in the log.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `fatal: not a git repository` | You are outside a repository. `cd` into the folder where you ran `git init`. |
| `Author identity unknown` | Run the two `git config` commands from Setup. |
| `nothing to commit` | Your changes are not staged, or there are no changes. Run `git status`. |
| `git diff` shows nothing | The changes are already staged; use `git diff --staged`. |
| A file you expected is missing from the commit | It was not staged. Add it and make another commit, or amend the last one once you understand how. |
| Windows shows PowerShell errors about `&&` | Run commands one at a time instead of chaining them. |

## Independent challenge

Create a small folder with two Python files. Make three commits: one for each file, then one that changes a line in the first file. Between commits, run `git status` and `git diff`. Finish by using `git log --oneline` and `git show --stat` to explain what each commit contains. Write your explanation in your own words.

## Further reading

- [Pro Git: Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository) — the official chapter covering these commands.
- [Git reference](https://git-scm.com/docs) — exact behaviour of each command and flag.
