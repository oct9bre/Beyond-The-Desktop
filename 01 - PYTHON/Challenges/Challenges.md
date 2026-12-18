# Python Challenges

Larger tasks with a goal and constraints, but no answers. These are meant to take longer than the exercises: you will have to decide how to structure the code, not just fill in one line.

Pick one that interests you. You do not need to finish all four.

**Working rules**

- Write your own code. Use the guides and official docs as references, not as source text to copy.
- When something fails, read the error before editing. Change one thing at a time.
- Write down the decisions you made: why a function exists, why you chose a list over a dictionary, what a variable means.
- If you look up a new construct, make sure you can say what it does before keeping it.

## Challenge 1 — Rainfall summary

**Objective.** Write a program that takes a list of daily rainfall readings in millimetres and prints a short summary: number of days, total, mean, largest reading, and how many days exceeded a threshold.

**Constraints**

- Store the readings in one list; do not give each day its own variable.
- Use at least two functions, each with a name that says what it does.
- The threshold must be a single value you can change in one place.
- No external libraries — use `sum()`, `len()`, `max()`, loops, and your own code.

**Questions to answer in your notes**

- What is each function responsible for? Does any function both calculate and print?
- What should happen if the list is empty? Test it.
- If you changed the threshold, how many lines would you edit?

**Done when** the program prints a readable summary, works for lists of different lengths, and you can explain every function without looking at the code.

## Challenge 2 — Unit converter

**Objective.** Build a small converter that accepts a number and converts between Celsius and Fahrenheit, or between metres and feet. The user should be able to do several conversions in one run and type `q` to quit.

**Constraints**

- One function per conversion. Each returns a value; none prints the result.
- A loop keeps the program running until the user quits.
- Text input must not crash the program. This is the point where you will need `try` and `except` — read the official [errors tutorial](https://docs.python.org/3/tutorial/errors.html) section on handling exceptions before adding it.
- Print results with their units so nobody has to guess what `68.0` means.

**Questions to answer in your notes**

- What does `float("abc")` do, and what does `except ValueError` catch?
- Where does your program decide whether to stop: inside the loop or after it?
- Which type does `input()` always return, and where do you convert it?

**Done when** you can run several conversions, type an invalid value and recover, and quit cleanly.

## Challenge 3 — Gauge log

**Objective.** You have readings shaped like this:

```python
readings = [
    {"station": "north", "level_m": 2.1, "hour": 6},
    {"station": "south", "level_m": 1.8, "hour": 6},
    {"station": "north", "level_m": 2.6, "hour": 7},
]
```

Print a report showing, for each station, how many readings it has, its highest level, and the number of readings above 2.0 m.

**Constraints**

- Do not hard-code station names. If you add a reading for a new station, the report must include it with no code changes.
- Use a dictionary to accumulate results per station, and `.get()` for values that may not exist yet.
- Keep filtering, accumulating, and printing in separate steps.

**Questions to answer in your notes**

- Why is a dictionary a better fit here than a list of lists?
- What happens if a station has no readings above the threshold?
- How would you change the report to use millimetres instead of metres?

**Done when** adding a third station to `readings` changes the output without changing the code.

## Challenge 4 — Debug mission

**Objective.** This program is supposed to print the sum of readings above 2 and then the largest reading. It raises two different errors. Find and fix them **one at a time**, using the method in [Reading Errors](../Basics/Reading%20Errors.md).

```python
def total_above(values, limit):
    """Add up the readings strictly greater than limit."""
    total = 0
    for value in values:
        if value > limit:
            total = total + values
    return total

readings = [1, 3, 5, 2]
print("Total above 2:", total_above(readings, 2))
print("Largest reading:", readings[len(readings)])
```

**Constraints**

- Do not rewrite the program from scratch. Fix the smallest thing, run it, then find the next error.
- For each error, write down the exact last line of the traceback and the assumption that was wrong.
- After both fixes, check that the printed numbers are actually right. A program that runs can still give a wrong answer.

**Done when** the output is correct and you can explain why each original line failed. If you want a third task, make the function handle an empty list sensibly.

## If you get stuck

1. State the problem in one precise sentence.
2. Reduce it to the smallest program that shows it.
3. Read the docs for the function or construct involved.
4. Ask for help with your exact error message and smallest example — see [How to Learn Independently](<../../00 - READ ME FIRST/How to Learn Independently.md>).

There are no solution files for these challenges on purpose. Once you have finished one, the best next step is to improve it: add a feature, remove a repetitive part, or explain it to someone else.
