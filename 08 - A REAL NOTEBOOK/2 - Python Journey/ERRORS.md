# Errors in these notebooks

Some of these cells do not run. This file gives you the symptom so you can find
the cause yourself — it deliberately does not give the fix.

Come back here only after you have tried to spot the problem in the notebook.

## Three errors you can find by reading

These stop a cell before it executes at all. You do not need to run the cell to
find them — reading is enough, which makes them good practice.

### 1. `Challanges/First Week.ipynb` — cell 1

```
SyntaxError: closing parenthesis ']' does not match opening parenthesis '('
```

The line is a single `print(all([ ... ]))` that joins a list of formatted
strings. Count the brackets out loud, opening and closing, and see which one
has no partner.

### 2. `Challanges/First Week.ipynb` — cell 11

```
SyntaxError: Expected one or more names after 'import'
```

There is a line that begins with `import` and then ends. An import statement is
incomplete on its own — something must come after it. This cell was almost
certainly left mid-edit. Which is worth knowing: notebooks are frequently saved
half-finished, and it is not a catastrophe.

### 3. `Numeric Arrays/arrays.ipynb` — cell 3

```
SyntaxError: invalid syntax
```

The line is:

```python
def store_num(add_num()):
```

A `def` line declares the names of the values a function will receive. Look at
what sits between the parentheses and ask whether it is a name, or something
else that has been pasted in by mistake.

## The errors you cannot see by reading

Three syntax errors is not the interesting part. Most mistakes in these
notebooks are perfectly legal Python that does the wrong thing, or legal Python
that crashes only when it runs. Those are the ones worth your time:

- a cell that produces an unexpected value rather than an error
- a cell that works only because the cell above it was run first
- a cell that was true for the data in front of it and would break on other data

You will find them by running cells and comparing the output to what you
expected. That comparison is the whole method described in
[How to Learn Independently](<../../00 - READ ME FIRST/How to Learn Independently.md>).

## If you get badly stuck

Reduce the cell to the smallest thing that still fails. Delete half of it and
run it again. The half where the error disappears contains your cause. Then read
the error message one more time — it usually names the line.

If you still cannot find it, that is a good moment to ask someone. Bring the
smallest failing version and the exact message. See
[asking a useful question](<../../00 - READ ME FIRST/How to Learn Independently.md>).
