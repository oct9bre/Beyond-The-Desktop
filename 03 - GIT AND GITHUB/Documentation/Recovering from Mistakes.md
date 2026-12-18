# Recovering from Mistakes

## What is it?

Git keeps a history, so most mistakes are reversible. This guide describes a **workflow for deciding what to undo**, rather than a list of commands to try in hope.

The tools are:

- `git status` — what changed, what is staged, where you are;
- `git diff` — the exact changes;
- `git log` — which commits exist;
- `git restore` — discard uncommitted changes;
- `git restore --staged` — unstage a file without changing it;
- `git revert` — create a new commit that cancels an earlier commit.

## Why does it exist?

An editor's undo stack disappears when you close the file. Git's history does not. Knowing how to use it means you can experiment freely instead of keeping a careful list of things not to touch.

The important shift is from "I broke it" to "which change exactly caused the problem?" `status` and `diff` answer that question.

## What problem does it solve?

You edited a working file and the result is worse. Or you committed something you did not mean to. Or a change was published and needs to be undone without rewriting shared history. Each case needs a different action, and choosing the wrong one can destroy work.

## How does it work?

### Step 1: stop and look

```bash
git status
git diff
git log --oneline -5
```

`-5` limits `git log` to the five most recent commits. Do not change anything until you can say what happened. Most "disasters" are one modified file or one unwanted commit.

### Step 2: identify which area is affected

[What Git Is](<./What%20Git%20Is.md>) describes the three areas. Locate the problem:

- **Working directory only** — you edited a file but have not staged it.
- **Staging area** — you ran `git add`, but no commit exists yet.
- **Committed** — the change is in history.

### Step 3: choose the smallest fix

**Discard an unstaged edit:**

```bash
git restore file.py
```

The file returns to its state in the latest commit. This cannot be undone by Git, so check `git diff` first.

**Unstage a file but keep the edit:**

```bash
git restore --staged file.py
```

The change moves back to the working directory. Nothing is lost.

**Undo a commit that has been shared:**

```bash
git revert a3f9c21
```

This creates a **new** commit whose effect cancels the old one. History stays intact, which is why `revert` is the safe choice for a remote repository. Git opens a message editor; save and close it, or pass `-m "Revert ..."`.

**Look at an older version without changing anything:**

```bash
git show a3f9c21:file.py
```

That prints the file as it was in that commit. You can read it and copy the part you need.

### A note about `git reset`

`git reset` can move the branch pointer backwards, and `git reset --hard` also discards working files. These commands are powerful and easy to misuse, especially with a remote. They are not needed for the cases above. Learn `restore` and `revert` first; come back to `reset` through the [official documentation](https://git-scm.com/docs/git-reset) when you have a specific reason.

## Practical examples

**Scenario A:** you changed a working file and the program now fails. `git diff` shows five lines. You decide the change was wrong:

```bash
git restore broken.py
```

The file returns to the last committed state. The five lines are gone, so read the diff before running this.

**Scenario B:** you staged a file too early and want to add another edit first:

```bash
git restore --staged report.py
# make the extra edit
git add report.py
git commit -m "Add report with corrected headings"
```

Nothing was thrown away; the staging area was simply reset.

**Scenario C:** a commit introduced a wrong constant and you already pushed it:

```bash
git log --oneline -5       # find the identifier
git revert 7b2e1a4         # creates a new commit undoing it
git push                   # optional; share the correction
```

The bad commit remains in history, with a correction after it. That is deliberate and readable.

## Common mistakes and misconceptions

- **Using `git restore` without reading the diff.** It discards changes permanently.
- **Using `revert` when the change was never committed.** Uncommitted changes need `restore`, not `revert`.
- **Rewriting shared history.** Replacing published commits forces everyone else to reconcile. `revert` avoids this.
- **Panicking at a long `git status` message.** Read the first few lines. Git usually tells you exactly what state you are in and suggests a command.
- **Assuming Git can recover discarded uncommitted work.** Once `restore` removes it, it is gone. Commit early enough that there is always something to return to.
- **Treating `git reset --hard` as a general undo button.** It removes uncommitted work without asking.

## Further reading and official documentation

- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) — the official chapter on restoring, resetting, and reverting.
- [Git reference: `git restore`](https://git-scm.com/docs/git-restore) and [`git revert`](https://git-scm.com/docs/git-revert).
- [Git reference: `git reflog`](https://git-scm.com/docs/git-reflog) — a record of where HEAD has been; a useful safety net once you are comfortable with the basics.

## Small exploration tasks

1. In a scratch repository, edit a file, run `git diff`, then `git restore` it. Write down what you observed before and after.
2. Stage a file, then use `git restore --staged` and explain the difference between that and `git restore`.
3. Make a commit that changes one line, then `git revert` it. Run `git log --oneline` and count the commits. Why are there two new lines rather than one?
4. Read the `git reset` documentation and find the exact sentence describing `--hard`. In your own words, why is it different from `restore`?
