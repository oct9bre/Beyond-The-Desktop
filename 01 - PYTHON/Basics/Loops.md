# Loops

## What is it?

A **loop** repeats a block of code. Python has two forms:

- A `for` loop repeats once for each item in a collection.
- A `while` loop repeats while a condition stays true.

```python
days = [12, 18, 5, 0]

for rain in days:
    print(rain)
```

Each pass through the block is an **iteration**. The name `rain` takes the value of the next item each time.

## Why does it exist?

Typing the same instruction twenty times is tedious and fragile: change the logic once and you have to change it twenty places. Loops let you say "do this for every item" or "keep doing this until the condition changes", once.

The two forms solve different problems. Use `for` when you know the collection you are walking through. Use `while` when you cannot say in advance how many repetitions you need.

## What problem does it solve?

Data usually arrives as a series: daily rainfall, lines in a file, rows in a table. A loop processes the series without needing a separate variable for each reading. It also makes the number of readings irrelevant — the same code handles three days or three thousand.

## How does it work?

### `for` and `range()`

```python
for day in ["Mon", "Tue", "Wed"]:
    print("Reading for", day)

for number in range(1, 5):
    print(number)   # prints 1, 2, 3, 4
```

`range(1, 5)` produces the numbers 1 through 4. The start is included, the end is **excluded**. This is a convention worth learning: lengths, indices, and ranges across Python all stop before the end value.

`range(5)` starts at 0 and stops before 5, giving `0, 1, 2, 3, 4`. That is useful when you need an index into a list.

### `while`

```python
attempts = 0

while attempts < 3:
    print("Attempt", attempts)
    attempts = attempts + 1
```

The condition is checked **before** each pass. Something inside the loop must eventually make it false, or the loop never stops. When that happens in a terminal, press Ctrl+C to interrupt the program.

### `break` and `continue`

`break` leaves the loop immediately. `continue` skips the rest of the current pass and goes to the next one.

```python
for value in [2, 0, 4, 0, 8]:
    if value == 0:
        continue          # cannot divide by zero
    print(12 / value)
    if value == 8:
        break             # we found what we needed
```

Use these sparingly. A loop with several `break` and `continue` statements is harder to follow than one with a clear condition.

## Practical examples

Sum a series and count the days above a threshold:

```python
daily_rain_mm = [12, 18, 5, 0, 23, 7]
threshold_mm = 10

total = 0
wet_days = 0

for rain in daily_rain_mm:
    total = total + rain
    if rain > threshold_mm:
        wet_days = wet_days + 1

print("Total:", total, "mm")
print("Days above threshold:", wet_days)
```

Trace the first two iterations by hand:
- Start: `total = 0`, `wet_days = 0`.
- `rain = 12`: `total` becomes 12; `12 > 10` is true, so `wet_days` becomes 1.
- `rain = 18`: `total` becomes 30; `wet_days` becomes 2.

The variables `total` and `wet_days` are called **accumulators**: they carry a running result from one iteration to the next. Initialising them before the loop is essential — otherwise the first update has nothing to add to.

## Common mistakes and misconceptions

- **Off-by-one with `range`.** `range(1, 5)` stops at 4. If you need 5, write `range(1, 6)`.
- **Infinite `while` loop.** Forgetting to change the variable in the condition. Before running a `while` loop, ask: "what makes this stop?"
- **Using `while` where `for` is clearer.** If you are counting through a known list, `for` expresses the intent directly and cannot run one iteration too many.
- **Accumulating in the wrong place.** Code indented outside the loop runs once; code inside runs every time. Check indentation when a total looks wrong.
- **Forgetting to initialise an accumulator.** `total = total + rain` fails on the first pass if `total` was never given a value.
- **Changing a list while looping over it.** Removing items from a list you are iterating over skips elements. Make a new list instead, or loop over a copy.

## Further reading and official documentation

- [Python tutorial: `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements) — includes `range()` and why it stops early.
- [Python tutorial: `while` statements](https://docs.python.org/3/tutorial/controlflow.html#while-statements).
- [Python tutorial: `break` and `continue`](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops).
- [Built-in function `range`](https://docs.python.org/3/library/stdtypes.html#range) — the reference entry.

## Small exploration tasks

1. Predict the output of `for i in range(2, 8, 2): print(i)`. Then look up the third argument of `range()` in the [documentation](https://docs.python.org/3/library/stdtypes.html#range) and confirm your answer.
2. Rewrite the rainfall example with a `while` loop over an index. Compare the two versions: which is easier to read, and why?
3. Add a line to the rainfall example that finds the largest daily value without using `max()`. Explain the logic you used.
4. Write a loop that prints only the even numbers from 1 to 10. Do it twice: once with `continue`, once without. Which version would you keep?
5. Make a `while` loop that never stops, run it, and interrupt it with Ctrl+C. Now fix it so it stops after five passes. What did you change?
