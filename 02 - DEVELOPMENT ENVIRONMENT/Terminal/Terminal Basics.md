# Terminal Basics

## What is it?

A **terminal** is a window where you type commands for the operating system. The program that reads and carries out those commands is called a **shell**. On macOS and most Linux distributions the shell is usually bash or zsh; on Windows it is usually PowerShell.

A command is simply the name of a program plus any instructions you give it:

```
python3 hello.py
```

Here `python3` names the program and `hello.py` is an argument — a value passed to it. The shell finds the program, starts it, and passes the argument along. There is nothing more mysterious than that.

## Why does it exist?

Graphical interfaces show you what they choose to show. A shell gives direct access to the file system and to programs, which is why nearly every developer tool has a command-line interface. It also makes actions repeatable: a command you typed can be written down, reused, or put in a script.

For this learning path the terminal matters because you will use it to start Python, run Git, install packages, and see exactly what a tool did. Avoiding it means depending on whichever buttons an application happens to provide.

## What problem does it solve?

"Open the file from the correct folder" is a visual gesture in a file manager and a single `cd` command in a terminal. "Run this program with these options" is a series of clicks in a GUI and one line in a shell. As tasks become more precise — which interpreter, which file, which options — typing them out is clearer than clicking.

## How does it work?

### Opening a terminal

- **Windows:** search for `PowerShell` in the Start menu, or press Win+X and choose Terminal or PowerShell.
- **macOS:** open Terminal from Applications → Utilities, or press Cmd+Space and type `Terminal`.
- **Linux:** press Ctrl+Alt+T, or find Terminal in the applications menu.

You will see a **prompt**: a short line ending in `$` (macOS/Linux) or `>` (PowerShell). It shows where you are, for example `you@laptop:~/Projects$` or `PS C:\Users\you>`. The prompt is not part of any command; it is the shell saying "ready".

### Finding your way

The single most common terminal problem is being in the wrong folder. Check where you are before running a script.

| Task | macOS / Linux | Windows PowerShell |
|---|---|---|
| Show current folder | `pwd` | `pwd` |
| List files here | `ls` | `dir` |
| Change folder | `cd Projects` | `cd Projects` |
| Go up one level | `cd ..` | `cd ..` |
| Go to your home folder | `cd ~` | `cd ~` |
| Make a folder | `mkdir notes` | `mkdir notes` |

These commands work on files and folders, not just Python code. `cd ..` means "change directory to the parent of this one". `~` is a shortcut for your home folder.

### Paths and spaces

A **path** names a location. An **absolute path** starts from the root of the drive (`/home/you/Projects` on Unix, `C:\Users\you\Projects` on Windows). A **relative path** starts from where you currently are (`01 - PYTHON/Examples`).

When a path contains spaces, put it in quotes so the shell treats it as one name:

```bash
cd "01 - PYTHON/Examples"          # macOS / Linux
cd "01 - PYTHON\Examples"          # Windows PowerShell
```

On Windows, use the backslash `\` in paths. On macOS and Linux use `/`. The editor's integrated terminal already starts in the open folder, so you often need no `cd` at all.

### Arguments and flags

Commands can take extra pieces:

```bash
python3 -c "print('hello')"
ls -l
```

`-c` and `-l` are **flags** — options that change what a command does. `-c` tells Python to run the following string as code; `-l` tells `ls` to show a long listing with dates and sizes. Flags differ between commands; there is no universal list. Read `command --help` (macOS/Linux) or `command -Help` (PowerShell) to find out what a particular command accepts.

PowerShell commands usually have full descriptive names, such as `Get-ChildItem`, along with shorter aliases such as `dir` and `ls`. Both work. Learning the descriptive name helps when reading documentation, which tends to use the full form.

### Running Python from the terminal

Move into the folder containing your file, then run:

```bash
py hello.py          # Windows
python3 hello.py     # macOS / Linux
```

If the file is not found, the shell is telling you the truth: you are probably in a different folder. Run `ls` or `dir` to see what is there.

## Practical examples

A short session on macOS or Linux, with a comment explaining each step:

```bash
pwd                       # where am I?
ls                        # what is here?
cd "01 - PYTHON"          # move into the Python section
cd Examples               # a relative path from here
python3 03_word_frequency.py   # run a file in this folder
cd ..                     # back to 01 - PYTHON
cd ..                     # back to the project root
```

The same session in PowerShell uses `dir` instead of `ls` and `py` instead of `python3`. Everything else is the same.

## Common mistakes and misconceptions

- **Assuming you are where you think you are.** Run `pwd` before a command that depends on the current folder.
- **Unquoted spaces.** `cd 01 - PYTHON` is read as several arguments. Quote the path.
- **Mixing path styles.** `C:\Users\...` will not work in a Unix shell; `/home/...` will not work in PowerShell.
- **Expecting tabs to insert spaces.** Tab usually completes a filename or command. That is a useful habit: type `py 01` and press Tab to complete `01_variables_and_output.py`.
- **Deleting without checking.** `rm -rf` on Unix and `Remove-Item -Recurse -Force` on PowerShell delete without confirmation. Check the folder with `ls` or `dir` first, especially when a wildcard such as `*` is involved.
- **Thinking the terminal is dangerous by nature.** Commands do exactly what they say. The danger comes from not knowing which files a command will affect — which is why checking first is a habit, not fear.

## Further reading and official documentation

- [VS Code: terminal basics](https://code.visualstudio.com/docs/terminal/basics) — using the terminal inside the editor.
- [Microsoft PowerShell documentation](https://learn.microsoft.com/en-us/powershell/scripting/overview) — official reference for Windows commands.
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/) — reference for the shell used on many Linux systems.
- [Command Reference](<./Command Reference.md>) — a compact list of the commands above.

## Small exploration tasks

1. Open a terminal. Run `pwd`, then `ls` or `dir`, then `cd ..`, then `ls` or `dir` again. Compare the two listings and describe what changed.
2. Use the editor's integrated terminal to move into [`01 - PYTHON/Examples`](<../../01 - PYTHON/Examples/>) and run one file. Then open a standalone terminal and do the same thing. What is different?
3. Type the beginning of a filename and press Tab. What happens? Try it with a name that contains a space.
4. Run `python3 --help` (or `py --help`) and read the first screen. You will not understand all of it — find one flag you recognise, such as `-c`, and try it.
5. Make a folder called `scratch`, move into it, create a file with your editor, and run it from there. Then move back out without deleting anything.
