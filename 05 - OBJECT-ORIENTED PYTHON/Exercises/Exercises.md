# Object-Oriented Python Exercises

These check whether you understand what objects *do*, not just whether you can copy a class definition. Write your answers before opening the [separate solutions file](<./Solutions.md>).

References: [Classes and Objects](../Examples/Classes%20and%20Objects.md), [`gauge.py`](../Examples/gauge.py), and [How to Learn Independently](<../../00 - READ ME FIRST/How to Learn Independently.md>).

## 1. Predict the output

```python
class Counter:
    def __init__(self, start):
        self.value = start

    def step(self):
        self.value += 1
        return self.value

c = Counter(3)
print(c.step())
print(c.step())
print(c.value)
```

Write the three outputs before running. Explain why `c.value` equals the last printed value rather than `3`.

## 2. Explain `self`

In your own words:

- What is `self` when `north.add_reading(2.4)` runs?
- Why must it be the first parameter of a method?
- Why do you not pass it yourself?

Do not use the word "magic" in your answer — describe what actually happens.

## 3. Find both bugs

```python
class Gauge:
    def __init__(self, name):
        self.name = name

    def report(level):
        return f"{name}: {level} m"

north = Gauge("North")
print(north.report(2.1))
```

There are two mistakes in the method. Predict the error, then fix them and explain each fix.

## 4. Modify the example

Open [`gauge.py`](../Examples/gauge.py) and add a method `above_threshold(self)` that returns a **list** of this gauge's readings above its threshold. Then create a gauge, add five readings, and print the list.

Do not change the existing methods. Answer afterwards: why is this behaviour a method rather than a separate function taking a gauge?

## 5. Class, dictionary, or plain list?

For each case, choose a structure and justify the choice in one sentence:

1. One filename and one unit string used by a short script.
2. Ten sensors, each with its own calibration data and a `convert(raw)` operation.
3. Five flow values you want to sum once.

There is no single correct answer for every case — the reasoning is the point.

## 6. Research a special method

Look up `__repr__` in the [Python data model](https://docs.python.org/3/reference/datamodel.html). Add it to the `Counter` class from exercise 1 so that `print(c)` shows `Counter(5)` when `c.value` is 5.

Explain why defining `__repr__` also changes `print(c)`, even though you did not define `__str__`. This is a documentation-reading task — use the official reference, not a blog.

## 7. Trace class and instance attributes

```python
class Station:
    network = "national"

a = Station()
b = Station()
a.network = "regional"

print(a.network)
print(b.network)
print(Station.network)
```

Predict all three lines. Then explain where each `network` value is stored. What would change if `a.readings.append(1)` used a list defined at class level instead?

## Check yourself

Before opening the solutions, can you:

- Say what `__init__` does and when it runs?
- Explain why two instances have different attribute values?
- Recognise a method that forgot `self`?
- Say when a dictionary would be a better choice than a class?

If one is shaky, reread the relevant part of the guide and try the exercise again.
