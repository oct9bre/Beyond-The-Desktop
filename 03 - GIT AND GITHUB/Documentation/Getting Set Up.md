# Getting Set Up: Git, GitHub, and VS Code

This guide answers one question: how do I install Git, create a GitHub account, and let VS Code send my work to GitHub?

Do this before [What Git Is](<./What%20Git%20Is.md>). The other guides assume these steps are already done, so nothing here explains commits or branches in depth — it only gets you to the point where those commands work.

## Git and GitHub are two different things

**Git** is a program on your computer. It records the history of a folder. **GitHub** is a website that keeps a second copy of that history and lets you share it. You can use Git without GitHub. You only need GitHub when you want a copy somewhere else or want someone else to see it.

A folder whose history Git records is a **repository**. Copying a repository from your computer to GitHub is a **push**; copying it back is a **pull**.

## 1. Install Git

Why first: every later step runs Git, either from a terminal or through VS Code. VS Code can do the work for you, but Git still has to exist on the machine.

Open a terminal and ask for the version:

```bash
git --version
```

If you see something like `git version 2.47.0`, Git is installed. The number does not matter; any recent version works. If the command is not found, install it for your system:

| System | What to do |
|---|---|
| Windows | Download the installer from [git-scm.com/download/win](https://git-scm.com/download/win) and run it, keeping the default choices. `Git Bash` is then available from the Start menu. |
| macOS | Run `xcode-select --install` and follow the dialog. If you use Homebrew, `brew install git` also works. |
| Linux | Use your package manager, for example `sudo dnf install git` on Fedora, `sudo apt install git` on Debian or Ubuntu, or `sudo pacman -S git` on Arch. |

Check again with `git --version` before moving on. A command that produces no error is the whole goal here.

**Recap:** Git is installed when `git --version` answers with a version number. Nothing else has happened yet.

## 2. Tell Git who you are

Why: Git writes an author name and email on every snapshot. If it does not know yours, it will guess from the machine name and you will get an unhelpful identity like `user@laptop`.

Set it once, for every repository on this computer:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Use the email address of your GitHub account if you plan to publish your work. This does **not** sign you in to GitHub — it only labels your work. Signing in comes later.

Check what you set:

```bash
git config --global user.name
git config --global user.email
```

If you made a typo, run the first two commands again with the correct values. Setting them again is safe; it replaces the old value.

**Recap:** Git now knows your name and email. Your GitHub account does not exist yet, and no repository has been created.

## 3. Create a GitHub account and sign in

Why: GitHub needs an account to hold your repositories. The account is free, and repositories can be private if you do not want anyone else reading them.

1. Open [github.com/signup](https://github.com/signup) and enter a username, email address, and password. The username becomes part of the address of your repositories.
2. Confirm your email address — GitHub sends a verification message.
3. Sign in at [github.com/login](https://github.com/login). Stay signed in in your browser; the next step uses it.
4. Turn on two-factor authentication: click your profile picture → **Settings** → **Password and authentication** → **Two-factor authentication**. This adds a second check when you sign in, so a stolen password alone is not enough.

Your account is ready. You do not need to create a repository in the browser yet — VS Code can do that for you.

**Recap:** you have a GitHub account and you are signed in to it in your browser.

## 4. Let VS Code sign in to GitHub

Why: a local repository and your GitHub account are not connected until something proves who you are. VS Code can open a browser window, let GitHub confirm it is you, and remember the result.

1. Open VS Code. If it is not installed, follow [Setting Up VS Code](<../../02%20-%20DEVELOPMENT%20ENVIRONMENT/VS%20Code/Setting%20Up%20VS%20Code.md>) first.
2. Click the **Accounts** icon in the lower part of the side bar, then **Sign in to use GitHub…**. If you cannot see it, open the Command Palette with `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS) and run `GitHub: Sign In`.
3. Your browser opens GitHub. Approve the request and return to VS Code.

VS Code now knows who you are on GitHub. Some older setups still ask for a password when pushing. GitHub no longer accepts your account password for that — it needs a **personal access token**, which is a password made only for Git, or an **SSH key**. If a push asks for credentials and the VS Code sign-in did not handle it, follow GitHub's guide to [setting up a personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) or [connecting with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh). Never put either one in a file you might publish.

**Recap:** VS Code can speak to GitHub as you. The next step is to give it a folder to work with.

## 5. Use GitHub in VS Code

Why: VS Code puts the common Git actions behind buttons, so you can see what each one does before learning the commands behind it. The commands themselves are in [Everyday Commands](<./Everyday%20Commands.md>) when you want them.

### Open a folder and start a repository

Open your project folder with **File → Open Folder**. Click the branch-shaped **Source Control** icon in the side bar (`Ctrl+Shift+G`). If the folder is not yet a repository, VS Code offers **Initialize Repository** — click it. That is the same as running `git init` in a terminal: Git starts watching the folder, and nothing is uploaded.

### Save a first snapshot

In the Source Control view:

- the `+` beside a file **stages** it — choosing what goes into the next snapshot;
- the message box at the top is where you write what changed, in plain language;
- the `✓` button **commits** — it stores the staged changes with that message.

A useful message says what changed: `Add rainfall summary function`, not `stuff`. The snapshot stays on your computer until you push.

### Put it on GitHub

Open the Command Palette (`Ctrl+Shift+P`, or `Cmd+Shift+P`) and run `Git: Publish to GitHub`. VS Code asks you to name the repository and choose **private** or **public**, then creates it on your account and pushes your commits. Private is a perfectly good choice while you are learning.

From then on, the `✓` commit button saves locally and the **sync** button in the bottom blue bar (or **Push** in the Source Control `···` menu) sends those commits to GitHub.

### Get a copy of someone else's repository

On GitHub, the green **Code** button gives you a URL. Copy the HTTPS one. In VS Code, run `Git: Clone` from the Command Palette, paste the URL, and choose where to put the folder. VS Code downloads the repository and opens it.

To bring in later changes from GitHub, use **Pull** in the Source Control `···` menu. Push sends your commits up; pull brings other commits down. [GitHub Basics](<./GitHub%20Basics.md>) explains what happens on the website.

**Recap:** you can start a repository, commit in VS Code, publish it to GitHub, clone another one, and push or pull changes.

## When something goes wrong

| What you see | What it means | What to do |
|---|---|---|
| `fatal: not a git repository` | You are in the wrong folder, or no repository was started. | Open the project folder in VS Code and choose **Initialize Repository**. |
| `Author identity unknown` | Git does not know your name or email. | Repeat step 2 with the exact same spelling as before. |
| `Support for password authentication was removed` | You typed your GitHub password where Git expected a token. | Use the VS Code sign-in from step 4, or a personal access token or SSH key. |
| Nothing appears in Source Control | The files are new and not staged yet. | Click `+` beside the file, then write a message and commit. |
| A file you did not want is listed | Git can see it but has not committed it. | Leave it unstaged and add its name to `.gitignore`. |

Errors here are about setup, not about you. Each one has a specific cause and a specific fix; none of them damages your work.

## What next

- [What Git Is](<./What%20Git%20Is.md>) — the ideas behind repository, commit, and remote.
- [Everyday Commands](<./Everyday%20Commands.md>) — the terminal versions of the buttons above.
- [GitHub Basics](<./GitHub%20Basics.md>) — remotes, push, pull, and README files.
- [Official Resources](<../Reading/Official%20Resources.md>) — where to check a detail when a guide disagrees with what you see.
