# Variables and Data Types

## What is it?

A **variable** is a name attached to a value, so that you can use the value later without writing it out again. You create one with an assignment:

```python
station = "River Gauge 3"
level = 2.45
```

Here `station` and `level` are names, and the text to the right of `=` is the value. Read `=` as "is bound to" or "is set to", not as "equals".

A **data type** is the kind of value something is. A number you can do arithmetic with is not the same as the text `"2.45"`, even though they look similar on screen. Python tracks types for you; you do not declare them in advance.

## Why does it exist?

Imagine a program that checks a water level against a threshold. Without variables you would write the numbers directly in every line, and changing the threshold would mean finding and editing every copy. A variable gives the value one name and one place to change.

Names also carry meaning. `level` tells a reader more than `2.45` does. Most programming is not telling a computer what to do — it is telling other humans what you meant, with the computer as a careful literal-minded audience.

## What problem does it solve?

Variables let a program **remember** and **reuse**. Types let Python decide which operations make sense: adding two numbers is meaningful, joining two pieces of text is meaningful, but adding a number to text is almost always a mistake. Catching that mistake early is more useful than producing a surprising result.

## How does it work?

### Assignment

Python evaluates the right-hand side first, then binds the name:

```python
x = 3
x = x + 1
print(x)   # 4
```

The second line does not mean "x equals x plus one" — that would be impossible. It means "compute `x + 1` using the current value of `x`, then bind the result to `x`".

### The types you will meet first

```python
count = 3           # int   — whole number
level = 2.45        # float — number with a decimal point
station = "Gauge 3" # str   — text (string)
flooding = False     # bool  — True or False
```

Check a type with `type()`:

```python
>>> type(count)
<class 'int'>
>>> type(station)
<class 'str'>
```

You can convert between types explicitly:

```python
int("3")      # 3
float("2.45") # 2.45
str(3)        # "3"
```

`int("3.5")` fails, because converting text to a whole number requires a whole number inside the text. That is Python protecting you from a silent loss of information.

### Naming rules and habits

- Names can contain letters, digits, and underscores, but cannot start with a digit.
- Names are case-sensitive: `level` and `Level` are different.
- Prefer `snake_case` with descriptive words: `water_level_m`, not `wl`.
- Avoid names Python already uses for built-in things, such as `list`, `str`, `sum`, or `print`. Reusing them does not break Python, but it hides useful functions behind your variable.

### Dynamic typing

A name can hold a different type later:

```python
value = 5
value = "five"
```

This is allowed, but it is rarely a good idea in a real program. When a name changes type, every line using it has to be reconsidered. Choose names that describe the role, and keep each role consistent.

## Practical examples

A small excerpt from the kind of thing an engineering script does — note how each name explains its value:

```python
station = "Downstream gauge"
water_level_m = 2.45
threshold_m = 2.0
rain_last_24h_mm = 18.5
warning_active = water_level_m > threshold_m

print("Station:", station)
print("Level:", water_level_m, "m")
print("Warning:", warning_active)
print("Rainfall total:", rain_last_24h_mm, "mm")
```

The suffix `_m` and `_mm` records the unit in the name. Python does not know about units; this is a convention that helps a human avoid mixing metres and millimetres.

Now try the line that often surprises people:

```python
print("Level: " + water_level_m)
```

That raises a `TypeError`: text and a float cannot be joined with `+`. Use `str()` to convert, or pass several values to `print`, separated by commas. Read [Reading Errors](<./Reading%20Errors.md>) when an error like this appears.

## Common mistakes and misconceptions

- **`=` is not comparison.** `if level = 2:` is invalid syntax. Comparison is `==`. See [Conditions](<./Conditions.md>).
- **Adding a number to text.** `"3" + 2` fails. Both operands must be text for `+` to join them. Decide which type you actually want.
- **Thinking a variable is a box that copies.** `a = b` makes `a` refer to the same value as `b`. For numbers that distinction rarely matters; for lists it matters a lot. See [Data Structures](<./Data%20Structures.md>).
- **Shadowing a built-in.** After `list = [1, 2]`, calling `list(...)` fails because the name now refers to your variable. Restart the session or choose another name.
- **Trusting the screen over the type.** `3` and `"3"` both display as `3` when printed. Use `type()` if you are unsure where a surprising result came from.
- **Converting too early.** Keep values in the type that matches their meaning. Convert at the boundary — when reading input or producing output.

## Further reading and official documentation

- [Python tutorial: using Python as a calculator](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator) — numbers and arithmetic.
- [Python tutorial: text](https://docs.python.org/3/tutorial/introduction.html#text) — strings and how they are written.
- [Built-in types](https://docs.python.org/3/library/stdtypes.html) — the precise reference for `int`, `float`, `str`, and `bool`.
- [Built-in functions](https://docs.python.org/3/library/functions.html) — entries for `type()`, `int()`, `float()`, and `str()`.

## Small exploration tasks

1. Without running anything, write down the type and displayed value of each: `7`, `7.0`, `"7"`, `True`, `7 > 3`. Check with `type()` and `print()`.
2. Try `int("3.5")`, `float("3.5")`, and `str(3.5)`. Read the error from the first one and explain why the other two work.
3. Create `level = 1.8`, then reassign it to `2.4`, then to `"2.4"`. After each step, predict what `level + 0.2` will do, then test it.
4. Find `round()` in the [built-in functions documentation](https://docs.python.org/3/library/functions.html). Use it to round `2.4567` to two decimal places, then explain what the second argument does.
5. Write four variables describing a rainfall measurement. Give each a name that includes its unit. Explain your choices to someone who cannot see the code.
