# Git Challenges

Local-first tasks: none of these needs a GitHub account or an internet connection. The optional final challenge adds publishing once the local ideas are clear.

**Working rules**

- Use a scratch folder you do not mind experimenting in.
- Run `git status` before and after each step. It is your map.
- Write commit messages that say what changed and why.
- No answers are provided here. Use the [Verification](<./Verification.md>) page to check whether a task worked, and the [official resources](../Reading/Official%20Resources.md) when you need to research a command.

## Challenge 1 — A first repository

**Objective.** Create a folder with one Python file, start tracking it with Git, and make one commit.

**Constraints**

- Configure your Git name and email first.
- The file must be staged before it is committed.
- After committing, `git status` should report a clean working tree.

**Questions to answer in your notes**

- What did `git init` create, and where?
- What changed between the `git status` before `git add` and the one after?
- Why is a commit message part of the history?

**Done when** you can explain the difference between saving the file, staging it, and committing it.

## Challenge 2 — Read the history

**Objective.** Build a repository with three commits and use Git to inspect what each one did.

**Constraints**

- Each commit should contain one coherent change: add a file, add a second file, change a line in the first.
- Use `git log --oneline`, `git show --stat`, and `git diff` at least once.
- Do not use `git add .` without checking `git status` first.

**Questions to answer in your notes**

- Which commit is oldest, and how can you tell?
- What does `git diff` show before staging, and what does it show after?
- If a friend cloned this repository, what would they see?

**Done when** you can point to a commit identifier and say exactly what that commit changed.

## Challenge 3 — Experiment on a branch

**Objective.** Make a change on a separate branch, switch back to see the original state, then merge the change.

**Constraints**

- Create the branch from a clean working tree.
- Commit at least once on the branch.
- Use `git log --oneline --graph --all` before and after the merge.

**Questions to answer in your notes**

- Where did the new commit go — onto which branch?
- What happened to the files when you switched branches?
- What would you do if the experiment turned out badly?

**Done when** the merge is complete and the graph contains the branch's commit — either as a straight line (a fast-forward) or as two lines joining (a merge commit).

## Challenge 4 — Recover from two mistakes

**Objective.** Practise two different undo situations in a scratch repository.

**Part A:** edit a tracked file without staging, decide the edit was wrong, and restore it.

**Part B:** make a commit that changes one line, then create a new commit that cancels it without removing the original from history.

**Constraints**

- Run `git diff` or `git log` before each fix — never undo blindly.
- Do not use `git reset --hard`.
- Write down which command you chose and why it fits that situation.

**Questions to answer in your notes**

- Why does Part A use a different command from Part B?
- What remains in `git log` after Part B?

**Done when** the files are correct and you can explain why the two situations needed different tools.

## Challenge 5 — Inspect a real repository

**Objective.** Clone a public repository and study its structure without changing it.

Use the [Hydro-Freq repository](https://github.com/oct9bre/hydro-freq) — a real Python package and CLI for flood-frequency analysis of an Annual Maximum Series:

```bash
git clone https://github.com/oct9bre/hydro-freq.git
cd hydro-freq
```

**Constraints**

- Do not install or run the tool. The goal is to read, not to use it yet.
- Use `ls` / `dir`, `git log --oneline -5`, and `git status`.
- Find the README, the licence, the docs folder, and the source folder.

**Questions to answer in your notes**

- How is the source code organised into folders?
- What can you learn about the project's development from the recent commit messages?
- Why might a real tool keep documentation and tests in the same repository as the code?

**Done when** you can describe the repository's layout in a few sentences, without having read the whole project.

## Challenge 6 — Publish to GitHub (optional)

**Objective.** Put one of your local repositories on GitHub.

**Prerequisites:** a GitHub account, and authentication set up as described in [GitHub Basics](../Documentation/GitHub%20Basics.md).

**Constraints**

- Create the remote repository empty — no initial README or licence file — so the first push has nothing to conflict with.
- Check the visibility setting before creating it.
- Never push credentials or private data.

**Questions to answer in your notes**

- What does `-u` do in `git push -u origin main`?
- After pushing, what does `git status` say?
- If you edit a file locally, which two commands make the change appear on GitHub?

**Done when** your files and commit history are visible on GitHub, and you can explain the difference between a commit and a push.

## If you get stuck

1. Run `git status` and describe the state in one sentence.
2. Read the matching guide: [What Git Is](../Documentation/What%20Git%20Is.md), [Everyday Commands](../Documentation/Everyday%20Commands.md), or [Recovering from Mistakes](../Documentation/Recovering%20from%20Mistakes.md).
3. Search the [Git reference](https://git-scm.com/docs) for the exact command.
4. Ask with the exact command you ran, the exact output, and what you expected instead.
