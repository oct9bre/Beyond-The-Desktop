# Branches and Merging

## What is it?

A **branch** is a name pointing to a commit. When you commit while on a branch, that pointer moves forward. The branch you are currently on is marked by **HEAD**.

**Merging** combines the work of one branch into another. Git creates a new commit with both histories as parents.

## Why does it exist?

You want to try an idea without risking the version that works. You could copy the folder, but then you have two repositories that drift apart. A branch keeps the experiment inside the same history, so you can compare, switch back, and merge only if the idea was good.

Branches also let different people work on different things without waiting for each other. The mechanism is the same whether one person or ten are involved.

## What problem does it solve?

Suppose a program runs correctly and you want to add a feature that might take several commits and might not work out. On a branch, you can commit intermediate states freely. If the idea fails, switch back to the stable branch and leave the experimental branch unmerged. Nothing was lost, and nothing unstable entered the main line.

## How does it work?

### Creating and switching

```bash
git switch -c add-summary
```

`switch` changes the current branch. `-c` creates it first. The branch name starts at the same commit as your current branch.

```bash
git switch main
```

This returns to `main`. Your working files change to match that branch's latest commit. `git status` tells you which branch you are on.

On older Git versions, `git checkout -b name` and `git checkout main` do the same jobs. You may see them in tutorials; both forms are valid.

### Committing on a branch

Make a change, then commit it normally:

```bash
git add summary.py
git commit -m "Add summary helper"
```

The new commit belongs to `add-summary` only. Switch to `main` and the file is not there. Switch back and it reappears. Git is not copying folders — it is restoring a different recorded state.

### Merging

```bash
git switch main
git merge add-summary
```

Git combines the two lines of work. If the branches changed different files, or different parts of the same file, the merge usually succeeds.

There are two outcomes. If `main` has not moved since the branch was created, Git simply moves `main` forward to the branch's commit. This is a **fast-forward** merge, and the graph stays a straight line because no merge commit was needed. If both branches have new commits, Git creates a **merge commit** with two parents, and the graph shows two lines joining. Both outcomes are normal; a straight line after a merge does not mean the merge failed. Use `git merge --no-ff` if you specifically want a merge commit recorded.

If both branches changed the same lines, Git pauses and reports a **conflict**. Open the file; you will see sections marked like this:

```
<<<<<<< HEAD
current version from main
=======
version from add-summary
>>>>>>> add-summary
```

Choose the correct result, remove the markers, then:

```bash
git add file.py
git commit -m "Resolve merge conflict in file.py"
```

A conflict is not a failure. It means Git could not decide which change you wanted, so it asks you to decide. That is safer than guessing.

## Practical examples

A complete small session:

```bash
git status                      # note which branch you are on
git switch -c try-formatting
# edit a file
git add report.py
git commit -m "Try a shorter report format"
git switch main                 # original file is back
git log --oneline --graph --all  # see both lines of history
git merge try-formatting        # bring the experiment in
```

`--graph` draws the branch structure with lines; `--all` includes commits from every branch. These flags turn a flat list into a map.

To produce a conflict deliberately, change the same line differently on two branches and try to merge. Resolving it once makes the concept much less intimidating than reading about it.

## Common mistakes and misconceptions

- **Switching with uncommitted changes.** Git may carry them with you or refuse to switch. Commit or restore them first so each branch has a clear state.
- **Thinking a branch copies files.** It creates a pointer. That is why switching is fast and why untracked files can appear on both branches.
- **Merging in the wrong direction.** `git switch main; git merge feature` puts the feature into `main`. Reversing the two changes the result. Check `git status` before merging.
- **Treating conflicts as disasters.** They are a request for a decision. Read both versions and choose deliberately.
- **Keeping branches alive forever.** A branch that has been merged can be deleted: `git branch -d try-formatting`. The commits remain in history.
- **Assuming long branch names are helpful.** Short names describing the idea are easier to read in `git log --oneline`.

## Further reading and official documentation

- [Pro Git: Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell) — the official chapter.
- [Pro Git: Basic Merge Conflicts](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging) — what conflict markers mean and how to resolve them.
- [Git reference: `git switch`](https://git-scm.com/docs/git-switch) — exact behaviour and flags.

## Small exploration tasks

1. In a scratch repository, create a branch, add a file, commit it, then switch back to `main`. Confirm the file is gone from the working directory, then switch forward and confirm it returns.
2. Run `git log --oneline --graph --all` before and after a merge. Describe how the shape changes.
3. Create a conflict on purpose in a single line, read the markers, resolve them, and commit. Write down what you decided and why.
4. Look up `git branch -d` in the [Git reference](https://git-scm.com/docs/git-branch). What is the difference between `-d` and `-D`? When might `-D` be appropriate?
