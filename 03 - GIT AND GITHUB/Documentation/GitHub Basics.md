# GitHub Basics

## What is it?

GitHub is a service that stores Git repositories and adds a web interface: pages for files, history, issues, and review. The underlying version control is still Git. GitHub is one of several hosts; GitLab and Codeberg are others.

A **remote** is a repository stored elsewhere. The usual name for the main remote is `origin`. Your local repository and the remote exchange commits with `push` and `pull`.

## Why does it exist?

A local repository records history on one machine. A hosted copy adds:

- a second copy if your computer fails;
- a way to share a project with a link;
- a place for issues and discussion;
- review through pull requests;
- a visible README that explains what a project does.

None of this changes how commits work. It adds a second location and some collaboration tools.

## What problem does it solve?

Sending a project as an attachment loses history and makes it hard to combine later work. A shared remote keeps one authoritative set of commits that several people or several machines can work from.

## How does it work?

### Publishing an existing local repository

Create an empty repository on GitHub, then tell your local repository where it is:

```bash
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main
```

`git remote add origin ...` records the address under the short name `origin`. `git push` sends your commits. `-u` sets `origin/main` as the **upstream** — the default remote branch this local branch tracks — so later you can type `git push` and `git pull` without repeating the names.

Replace `<username>` and `<repository>` with your own values; the angle brackets are placeholders, not part of the command.

**Authentication:** GitHub no longer accepts an account password for Git operations over HTTPS. You will need a personal access token or an SSH key. Follow the [official authentication documentation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) for the current steps rather than an old tutorial.

### Getting a copy

```bash
git clone https://github.com/oct9bre/hydro-freq.git
```

`clone` creates a folder with the files and the full history. If you make changes and want to send them back to a repository you own, `git push` does that (subject to your permissions).

### Staying in sync

```bash
git pull    # fetch and merge commits from the remote
git push    # send your commits to the remote
```

`pull` changes your working files; run `git status` before it so you know what local changes might conflict.

### Forks and pull requests

A **fork** is your own copy of someone else's repository on GitHub. You can commit to your fork freely. A **pull request** asks the original project to consider your changes; it is a request for review, not a push. This matters when contributing to a project you do not control, such as an open-source tool.

### The README

A `README.md` in a repository is the first thing a visitor sees. Good project READMEs explain what the tool does, why it exists, how to install and run it, and where to read more. Writing one is part of finishing a project, not an afterthought.

## Practical examples

Suppose you have a local folder with three commits and want it on GitHub:

1. Create a new repository on GitHub with **no** README, licence, or `.gitignore` added — an empty repository avoids conflicting files on the first push.
2. In your local folder:
   ```bash
   git remote add origin https://github.com/<username>/<repository>.git
   git push -u origin main
   ```
3. Refresh the GitHub page. Your files and commit history are visible.
4. Edit the README on GitHub or locally. If locally, commit and push again.

If your local branch is named `master` instead of `main`, use that name in the push command, or rename it with `git branch -M main` after checking the [GitHub branch documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch).

## Common mistakes and misconceptions

- **"GitHub is Git."** Git runs locally; GitHub hosts repositories. You need Git to push, but not the other way around.
- **Pushing secrets.** Never commit API keys, passwords, or private data. Once pushed, they should be treated as exposed. Add a `.gitignore` for files that should never be tracked.
- **Expecting automatic sync.** Nothing is sent until you `push`, and nothing arrives until you `pull` or `fetch`.
- **Commit vs. push.** A commit is local history; a push copies commits to a remote. You can have many commits that nobody else can see.
- **Making a repository public by accident.** Check the visibility setting when creating it. Private repositories are available on GitHub.
- **Using an old password-based tutorial.** HTTPS pushes need a token or SSH key. Use the current official docs.

## Further reading and official documentation

- [GitHub: Getting Started](https://docs.github.com/en/get-started) — official starting point.
- [GitHub: Hello World](https://docs.github.com/en/get-started/quickstart/hello-world) — a short guided exercise in repositories, branches, commits, and pull requests.
- [GitHub: Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) — the official walkthrough.
- [GitHub Skills](https://skills.github.com/) — free interactive courses, useful once the basics feel familiar.

## Small exploration tasks

1. Visit the [Hydro-Freq repository](https://github.com/oct9bre/hydro-freq) and identify its README, licence, docs folder, and number of commits. Clone it locally and inspect the folder tree with `ls` or `dir`. You do not need to install or run the tool.
2. Write a short README for one of your own scratch projects: what it does, how to run it, what you learned. Keep it under twenty lines.
3. Look up "personal access token" in the [GitHub documentation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github). What is it for, and why is a password not used?
4. Find the word **fork** in GitHub's documentation and explain how it differs from a clone, in your own words.
