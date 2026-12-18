# Python Exercises

Short tasks that check understanding rather than typing speed. Work through them in order, but skip any that feel repetitive.

**No answers here.** Solutions and explanations are in a [separate file](<./Solutions.md>). Try each task before opening it. For the "predict" tasks, write your answer down *before* running the code — otherwise you are only checking what you just saw.

Useful references: [Basics](../Basics/) guides, [examples](../Examples/), and [How to Learn Independently](<../../00 - READ ME FIRST/How to Learn Independently.md>).

## 1. Predict the output

```python
x = 3
y = "3"
print(x + x)
print(y + y)
print(type(x), type(y))
```

Write all three lines of output before running the code. Explain why `+` behaves differently in the second line.

## 2. Explain the types

In your own words, describe the difference between `2`, `2.0`, `"2"`, and `True`. For each one, suggest a kind of measurement data where it might appear. Then answer: why does Python need to know the difference at all?

## 3. Find the bug

```python
level = 2.5
threshold = 2.0
if level = threshold:
    print("At threshold")
else:
    print("Not at threshold")
```

What happens when you run this? What single character is wrong, and why does that character matter here?

## 4. Range boundaries

```python
for i in range(1, 5):
    print(i)
```

Predict the output. Then change the code so it prints `1, 2, 3, 4, 5`. Finally, make it print `5, 4, 3, 2, 1`. Use the [documentation for `range()`](https://docs.python.org/3/library/stdtypes.html#range) if you need to find the third argument.

## 5. Modify the guessing game

Open [`02_guessing_game.py`](<../Examples/02_guessing_game.py>). Change it so that when the player guesses correctly, it also prints how many **wrong** guesses came before the correct one. Do not add a new counter variable if you can work it out from `attempt`.

## 6. Explore the documentation

Find a string method that removes whitespace from both ends of a string. Use the [official string documentation](https://docs.python.org/3/library/stdtypes.html#string-methods) — search with Ctrl+F rather than reading the whole page.

Apply it to `"  rain  "` and print the result. Then answer: why is that method different from `"  rain  ".replace(" ", "")`?

## 7. Write a function

Write `celsius_to_fahrenheit(celsius)` using the formula `celsius * 9 / 5 + 32`. Test it with `0`, `20`, and `100`. Then write a loop that calls it for every value in `[0, 10, 20, 30, 100]` and prints each result. Add a docstring that says what the function returns.

## 8. Compare two approaches

Here is a task done with `while`:

```python
n = 1
while n <= 5:
    print(n * n)
    n = n + 1
```

Write the same task with a `for` loop. Run both. Which version would you keep in a real program, and what makes you say so? Give a reason about readability or the chance of a mistake, not just personal preference.

## 9. Trace a dictionary

Predict the final output, then run the code:

```python
totals = {"north": 0, "south": 0}
readings = [("north", 2), ("south", 3), ("north", 4)]

for station, value in readings:
    totals[station] = totals[station] + value

print(totals)
```

Explain what happens on the third iteration. Then add `("west", 5)` to `readings` and read the error. Which line fails? How would you change it so a new station starts from zero automatically?

## 10. Diagnose an error

```python
values = [10, 20, 30]
print(values[3])
```

Give the exact error type and message, say why it happens, and provide two different fixes that each make sense for a different intention.

## 11. Read unfamiliar syntax

This line builds a list without an explicit loop:

```python
high = [value for value in readings if value > 10]
```

Rewrite it as an ordinary `for` loop that produces the same result. In your own words, what does each of the three parts of the comprehension do? This syntax is called a **list comprehension**; the [official tutorial](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions) has more examples.

## Check yourself

Before opening the solutions, can you:

- Explain why `+` means different things for numbers and text?
- Say where a traceback tells you the error type, and where it tells you the location?
- Write a loop that accumulates a running total?
- Say why `range(1, 5)` does not print 5?

If any answer is shaky, revisit the matching guide first. Struggling briefly is more useful than confirming an answer too early.
