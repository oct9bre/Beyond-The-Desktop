# NumPy Arrays

## What is it?

A NumPy **array** (`ndarray`) is a grid of values of the same type, stored compactly in memory. It looks like a list, but the similarity ends at the surface:

```python
import numpy as np

values = [1, 2, 3]              # Python list
array = np.array([1, 2, 3])     # NumPy array
```

A list can hold a number, a string, and another list in the same place. An array holds one kind of value — usually a number — which lets NumPy store it contiguously and operate on it as a unit.

## Why does it exist?

Python lists are general-purpose containers. That generality costs speed: adding two lists element by element requires a loop written in Python, which checks the type of each item on every pass. NumPy moves that work into compiled code and applies operations to the whole array at once. This is called **vectorisation**.

The other reason is notation. `a + b` for two arrays means "add matching elements", which is how you naturally describe the calculation. A list comprehension would describe the mechanism instead of the idea.

## What problem does it solve?

A hydrological analysis may involve thousands of discharge values and a calculation for each one. With lists you write a loop and hope no index is off. With arrays you write one expression, NumPy handles every element, and the result is an array you can inspect or pass on.

The practical benefit is not just speed. It is that the code says what you are computing, not how to step through the data.

## How does it work?

### Creating and inspecting

```python
import numpy as np

ams = np.array([120, 145, 132, 167, 151], dtype=float)

print(ams.shape)   # (5,) — one dimension with five items
print(ams.dtype)   # float64
print(ams[0])      # 120.0
print(ams[1:3])    # [145. 132.]
```

`shape` is a tuple giving the size of each dimension. `dtype` is the type of the elements. Indexing and slicing work like lists, with indices starting at 0.

Two dimensions work similarly:

```python
grid = np.array([[1, 2], [3, 4]])
print(grid[0, 1])   # 2 — row 0, column 1
print(grid[:, 0])   # [1 3] — every row, column 0
```

`np.arange(5)` gives `0, 1, 2, 3, 4` and `np.linspace(0, 1, 5)` gives five evenly spaced values from 0 to 1. Use them when you need indices or a regular sequence.

### Operations on whole arrays

```python
ams = np.array([120, 145, 132, 167, 151], dtype=float)

print(ams.mean())       # arithmetic mean
print(ams.max())        # largest value
print(ams.std())        # standard deviation

above_150 = ams[ams > 150]   # boolean mask selects matching values
print(above_150)             # [167. 151.]
```

`ams > 150` produces an array of booleans. Using it inside `[]` keeps only the values where the mask is `True`. This pattern — compare, then select — appears constantly in data work.

Arithmetic applies element by element:

```python
print(ams * 2)         # double every value
print(ams - ams.mean())  # deviation of each value from the mean
```

The second line uses **broadcasting**: NumPy stretches the single mean value across every element so the subtraction makes sense. Broadcasting has precise rules; start with the common case of a scalar against an array, and read the [official guide](https://numpy.org/doc/stable/user/basics.broadcasting.html) when shapes differ.

### `*` is not matrix multiplication

For arrays, `*` multiplies matching elements. Matrix multiplication is a different operation:

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(a * b)   # element-wise: [[ 5 12], [21 32]]
print(a @ b)   # matrix product: [[19 22], [43 50]]
```

Confusing the two produces plausible-looking wrong numbers. This is exactly the kind of error that a debugger cannot find for you — you have to know the meaning of the operator.

## Practical examples

A small annual maximum series, summarised without a single explicit loop:

```python
import numpy as np

ams = np.array([120.0, 145.0, 132.0, 167.0, 151.0])

print("Mean:", ams.mean())
print("Maximum:", ams.max())
print("Count above 150:", np.count_nonzero(ams > 150))
print("Deviations from mean:", ams - ams.mean())
```

`np.count_nonzero` counts the `True` values in the mask. Every line states a question about the data directly.

Now change `ams` to contain twelve values instead of five. No other line needs to change. That property — the code not caring how much data there is — is why arrays are worth learning.

## Common mistakes and misconceptions

- **Treating an array like a list.** `+` on lists joins them; `+` on numeric arrays adds elements. Know which type you hold with `type()` or `arr.shape`.
- **Using `*` for matrix multiplication.** Use `@` or `np.matmul`.
- **Assuming `b = a` copies.** Like lists, arrays are objects. Use `b = a.copy()` when you need independent data. Some operations return *views* that share memory; the [NumPy copying guide](https://numpy.org/doc/stable/user/basics.copies.html) explains the details.
- **Forgetting that dtype matters.** An integer array cannot hold `1.5` without truncation on assignment. Create it with `dtype=float` when you expect fractions.
- **Mixing up axis numbers.** In a 2D array, `axis=0` works down rows and `axis=1` across columns. Check with a tiny array before applying it to real data.
- **Thinking vectorisation means no thinking.** It removes the loop, not the need to check that the operation is the one you meant.

## Further reading and official documentation

- [NumPy: the absolute basics](https://numpy.org/doc/stable/user/basics.html) — creation, indexing, and operations.
- [NumPy: what is NumPy?](https://numpy.org/doc/stable/user/whatisnumpy.html) — the official overview.
- [NumPy: broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) — the rules for combining different shapes.
- [`numpy.array` reference](https://numpy.org/doc/stable/reference/generated/numpy.array.html) — exact parameters.

## Small exploration tasks

1. Create `a = np.array([1, 2, 3])`. Predict the results of `a + 10`, `a * a`, and `a > 2`. Run them and explain any surprise.
2. Build a 2D array with three rows and two columns. Predict the shape of `grid[:, 1]` and `grid[1, :]`. Check with `print`.
3. Take the annual maximum example and replace the mean with the median. Look up `np.median` in the [reference](https://numpy.org/doc/stable/reference/routines.statistics.html) and compare the two numbers.
4. Make `b = a` and then `b = a.copy()`. Change one element of each copy and observe what happens to `a`. Explain the difference in your own words.
5. Read the broadcasting guide and predict the shape of `np.ones((3, 1)) + np.ones((1, 4))` before running it.
