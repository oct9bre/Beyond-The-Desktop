# Functions

## What is it?

A **function** is a named block of code that you can run by referring to its name. You have already used one: `print()`. Defining your own looks like this:

```python
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
```

`def` marks a definition. `celsius` is a **parameter**: a name that receives a value when the function is called. `return` sends a result back to the caller.

```python
temp_f = celsius_to_fahrenheit(20)
print(temp_f)   # 68.0
```

The value `20` in that call is an **argument**. Parameter is the name in the definition; argument is the value you pass in.

## Why does it exist?

Functions solve three problems at once:

- **Repetition.** If you need the same calculation in five places, define it once.
- **Naming.** `celsius_to_fahrenheit(20)` says what is being done. Five arithmetic lines scattered in a program do not.
- **Isolation.** A function has its own local names. Changing a variable inside it cannot accidentally change a variable elsewhere in the program.

The deeper benefit is that a function gives you a unit of thought. You can reason about "convert the temperature" without holding every arithmetic detail in your head.

## What problem does it solve?

Imagine a script that checks ten gauges, converts each level from metres to millimetres, and classifies the result. Written without functions, the conversion formula appears ten times. Change the unit convention and you edit ten places, with ten chances to miss one. With a function, there is one formula and ten calls.

## How does it work?

### Defining and calling

```python
def describe_level(level, threshold):
    if level >= threshold:
        return "high"
    return "normal"

status = describe_level(2.4, 2.0)
print(status)   # high
```

Python stops at the first `return` it reaches. Execution then continues at the line after the call.

If a function has no `return`, it returns `None`, a special value meaning "nothing". That is fine for a function whose job is to print something, but surprising if you expected a result.

### Multiple inputs and defaults

```python
def report(station, level, unit="m"):
    print(station, level, unit)

report("North", 2.1)          # unit uses the default "m"
report("South", 2100, "mm")   # explicit value overrides it
```

Defaults are evaluated once when the function is defined. For simple values like numbers and text this causes no trouble. Avoid mutable defaults such as `def f(items=[])` — use `None` and create the list inside instead.

### Local and global names

Names created inside a function are **local**: they disappear when the function finishes.

```python
level = 99

def show(local_level):
    level = 2.1          # a different, local name
    print(level)

show(1.0)   # 2.1
print(level)  # 99
```

This is a feature, not an obstacle. It means a function cannot quietly damage the rest of your program. To get a value out, return it.

### Docstrings

The first string inside a function is its **docstring**, used by tools such as `help()`:

```python
def mean(values):
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(values) / len(values)

help(mean)
```

Write docstrings that state the contract: what goes in, what comes out, and any condition the caller must satisfy.

## Practical examples

A small summary of rainfall data, built from two functions:

```python
def above_threshold(values, threshold):
    """Return the readings strictly greater than threshold."""
    result = []
    for value in values:
        if value > threshold:
            result.append(value)
    return result

def summarize(values, threshold):
    """Print a short summary of the readings."""
    high = above_threshold(values, threshold)
    print("Readings:", len(values))
    print("Above threshold:", len(high))
    if high:
        print("Maximum high reading:", max(high))
    else:
        print("No high readings")

daily_mm = [12, 18, 5, 0, 23, 7]
summarize(daily_mm, 10)
```

Notice the division of work. `above_threshold` knows nothing about printing. `summarize` knows nothing about how filtering is done. You can change one without touching the other — that is the practical meaning of isolation, and it becomes important once programs grow.

For `daily_mm`, the output is `Readings: 6`, `Above threshold: 3`, `Maximum high reading: 23`.

## Common mistakes and misconceptions

- **Printing instead of returning.** A function that prints `68.0` cannot give that value to the rest of the program. Use `return` for results, `print` for messages to the user.
- **Expecting arguments to be changed.** For numbers, text, and tuples, assigning a new value to a parameter does not change the caller's variable. Return the new value instead.
- **Returning too early.** A `return` inside a loop ends the function on the first pass unless it is inside a condition.
- **Relying on global variables.** Reading a global inside a function works but makes the function depend on outside state. Pass values in as arguments.
- **Wrong argument order.** `describe_level(2.0, 2.4)` runs happily and returns the wrong answer. Consider keyword arguments (`describe_level(level=2.4, threshold=2.0)`) when order is easy to confuse.
- **Assuming functions run when defined.** They run when called. A syntax error inside a function is found when the file is read; a name error inside it appears only when the function is called.
- **Mutable defaults.** `def add(item, target=[])` shares the same list between calls. Use `target=None` and create a fresh list inside.

## Further reading and official documentation

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) — the official introduction.
- [Python tutorial: more about functions](https://docs.python.org/3/tutorial/controlflow.html#more-about-functions) — arguments, defaults, and keyword arguments.
- [Python tutorial: docstrings](https://docs.python.org/3/tutorial/controlflow.html#docstrings) — how documentation is attached to functions.
- [Built-in `help()`](https://docs.python.org/3/library/functions.html#help) — read a function's docstring interactively.

## Small exploration tasks

1. Write `cylinder_volume(radius, height)` and call it with two different arguments. Then change it to return cubic metres instead of cubic centimetres. Which lines changed?
2. Take the rainfall example and remove the `if high:` check, calling `max(high)` directly with an empty list. Read the error, then explain why the check was there.
3. Predict the output, then run it:
   ```python
   x = 10
   def change(x):
       x = x + 1
       print("inside:", x)
   change(x)
   print("outside:", x)
   ```
   Explain the two different `x` names in your own words.
4. Add a docstring to one of your functions, then use `help()` in the REPL to display it.
5. Use the [official tutorial](https://docs.python.org/3/tutorial/controlflow.html#more-about-functions) to find out what `*args` does. Write a small function using it and explain when it could be useful. This is optional — it is not needed for the next section.
