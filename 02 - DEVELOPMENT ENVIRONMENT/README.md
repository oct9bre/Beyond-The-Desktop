# Development Environment

This section turns "I wrote a Python file" into "I can reliably write, run, and organise my code". It comes after the Python section on purpose: an editor and a terminal are much easier to understand once you have a few programs you want to keep.

## What is here

| Folder | Contents |
|---|---|
| [`Python Setup`](<./Python Setup/Installing Python.md>) | Installing Python, checking which interpreter you are using, and common installation problems. |
| [`VS Code`](<./VS Code/Setting Up VS Code.md>) | Setting up the editor, opening folders, selecting an interpreter, running a file. |
| [`VS Code/Running and Debugging`](<./VS Code/Running and Debugging.md>) | Pausing a program and inspecting its values while it runs. |
| [`Terminal`](<./Terminal/Terminal Basics.md>) | What a shell is, how to move between folders, and why the terminal matters. |
| [`Command Reference`](<./Terminal/Command Reference.md>) | Everyday commands with Windows and Unix equivalents. |
| [`Extensions`](<./Extensions/Recommended Extensions.md>) | A short list of editor extensions with reasons, and why fewer is better. |

## Why this subject matters

The editor is where you write. The interpreter is what runs. The terminal is how you talk to both directly, and Git later records the changes you make. Confusing these four roles is the most common source of "it works in the tutorial but not here" problems.

None of these tools is the point of learning. They become useful once you want to:

- run the same program many times without retyping it;
- keep projects as folders of related files;
- see exactly what a program is doing at a given moment;
- use tools that only have a command-line interface.

## Prerequisites

You should have written and run at least a few small programs from [`01 - PYTHON`](<../01 - PYTHON/README.md>). If you have not, start there — setup instructions make much more sense when you already know what a `.py` file is.

No account, paid software, or prior command-line knowledge is assumed. Every guide gives Windows, macOS, and Linux instructions separately.

## A note on VS Code

The main editor guides use **VS Code**, because that is the environment this learning path is built around. The underlying ideas — a folder as a project, an editor separate from the interpreter, extensions, an integrated terminal — apply to other editors too. A short note at the end of the setup guide explains how the ideas transfer. You are not required to like VS Code.

## What comes next

When you have code you want to track and possibly share, move to [`03 - GIT AND GITHUB`](<../03 - GIT AND GITHUB/README.md>). If a package installation demands an isolated environment, virtual environments are introduced in [`04 - SCIENTIFIC PYTHON`](<../04 - SCIENTIFIC PYTHON/>) at the point where they become useful.
