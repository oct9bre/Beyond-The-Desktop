# Solutions

Each answer explains the reasoning. A different implementation is fine if you can explain why it works.

## 1. Predict the output

```
4
5
5
```

`c = Counter(3)` calls `__init__`, setting `c.value = 3`. Each `step()` increases that same attribute by one and returns it. The third print reads the attribute directly, so it shows the value left by the second call — `5`, not the original `3`. This is **state**: the object remembers what happened to it.

## 2. Explain `self`

`self` is the particular object the method was called on — here, `north`. Python calls `Gauge.add_reading(north, 2.4)` when you write `north.add_reading(2.4)`, so the first parameter receives the instance automatically. It must be first because that is where Python places the instance. You do not pass it because the expression before the dot already says which object to use.

## 3. Find both bugs

The error is `TypeError: report() takes 1 positional argument but 2 were given`. Two fixes:

```python
def report(self, level):
    return f"{self.name}: {level} m"
```

First, `report` needs `self` as its first parameter, or the instance is passed into `level` and the explicit argument has nowhere to go. Second, `name` is not a local variable; it is an attribute, so it must be read as `self.name`. The error reported only the first problem — fixing it reveals the second. That is normal: errors can hide one another.

## 4. Modify the example

```python
def above_threshold(self):
    """Return this gauge's readings above its threshold."""
    return [level for level in self.readings
            if level > self.threshold_m]
```

An ordinary loop with `append` works equally well. It belongs as a method because the question is about *this gauge's* data and *this gauge's* threshold. A separate function would need both passed in, recreating the pattern the class was meant to remove.

## 5. Class, dictionary, or plain list?

1. **Dictionary** (or two variables). There is one item and no behaviour. A class would add structure without benefit.
2. **Class.** Ten sensors share the same data layout and operation, and each needs its own state. `sensor.convert(raw)` makes the relationship clear.
3. **List or NumPy array.** The values are one collection and the calculation is a single operation. There is no persistent state and no behaviour to attach.

The pattern: use a class when you repeatedly say "this thing knows its own data and can do these actions". Otherwise prefer the simpler structure.

## 6. Research a special method

```python
def __repr__(self):
    return f"Counter({self.value})"
```

The data model reference says that `repr()` produces an "official" string representation and that `print()` uses `str()`. When a class defines `__repr__` but not `__str__`, Python falls back to `__repr__` for `str()`. That is why `print(c)` shows your text. Defining both is common when the two should differ — a display string for users and a precise one for developers.

## 7. Trace class and instance attributes

```
regional
national
national
```

`network = "national"` lives on the **class**. Assigning `a.network = "regional"` creates an **instance attribute** on `a` that hides the class value. `b` and the class still see `"national"`.

If `readings = []` were defined on the class and `a.readings.append(1)` were used, the list would be shared by every instance. Both `a.readings` and `b.readings` would contain `1`. Defining `self.readings = []` in `__init__` avoids this because each instance gets its own list.
