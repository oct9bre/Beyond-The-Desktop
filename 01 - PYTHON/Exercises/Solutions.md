# Solutions

These are explanations, not just answers. If your solution differs but produces the right result and you can explain why, keep yours — there is usually more than one correct program.

Read an exercise again before its solution. If you only skimmed it, the solution will look obvious and teach you nothing.

## 1. Predict the output

```
6
33
<class 'int'> <class 'str'>
```

`x + x` adds two integers. `y + y` joins two strings, so `"3"` and `"3"` become `"33"`. `type()` reports the class of each value. The same symbol `+` chooses its behaviour based on the types of its operands — Python does not try to guess that `"3"` "really means" a number.

## 2. Explain the types

A possible answer:

- `2` is an `int` — a whole number. A count of readings fits.
- `2.0` is a `float` — a number with a fractional part. A water level in metres fits.
- `"2"` is a `str` — text. It might come from a form field or a CSV file where everything arrives as text.
- `True` is a `bool` — it records a yes/no state, such as whether a warning is active.

Python needs the distinction because operations are defined per type: dividing a string makes no sense, and joining a float to text makes no sense. Being explicit about type prevents silent nonsense.

## 3. Find the bug

`if level = threshold:` is assignment, which is not a question. Running the file gives a `SyntaxError` before anything executes. Change `=` to `==`:

```python
if level == threshold:
```

With `level = 2.5` and `threshold = 2.0`, the comparison is false and the program prints `Not at threshold`. If you intended "at or above", use `>=` instead — think about which question you actually meant before fixing the character.

## 4. Range boundaries

Original output: `1`, `2`, `3`, `4`. The end value of `range` is excluded.

To include 5: `for i in range(1, 6):`

To count down: `for i in range(5, 0, -1):`

The third argument is the **step**. `-1` moves backwards, and the loop stops before reaching 0.

## 5. Modify the guessing game

Inside the success branch:

```python
if guess == secret:
    won = True
    wrong_guesses = attempt - 1
    break
```

Then after the loop:

```python
if won:
    print("Correct on attempt", attempt)
    print("Wrong guesses before that:", attempt - 1)
```

`attempt` counts the successful attempt too, so subtracting one gives the earlier failures. A separate `wrong_guesses` counter incremented in the failure branch also works; the point is to know which number you are reporting.

## 6. Explore the documentation

The method is `.strip()`:

```python
label = "  rain  "
print(label.strip())             # rain
print(label.replace(" ", ""))    # rain
```

Both print `rain` here, but they do different things. `.strip()` removes whitespace only at the two ends; `.replace()` removes every space everywhere. For `"heavy rain"` the first gives `"heavy rain"` and the second gives `"heavyrain"`. Cleaning input usually means removing *outer* whitespace, so `.strip()` is the right tool.

## 7. Write a function

```python
def celsius_to_fahrenheit(celsius):
    """Return the Fahrenheit equivalent of a Celsius temperature."""
    return celsius * 9 / 5 + 32

for c in [0, 10, 20, 30, 100]:
    print(c, "C =", celsius_to_fahrenheit(c), "F")
```

Results: `0 → 32.0`, `20 → 68.0`, `100 → 212.0`. Division by `5` produces a float, so the results have decimals even when the answer is mathematically a whole number.

## 8. Compare two approaches

```python
for n in range(1, 6):
    print(n * n)
```

The `for` version is shorter and makes the count explicit: `range(1, 6)` says exactly which values are visited. In the `while` version, the stopping condition and the update live in two separate places, and forgetting `n = n + 1` creates an infinite loop. Use `while` when you cannot know in advance how many passes you need — for example, reading input until the user types `q`.

## 9. Trace a dictionary

Final output:

```
{'north': 6, 'south': 3}
```

Third iteration: `station` is `"north"`, `value` is `4`; the existing total 2 becomes 6. Adding `("west", 5)` raises `KeyError: 'west'` on `totals[station]` because the key does not exist. Supply a default:

```python
totals[station] = totals.get(station, 0) + value
```

This starts an unseen station at zero. Alternatively, add `"west": 0` when creating the dictionary — clearer if you know all stations in advance.

## 10. Diagnose an error

```
IndexError: list index out of range
```

The list has three items with indices 0, 1, and 2. Index 3 would be a fourth item.

- If you wanted the last item: `print(values[-1])` or `print(values[2])`.
- If the program expected four readings and one is missing: add the reading to the list, or check `len(values)` before indexing.

Same message, two different causes: a mistaken index, or incomplete data. Only the context tells you which fix is right.

## 11. Read unfamiliar syntax

```python
high = []
for value in readings:
    if value > 10:
        high.append(value)
```

The comprehension has three parts:

- `value` — the expression placed into the new list (here, the value itself).
- `for value in readings` — where the items come from.
- `if value > 10` — a filter; an item is included only when this is true.

It creates a **new** list and leaves `readings` unchanged. If the expression becomes complicated, an ordinary loop is often easier to read.
