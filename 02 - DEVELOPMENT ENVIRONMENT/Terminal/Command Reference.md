# Command Reference

A compact list of commands you will actually use. Keep this page open while working; nobody memorises flags on purpose.

**Convention:** "Unix" means macOS and Linux. "PowerShell" means the shell built into modern Windows. PowerShell also accepts short aliases such as `ls`, `dir`, `cd`, `cat`, `cp`, `mv`, and `rm`; the full names below are what its documentation uses.

## Everyday commands

| Task | Unix (macOS / Linux) | Windows PowerShell | Notes |
|---|---|---|---|
| Current folder | `pwd` | `Get-Location` (or `pwd`) | Use this when a command fails mysteriously. |
| List files | `ls` | `Get-ChildItem` (or `dir`) | Add `-l` on Unix for sizes and dates. |
| Change folder | `cd path` | `Set-Location path` (or `cd`) | Quote paths containing spaces. |
| Parent folder | `cd ..` | `cd ..` | `..` always means "one level up". |
| Home folder | `cd ~` | `cd ~` | `~` means your user's home folder. |
| Make a folder | `mkdir name` | `New-Item -ItemType Directory name` | `mkdir name` also works in PowerShell. |
| Show a file's text | `cat file.txt` | `Get-Content file.txt` | `cat file.txt` is an alias on PowerShell. |
| Copy a file | `cp source destination` | `Copy-Item source destination` | To copy a folder on Unix, add `-r`. |
| Move or rename | `mv old new` | `Move-Item old new` | Renaming is just moving to a new name. |
| Delete a file | `rm file` | `Remove-Item file` | Deletion is permanent — check the name first. |
| Clear the screen | `clear` | `Clear-Host` (or `cls`) | Does not delete anything. |
| Help for a command | `command --help` or `man command` | `Get-Help command` | The fastest way to learn flags. |
| Run a Python file | `python3 file.py` | `py file.py` | Run from the folder containing the file. |
| Interrupt a running program | Ctrl+C | Ctrl+C | Stops an infinite loop. |

## What the extra parts mean

| Piece | Meaning | Example |
|---|---|---|
| `..` | The parent folder | `cd ..` |
| `.` | The current folder | `python3 ./hello.py` (usually optional) |
| `~` | Your home folder | `cd ~/Projects` |
| `-l` | Long listing (Unix `ls`) | `ls -l` |
| `-r` | Recursive — include folders inside folders | `cp -r docs backup` |
| `-f` | Force — do not ask for confirmation | `rm -f old.txt` |
| `--help` | Ask a command to describe its own options | `python3 --help` |
| `\|` | Pipe — send one command's output into another | `ls -l \| head` (Unix) |
| `*` | Wildcard — matches several filenames | `rm *.txt` (check first!) |

Flags are per-command. `-r` means "recursive" for `cp` and `rm` on Unix, but a different thing in other programs. When unsure, use the help command rather than guessing.

## A few safe habits

1. **Look before you act.** Run `pwd` and `ls` / `dir` before deleting or moving anything.
2. **Quote paths with spaces.** `cd "01 - PYTHON"` works; `cd 01 - PYTHON` does not.
3. **Use Tab completion.** Start typing a filename and press Tab. It avoids typos in long names.
4. **Use the up arrow** to repeat earlier commands, then edit them.
5. **Be careful with wildcards and recursive deletes.** `rm -rf *` and `Remove-Item -Recurse -Force *` mean "delete everything here, without asking". There is no undo in the shell.
6. **Prefer doing nothing over doing something fast.** If a command looks unclear, stop and read its help page.

## Platform notes

- **Windows:** the backslash `\` separates folders in paths. PowerShell understands forward slashes in many places, but backslashes are the norm. `py` is the Python launcher.
- **macOS / Linux:** the forward slash `/` separates folders. The root of the drive is `/`. Use `python3`, not `python`, unless you have checked what `python` points to.
- **VS Code integrated terminal:** the same shell, started in the folder you opened. The prompt and commands behave exactly as in a standalone terminal.

## Further reading

- [Bash manual](https://www.gnu.org/software/bash/manual/) — Unix shell reference.
- [PowerShell overview](https://learn.microsoft.com/en-us/powershell/scripting/overview) — official Windows shell documentation.
- [VS Code terminal basics](https://code.visualstudio.com/docs/terminal/basics) — the integrated terminal.
