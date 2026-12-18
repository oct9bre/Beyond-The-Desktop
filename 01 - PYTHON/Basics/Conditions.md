# Conditions

## What is it?

A **condition** is a question that is either true or false. An `if` statement lets a program take different actions depending on the answer:

```python
level = 2.4
threshold = 2.0

if level > threshold:
    print("Above threshold")
else:
    print("Within normal range")
```

The line `level > threshold` is a question. The indented lines are the actions. Together they form a **branch**.

## Why does it exist?

A program that always does the same thing is a calculator, not a tool. Real programs need to react: warn if a level is high, stop if input is invalid, take one path for a file that exists and another for one that does not. Conditions give the program a way to choose.

## What problem does it solve?

Without branches you would have to write a separate program for every situation, or run every possible action every time. With branches one program can handle many cases, and the logic stays in one place where you can read it.

## How does it work?

### Comparisons and boolean values

A comparison produces a **boolean** value: `True` or `False`.

```python
2 < 3       # True
2 == 3      # False
2 != 3      # True
2 >= 2      # True
```

Note `==` for comparison. A single `=` assigns a value.

You can combine questions with `and`, `or`, and `not`:

```python
if level > threshold and rain_mm > 10:
    print("Issue a warning")
```

Python also lets you chain comparisons the way you write them in mathematics: `0 < level < 5` means `level` is greater than 0 **and** less than 5.

### The shape of a branch

An `if` line ends with a colon. The lines that belong to it are indented — conventionally by four spaces. The indentation is not cosmetic: it tells Python where the branch ends.

```python
if condition:
    # this runs when the condition is true
    action_one()
    action_two()
# this always runs
```

`else` is optional and runs when the condition is false. `elif` ("else if") checks another question when the first one failed:

```python
if level >= 3.0:
    print("Flood")
elif level >= 2.0:
    print("High")
else:
    print("Normal")
```

Only one of those branches runs. Python checks them from top to bottom and stops at the first true condition. Order matters: if the `>= 2.0` branch came first, a level of 3.2 would be labelled "High" and never reach the flood check.

### Truthiness

Conditions do not have to be comparisons. Python treats certain values as false: `False`, `0`, empty text `""`, empty lists `[]`, and `None`. Most other values are true.

```python
name = ""
if name:
    print("Name provided")
else:
    print("Name is missing")
```

Writing `if name == True` is almost always wrong — it only works when `name` is literally `True`, not when it holds a useful value.

## Practical examples

A small classifier for a gauge reading. Predict the result for `level = 1.5`, `2.0`, `2.7`, and `3.0` before running it:

```python
level = 2.7
threshold = 2.0
flood_level = 3.0

if level >= flood_level:
    status = "flood"
elif level >= threshold:
    status = "high"
else:
    status = "normal"

if status != "normal":
    print("Check the gauge:", status)
else:
    print("No action needed")
```

For `2.7` the program prints `Check the gauge: high`. Notice that the first `if/elif/else` assigns a value, and the second `if` uses that value. Building a result in stages like this is easier to follow than one large nested block.

## Common mistakes and misconceptions

- **`=` instead of `==`.** `if level = 2:` is a syntax error. Assignment is an action; comparison is a question.
- **Missing colon.** `if level > 2` must end with `:`. The colon says "a block follows".
- **Inconsistent indentation.** Mixing tabs and spaces, or indenting some lines in a block but not others, breaks the structure. Use four spaces consistently.
- **Several independent `if`s when you meant `elif`.** Two `if` statements both get checked. If their conditions overlap, both branches can run.
- **`if value == True`.** Use `if value:` for truthiness. Reserve `== True` for cases where you truly need the exact boolean.
- **Assuming order is irrelevant.** With `elif`, the first matching branch wins. Put the most specific cases first.
- **Expecting `else` to attach to the nearest `if` visually.** It attaches to the nearest unmatched `if` at the same indentation level. Indentation is the grammar here.

## Further reading and official documentation

- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements) — the official introduction.
- [Python tutorial: more control flow tools](https://docs.python.org/3/tutorial/controlflow.html) — includes `if`, `for`, `while`, and `pass`.
- [Python reference: boolean operations](https://docs.python.org/3/reference/expressions.html#boolean-operations) — precise rules for `and`, `or`, and `not`.
- [Python glossary: truthy](https://docs.python.org/3/glossary.html#term-truthy) — if you want the exact definition.

## Small exploration tasks

1. Write a single `if/elif/else` that classifies a temperature into "below zero", "0 to 30", and "above 30". Test it with three values at the boundaries: `-1`, `0`, `30`, `31`.
2. Take the classifier example above and move the `threshold` branch before the `flood_level` branch. Run it with `level = 3.2`. Explain the result.
3. Predict the output of this code, then run it:
   ```python
   values = ["", "rain", 0, 5]
   for value in values:
       if value:
           print("truthy:", value)
       else:
           print("falsey:", value)
   ```
   (Do not worry about the `for` loop yet — just focus on which branch each value takes.)
4. Look up "comparison operators" in the [Python language reference](https://docs.python.org/3/reference/expressions.html#comparisons). Find one operator you had not seen before and write an example using it.
