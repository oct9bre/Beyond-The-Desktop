# Reading Errors

## What is it?

When Python cannot carry out an instruction, it stops and prints a **traceback**: a report of where it was and what went wrong. The last line names the **exception** — the error type — and gives a message.

```python
def mean(values):
    total = sum(values)
    return total / lenght        # intentional typo: 'lenght' is not a defined name

data = [1, 2, 3]
print(mean(data))
```

```
Traceback (most recent call last):
  File "errors_demo.py", line 6, in <module>
    print(mean(data))
  File "errors_demo.py", line 3, in mean
    return total / lenght
NameError: name 'lenght' is not defined
```

That block contains a lot of information. Learning to read it is one of the highest-value skills in this entire section.

## Why does it exist?

Python stops rather than guessing what you meant. The traceback exists so you can find the exact instruction that failed. A program that quietly produced a plausible wrong answer would be far worse — especially in engineering calculations, where a wrong number may look perfectly reasonable.

Errors are not a verdict on your ability. They are the program reporting a disagreement between what you wrote and what you intended.

## What problem does it solve?

Without a traceback, debugging means staring at a whole program and guessing. With one, you have a filename, a line number, a call path, and an error type. That turns "something is broken" into a specific question you can investigate.

## How does it work?

### Anatomy of a traceback

Read it in this order:

1. **The last line** — `NameError: name 'lenght' is not defined`. The type tells you the category; the message tells you what Python was looking for.
2. **The last frame** — `File "errors_demo.py", line 3, in mean`. This is where the exception was actually raised. The line of source is shown underneath.
3. **The earlier frames** — line 6, in `<module>`. These show the chain of calls that led there. The traceback is printed from the outermost call down to the innermost.
4. **Your code, not the library.** If the last frame points inside a library, look at the first frame that points to a file you wrote; that is usually where the wrong value was supplied.

The exact layout varies by Python version. Recent versions add caret marks under the failing expression and may suggest a similar name (for example, "Did you mean: 'len'?"). The structure — frames, then error type — stays the same.

### Common error types

| Error | Meaning | Typical cause |
|---|---|---|
| `SyntaxError` | Python could not parse the code | Missing colon, unbalanced brackets, `=` where `==` was meant |
| `IndentationError` | Block structure is wrong | Mixed tabs and spaces, or a missing indent |
| `NameError` | A name does not exist | Typo, or use before assignment |
| `TypeError` | An operation does not fit the types | `"3" + 2` |
| `ValueError` | Right type, unusable value | `int("3.5")` |
| `IndexError` | Index outside the collection | `values[3]` in a three-item list |
| `KeyError` | Dictionary key is absent | `gauges["east"]` |
| `ZeroDivisionError` | Division by zero | `total / count` with `count = 0` |
| `AttributeError` | Object has no such attribute or method | `"text".appnd(...)` |
| `ModuleNotFoundError` | Python cannot find a module | Wrong name, or package not installed |

### A working method

1. Read the **last line** and name the error type out loud.
2. Find the **frame pointing at your code**, and open that line.
3. Ask what the program assumed there. For a `NameError`, which name? For a `TypeError`, which types?
4. **Reduce the example.** Copy the failing lines into a small file and delete everything else. If the error vanishes, something you deleted was responsible.
5. Change **one thing** and run again. Note the result.
6. If still stuck, search the **exact error message** and compare the explanation with your code. Prefer official documentation over forum answers.

Do not edit five things at once. If the error disappears, you will not know which edit fixed it — and the same mistake will return elsewhere.

## Practical examples

This code fails:

```python
levels = [2.1, 2.4]
print(levels[2])
```

The last line of the traceback is `IndexError: list index out of range`. Two items have indices 0 and 1, so index 2 does not exist. The fix depends on intent: use `levels[1]` for the second item, or add another reading to the list. The error does not tell you which is correct — that is a question about your goal, not about syntax.

A second case:

```python
count = 0
total = 10
print(total / count)
```

`ZeroDivisionError`. The line is valid Python. The program's **assumption** — that `count` is positive — was wrong. Errors are often about assumptions, not typos.

## Common mistakes and misconceptions

- **Reading only the first line of the traceback.** The top frames show where the call started; the bottom frame and last line show what actually failed.
- **Assuming the error is in a library.** Libraries usually raise errors because of values passed to them. Check your own frame.
- **Changing code at random.** Each change should test one specific hypothesis.
- **Ignoring errors because "the rest still ran".** Python stops at an uncaught exception. Lines after it did not run, whatever the output suggests.
- **Copying a fix without understanding it.** You may fix this one line and meet the same pattern next week. Write down the reason instead.
- **Treating warnings as errors — or errors as warnings.** A warning advises; an exception stops execution. Both are worth reading.

## Further reading and official documentation

- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html) — includes a full walkthrough of a traceback.
- [Built-in exceptions](https://docs.python.org/3/library/exceptions.html) — the reference list of error types and their meanings.
- [Python glossary: traceback](https://docs.python.org/3/glossary.html#term-traceback) — the precise definition.
- [How to Learn Independently](<../../00 - READ ME FIRST/How to Learn Independently.md>) — the broader habit of investigating before asking.

## Small exploration tasks

1. Deliberately produce each of these in a tiny file, read the last line, and fix it: `NameError`, `TypeError`, `IndexError`, `KeyError`, `ZeroDivisionError`, `IndentationError`.
2. Take this failing program and find the error without changing the function's logic:
   ```python
   def divide_all(values, divisor):
       return [value / divisor for value in values]

   print(divide_all([4, 8, 12], 0))
   ```
   State the error type, the failing line, and the assumption that was wrong.
3. Run the `mean` example from the start of this guide. Then fix it in two different ways and explain which fix you would keep.
4. Search the official [exceptions reference](https://docs.python.org/3/library/exceptions.html) for `OverflowError`. Write a one-sentence description in your own words and say when you might meet it.
5. Keep a short error log for one week: exact message, cause, fix. Review it after the exercises — patterns in your own mistakes are more useful than any generic list.
