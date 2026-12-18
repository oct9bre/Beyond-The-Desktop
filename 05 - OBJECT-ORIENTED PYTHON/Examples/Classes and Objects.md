# Classes and Objects

## What is it?

A **class** is a definition of a kind of thing: what data it holds and what it can do. An **object** (or **instance**) is one particular thing made from that definition.

```python
class Gauge:
    """A river gauge with a warning threshold."""

    def __init__(self, name, threshold_m):
        self.name = name
        self.threshold_m = threshold_m
        self.readings = []

    def add_reading(self, level_m):
        self.readings.append(level_m)

    def is_high(self, level_m):
        return level_m > self.threshold_m
```

Creating an instance calls the class like a function:

```python
north = Gauge("North", 2.0)
north.add_reading(2.4)
print(north.is_high(2.4))   # True
```

The data values (`name`, `threshold_m`, `readings`) are **attributes**. The functions inside the class (`add_reading`, `is_high`) are **methods**.

## Why does it exist?

Compare two ways of storing the same idea. Without a class you might write:

```python
gauge = {"name": "North", "threshold": 2.0, "readings": []}

def add_reading(gauge, level):
    gauge["readings"].append(level)

def is_high(gauge, level):
    return level > gauge["threshold"]
```

Every function takes the dictionary as its first argument. With two gauges you pass the correct dictionary every time, and the connection between "North" and its readings lives only in your head.

The class version attaches the behaviour to the thing itself. `north.add_reading(2.4)` cannot accidentally use another gauge's data. The object keeps its state together and exposes actions that make sense for it.

## What problem does it solve?

Classes help when:

- several things share the same structure and behaviour;
- each thing has its own state that should stay with it;
- you want a name for a concept that your program discusses.

They do not help much for a single set of values used once. A dictionary is simpler there. Knowing when *not* to use a class is part of understanding it.

## How does it work?

### `__init__` and `self`

`__init__` runs when you create an instance. Its job is to set initial attributes. It does not return a value — Python creates the object and passes it in.

`self` is that object. When you call `north.add_reading(2.4)`, Python calls `Gauge.add_reading(north, 2.4)` behind the scenes. `self` receives `north`. You have to write `self` as the first parameter of every instance method, but you do not pass it when calling the method.

The name `self` is a convention, not a keyword. Use it — other code expects it, and readers do too.

### Attributes belong to instances

Each call to `Gauge(...)` creates a fresh object with its own `readings` list:

```python
north = Gauge("North", 2.0)
south = Gauge("South", 1.8)

north.add_reading(2.4)
print(north.readings)   # [2.4]
print(south.readings)   # []
```

This is why `self.readings = []` is inside `__init__`. A list created once at class level would be shared by every instance — a classic and confusing bug.

### Methods use attributes

A method reads or changes the object's state:

```python
def summary(self):
    if not self.readings:
        return f"{self.name}: no readings yet"
    return (f"{self.name}: {len(self.readings)} readings, "
            f"maximum {max(self.readings)} m")
```

Two instances give two different summaries, with no extra arguments passed. The behaviour is the same; the state differs.

### A note on what comes later

Inheritance, properties, and special methods such as `__eq__` are useful in larger systems. They are not needed to understand the basic idea, so they are left to the [official tutorial](https://docs.python.org/3/tutorial/classes.html) and the [reading list](../Reading/Official%20Resources.md). Learn them when a program needs them.

## Practical examples

[`gauge.py`](<./gauge.py>) is a runnable version of the example above. Run it, then predict and check the output of this variation:

```python
north = Gauge("North", 2.0)
south = Gauge("South", 1.8)

for level in [1.7, 2.1, 2.4]:
    north.add_reading(level)
    if north.is_high(level):
        south.add_reading(level - 0.3)

print(north.summary())
print(south.summary())
```

`north` holds all three readings. `south` holds only the two derived from high levels. Two objects, one class, independent state.

Try changing the threshold on `south` after creation:

```python
south.threshold_m = 1.0
```

Attributes are ordinary names; you can reassign them. Whether you *should* depends on the rules you want your object to enforce. Later you may add methods that control changes, but start with the simple version.

## Common mistakes and misconceptions

- **Forgetting `self` in a method definition.** `def add_reading(level_m):` creates a method that receives the reading as `self` and no value for `level_m`. Calling it raises a `TypeError`.
- **Passing `self` when calling.** Write `north.add_reading(2.4)`, not `north.add_reading(north, 2.4)`. Python supplies the instance.
- **Mutable class attributes.** `readings = []` written directly in the class body is shared by all instances. Create per-instance data in `__init__`.
- **Expecting `__init__` to return something.** It initialises an existing object. Writing `return value` there is an error.
- **Using a class for one-off data.** If there is one item and no behaviour, a dictionary or a named tuple is clearer.
- **Thinking objects copy their inputs.** `self.data = data` stores a reference to the same list. Use `list(data)` if you need a separate copy.
- **Assuming every program must be object-oriented.** Use classes where they make the code clearer; use functions where they do.

## Further reading and official documentation

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html) — the official introduction, including `self`, inheritance, and class versus instance variables.
- [Python data model](https://docs.python.org/3/reference/datamodel.html) — precise definitions of classes, attributes, and special methods.
- [Python glossary: class](https://docs.python.org/3/glossary.html#term-class) and [instance](https://docs.python.org/3/glossary.html#term-instance).

## Small exploration tasks

1. Run `gauge.py`. Predict the output first. Change one threshold and run it again.
2. Create two `Gauge` objects, add readings only to one, and print both `.readings` lists. Explain why the second is empty.
3. Remove `self` from one method definition, run the file, and read the error. Restore it. What did the error tell you about how methods are called?
4. Add a method `clear(self)` that empties the readings list. Write it before looking at any solution.
5. Decide whether a class would help for each of these: a single CSV filename; ten sensors with calibration data and a `convert()` method; a list of three temperatures. Justify each answer.
