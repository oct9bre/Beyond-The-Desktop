# How Python Runs Code

## What is it?

A Python program is plain text saved in a file ending in `.py`. That text is called **source code**. Source code by itself does nothing: something has to read it and carry out the instructions. That something is a **Python interpreter**.

The common interpreter is called CPython. When you run a file, it reads your source, converts it into a compact internal form called **bytecode**, and then executes that bytecode. You do not need to manage this conversion. What matters is that your instructions are carried out **in order**, and that Python can tell you which line caused a problem.

There is a second way to use Python: an interactive prompt called the **REPL** (read–evaluate–print loop). You type one line, Python runs it immediately and shows the result.

## Why does it exist?

Programs need a clear boundary between "instructions written down" and "instructions being carried out". Separating source code from the interpreter gives you:

- A file you can save, edit, share, and run again.
- Error messages that point to a specific line in that file.
- The ability to try a single line interactively before putting it in a file.

## What problem does it solve?

Beginners often treat code as a kind of spell: type the right characters and a result appears. That model breaks the moment something goes wrong. Knowing that Python reads your file line by line makes errors predictable. If line 7 uses a name that does not exist, Python cannot reach line 8. If you edit a file but run an older copy from another folder, nothing you changed will appear.

## How does it work?

### Using the interactive prompt

Open a terminal (a text-based window for running commands) and type:

- **Windows:** `py` (or `python`)
- **macOS / Linux:** `python3`

On some Linux systems `python` still refers to an old Python 2 installation, so `python3` is the safer choice. You will see something like `>>>`. Type an instruction and press Enter:

```python
>>> print("Hello from Python")
Hello from Python
>>> 2 + 3
5
```

The `>>>` is the prompt, not part of the code. Notice that `2 + 3` shows a result even without `print`: the REPL displays the value of an expression automatically. **Inside a file it does not.** That difference catches many beginners.

Leave the prompt with `exit()` or Ctrl+D (Ctrl+Z then Enter on Windows).

### Running a file

Create a file named `hello.py` containing:

```python
# hello.py — a first program
print("Hello from Python")
```

Run it from the folder that contains the file:

- **Windows:** `py hello.py`
- **macOS / Linux:** `python3 hello.py`

In that command, `python3` starts the interpreter and `hello.py` tells it which file to read. The output is:

```
Hello from Python
```

The first line begins with `#`, so Python ignores it. That is a **comment**: a note for a human reader. Comments explain *why* something is there; they do not change what the program does.

### Reading code

Read a file from top to bottom, the way Python does. For each line, ask:

- What values exist at this point?
- What does this line change or produce?
- Could a later line depend on what happened here?

`print(...)` is a **function call**: the name `print`, followed by parentheses holding the value to display. Text must be enclosed in quotes so Python knows it is text rather than a name. Later guides explain how functions you write yourself use the same call syntax.

## Practical examples

Predict the output before running this file:

```python
# order.py
print("first")
print("second")
print(3 + 4)
print("3 + 4")
```

Python prints `first`, `second`, `7`, and then the literal text `3 + 4`. The last line prints exactly what is between the quotes because Python does not evaluate expressions inside text.

Now change the second line to `print("second!")` and run the file again. The output changes only where you changed the code. That is the whole model: source in, instructions out, in order.

## Common mistakes and misconceptions

- **Running the wrong file.** You edited `hello.py` in one folder but ran a file with the same name elsewhere. Use a command that lists the current folder's files (`dir` on Windows, `ls` on macOS/Linux) to check where you are.
- **Expecting output without `print`.** In a file, `2 + 3` computes a value and then discards it. The REPL shows values; files do not.
- **Forgetting to save.** An editor showing unsaved changes is not what Python reads from disk.
- **The `.py.txt` problem.** Windows may hide known file extensions, turning `hello.py` into `hello.py.txt`. Python will not run that as a Python file. Show file extensions in File Explorer if a filename looks suspicious.
- **Assuming the interpreter is the editor.** The editor is where you write; the interpreter is what runs. They are separate programs, and confusing them makes setup instructions much harder to follow. The [Development Environment](<../../02 - DEVELOPMENT ENVIRONMENT/>) section separates them properly.
- **Thinking indentation is decoration.** In Python, leading spaces give structure to the code. You will meet this in [Conditions](<./Conditions.md>) and [Loops](<./Loops.md>).

## Further reading and official documentation

- [Python tutorial: using the interpreter](https://docs.python.org/3/tutorial/interpreter.html) — starting and exiting the REPL, and passing a file to the interpreter.
- [Python tutorial: a first program](https://docs.python.org/3/tutorial/introduction.html) — the official page that begins with `print`.
- [The Python glossary entry for bytecode](https://docs.python.org/3/glossary.html#term-bytecode) — if you want the precise definition.

## Small exploration tasks

1. Create `order.py` from the example above. Predict all four lines, then run it. Change one line and predict again before running.
2. In the REPL, type `2 + 3` and then `print(2 + 3)`. Both show `5`. Type the same two lines in a file and run it. Explain the difference in your own words.
3. Put a deliberate typo in a comment, such as `# this comments has a typo`, and run the file. Nothing happens. Now put the same typo in the `print` line and run it. Read the error and describe what changed.
4. Add four more lines to `hello.py`, each printing something different. Run it, then rearrange two lines and run again. Predict the new order first.
