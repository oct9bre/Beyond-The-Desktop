Given your situation — no keyboard, can't comfortably code, but you still want to move your project forward — I would *not* spend this time trying to write code.

I would spend it understanding the tools you'll use later.

And honestly, `subprocess` is a perfect thing to learn this way because it's mostly a mental model.

---

## First: What is subprocess?

Think of Python as a manager.

Think of Bash commands as workers.

Normally Python does things itself:

```python
print("Hello")
```

But sometimes Python needs another program to do something.

Examples:

* Run `git`
* Run `ffmpeg`
* Run `grep`
* Run a Bash script
* Run a SQL CLI tool
* Run another Python script

That's where `subprocess` comes in.

Python says:

> "Hey operating system, start this program for me and tell me what happened."

---

## The most important command

99% of modern usage:

```python
import subprocess

result = subprocess.run(
    ["ls", "-la"],
    capture_output=True,
    text=True
)

print(result.stdout)
```

Python launches:

```bash
ls -la
```

and stores the output.

---

## Mental model

Imagine:

```bash
ls -la
```

Normally you see:

```
file1.txt
file2.txt
```

on your terminal.

With subprocess:

```python
result = subprocess.run(...)
```

Python catches that output instead.

```python
print(result.stdout)
```

prints it later.

---

## The object you get back

`subprocess.run()` returns a process result.

```python
result
```

contains:

```python
result.stdout
```

Normal output.

---

```python
result.stderr
```

Errors.

---

```python
result.returncode
```

Exit code.

---

Example:

```python
result = subprocess.run(
    ["ls", "does_not_exist"],
    capture_output=True,
    text=True
)

print(result.returncode)
print(result.stderr)
```

Output:

```bash
2
ls: cannot access ...
```

---

## Why use a list?

Good:

```python
["git", "status"]
```

Bad:

```python
"git status"
```

The list version avoids shell parsing problems.

Python directly launches:

```bash
git
```

with argument:

```bash
status
```

Much safer.

---

# shell=True

This is where Bash enters.

Without shell:

```python
subprocess.run(
    ["ls", "-la"]
)
```

Python launches:

```bash
ls
```

directly.

---

With shell:

```python
subprocess.run(
    "ls -la",
    shell=True
)
```

Python launches:

```bash
/bin/bash
```

and Bash executes:

```bash
ls -la
```

---

## Why would you need shell=True?

Because shell features don't exist otherwise.

Example:

```bash
ls *.txt
```

The `*` expansion is Bash.

Without shell:

```python
subprocess.run(["ls", "*.txt"])
```

fails.

---

With shell:

```python
subprocess.run(
    "ls *.txt",
    shell=True
)
```

works.

---

## The rule

If possible:

```python
shell=False
```

(default)

Use:

```python
["command", "arg"]
```

Only use:

```python
shell=True
```

when you genuinely need shell features.

---

## Capturing output

This is probably what you'll use most.

Example:

```python
result = subprocess.run(
    ["git", "status"],
    capture_output=True,
    text=True
)

status = result.stdout
```

Now Python can analyze Git output.

---

## Sending input

Suppose a program expects user input.

```python
result = subprocess.run(
    ["python", "script.py"],
    input="hello\n",
    text=True,
    capture_output=True
)
```

Python acts like a user typing:

```text
hello
```

---

## Environment variables

Suppose Bash uses:

```bash
export API_KEY=123
```

You can pass environment variables.

```python
import os

env = os.environ.copy()
env["API_KEY"] = "123"

subprocess.run(
    ["python", "app.py"],
    env=env
)
```

---

## Working directory

Equivalent of:

```bash
cd project
git status
```

```python
subprocess.run(
    ["git", "status"],
    cwd="project"
)
```

Python temporarily runs there.

---

## The superpower: Pipelines

Bash:

```bash
cat data.txt | grep error
```

You can build that manually.

Process 1:

```python
p1 = subprocess.Popen(
    ["cat", "data.txt"],
    stdout=subprocess.PIPE,
    text=True
)
```

Process 2:

```python
p2 = subprocess.run(
    ["grep", "error"],
    stdin=p1.stdout,
    capture_output=True,
    text=True
)
```

This is literally a Bash pipe implemented in Python.

---

## What I think you're actually building

Based on your recent projects, I can imagine something like:

```
Python
│
├── calls Bash tools
│
├── parses output
│
├── stores results
│
└── sends to SQLite/PostgreSQL
```

Example:

```python
Python
   ↓
grep
   ↓
awk
   ↓
Python
   ↓
pandas
   ↓
SQLite
```

This is exactly where `subprocess` shines.

---

## If I were you tonight

Since you don't have a keyboard:

### Don't code.

Do this instead.

Draw this architecture mentally:

```
Python
   ↓
subprocess
   ↓
bash command
   ↓
stdout
   ↓
Python
   ↓
SQL
```

Then ask yourself:

For every Bash command I know:

```bash
grep
sed
awk
find
git
ffmpeg
```

how would Python:

1. Launch it?
2. Capture output?
3. Handle errors?
4. Send results to SQL?

That's productive work even without typing.

And for someone with your profile (Python + Linux + water-data pipelines), understanding `subprocess` deeply is far more valuable than memorizing its syntax. Once the mental model clicks, the actual code is only a few lines.
