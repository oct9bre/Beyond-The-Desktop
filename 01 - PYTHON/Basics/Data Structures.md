# Data Structures

## What is it?

A **data structure** is a way of organising several values together. Python builds several into the language:

| Structure | Written as | Holds | Example |
|---|---|---|---|
| List | `[1, 2, 3]` | An ordered sequence, changeable | daily rainfall readings |
| Dictionary | `{"north": 2.1}` | Key → value pairs | a reading for each gauge |
| Tuple | `(12.5, 45.2)` | An ordered sequence, fixed | a longitude/latitude pair |
| Set | `{"north", "south"}` | Unique values, no order | the names of active sensors |

The structure you choose carries meaning. A list says "order matters". A dictionary says "I will look values up by name". A tuple says "this group belongs together and should not change shape". A set says "duplicates are meaningless here".

## Why does it exist?

Single variables do not scale. A month of readings would need thirty names, and every operation would have to mention all thirty. Structures let you handle the group as one thing, pass it to a function, and loop over it.

Different structures exist because different questions are asked of data. "What is the third reading?" is a list question. "What did the north gauge record?" is a dictionary question. "Which gauges reported?" is a set question. Choosing the right one makes the code say what you mean.

## What problem does it solve?

Structures turn a collection of unrelated values into a model of something. Once daily readings are a list, you can sum them, find the maximum, filter them, and plot them with the same few lines of code — no matter how many there are.

## How does it work?

### Lists

```python
rain = [12, 18, 5, 0]
print(rain[0])     # 12 — indexing starts at 0
print(rain[-1])    # 0  — negative indices count from the end
print(len(rain))   # 4

rain.append(7)     # adds to the end; returns None
print(rain[1:3])   # [18, 5] — slicing stops before index 3
```

`len()` gives the number of items. Slicing `a[start:end]` includes `start` and excludes `end`, the same rule as `range()`.

### Dictionaries

```python
gauges = {"north": 2.1, "south": 1.8}
print(gauges["north"])              # 2.1
print(gauges.get("east", 0.0))      # 0.0 — no error if the key is absent
gauges["south"] = 2.4               # update
gauges["east"] = 1.2                # add
```

Indexing a missing key with `gauges["east"]` raises a `KeyError`. `.get()` supplies a default instead. You can loop over `gauges.items()` to get both parts of each pair:

```python
for name, level in gauges.items():
    print(name, level)
```

### Tuples and sets

```python
coordinate = (12.5, 45.2)
lon, lat = coordinate        # unpacking

sensors = {"north", "south", "north"}
print(sensors)               # {'north', 'south'} — duplicates removed
```

A tuple cannot be reassigned item by item. Use it when the group should stay as a unit. Sets are useful for membership tests (`"north" in sensors`) and for removing duplicates.

### Lists and references

This one matters:

```python
a = [1, 2]
b = a
b.append(3)
print(a)   # [1, 2, 3]
```

`b = a` does not copy the list. Both names refer to the **same** list. To make a separate copy, use `b = list(a)` or `b = a.copy()`.

## Practical examples

A small record of a measurement campaign:

```python
readings = [2.1, 2.4, 1.9, 3.2]          # ordered in time
station = {"name": "Downstream", "unit": "m", "threshold": 2.0}
location = (45.2, 12.5)                  # latitude, longitude
reporting = {"Downstream", "Upstream"}   # unique station names

above = [value for value in readings if value > station["threshold"]]
print(station["name"], "had", len(above), "high readings")
```

That fourth line is a **list comprehension**: a compact way to build a new list by filtering an old one. Read it as "the list of `value` for each `value` in `readings` where the condition holds". It is optional syntax — a `for` loop with `append` would do the same thing. Use whichever you can explain clearly.

Notice that `station["threshold"]` gives a number with units implied by `station["unit"]`. The dictionary keeps related facts together so you do not have to pass three separate variables around.

## Common mistakes and misconceptions

- **Indexing from 0.** The first item is `[0]`, so `values[3]` is the fourth item. A common source of off-by-one errors.
- **Slicing stops early.** `values[1:3]` gives items at indices 1 and 2, not 3.
- **`append()` returns `None`.** Writing `values = values.append(4)` replaces your list with `None`. Just call `values.append(4)`.
- **Missing dictionary keys.** Prefer `.get(key, default)` when the key might not exist.
- **Assuming `a = b` copies.** For lists and dictionaries it shares the same object. Use `.copy()` when you need independence.
- **Using a list for lookups by name.** `if "north" in names` on a long list is slower and less clear than a dictionary keyed by name.
- **Mixing up tuples and lists.** `(1)` is just the number 1 in parentheses. A one-item tuple needs a trailing comma: `(1,)`.

## Further reading and official documentation

- [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html) — lists, dictionaries, tuples, sets, and list comprehensions.
- [Built-in types](https://docs.python.org/3/library/stdtypes.html) — the reference for all four structures and their methods.
- [Python glossary: mutable](https://docs.python.org/3/glossary.html#term-mutable) — explains why the `a = b` behaviour happens.

## Small exploration tasks

1. Predict, then check: what does `values = [1, 2, 3]; values[1:9]` return? Why does an out-of-range slice end not raise an error while `values[9]` does?
2. Create a dictionary of three gauges with numeric readings. Loop over `.items()` and print only those above 2.0. Write the same thing with a list comprehension and compare the two versions.
3. Build two lists `a` and `b` where `b = a`. Change `b` and observe `a`. Then rebuild them with `b = a.copy()` and repeat. Explain the difference in your own words.
4. Look up the `set` documentation and find the method that adds one item. Then find the difference between `add()` and `update()`. Write an example using each.
5. Store one day of hourly readings as a tuple, and a week of those days as a list of tuples. Write a loop that prints the total for each day. What does the tuple communicate that a list would not?
