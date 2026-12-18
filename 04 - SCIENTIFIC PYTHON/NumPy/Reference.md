# NumPy Cheat Sheet — Data Analyst, Hydrology & Engineering Reference

The array engine underneath pandas — worth knowing directly for anything numerical: stats, linear algebra, simulations, and speed-critical operations pandas doesn't cover well. Written against NumPy 2.x; anything renamed by the NumPy 2 release is flagged rather than taught.

---

## 1. Setup

```python
import numpy as np
```

---

## 2. Array Creation

```python
np.array([1, 2, 3])
np.array([[1, 2], [3, 4]])                  # 2D array
np.zeros((3, 4))
np.ones((2, 3))
np.full((2, 2), 7)
np.eye(3)                                   # identity matrix
np.arange(0, 10, 2)                         # like range(), but returns array
np.linspace(0, 1, 5)                        # 5 evenly spaced points between 0 and 1
np.empty((2, 2))                            # uninitialized (fast, garbage values)
np.array([1, 2, 3], dtype=np.float64)       # explicit dtype

# From existing data
np.array(df['discharge'])                   # from pandas Series
arr.astype(np.int32)                        # cast dtype
```

---

## 3. Array Attributes & Inspection

```python
arr.shape          # dimensions, e.g. (100, 3)
arr.ndim           # number of dimensions
arr.size            # total element count
arr.dtype           # data type
arr.itemsize        # bytes per element
arr.nbytes          # total memory
```

---

## 4. Indexing & Slicing

```python
arr[0]              # first element
arr[-1]             # last element
arr[2:5]            # slice
arr[::2]            # every other element
arr[::-1]           # reversed

# 2D
arr[1, 2]           # row 1, col 2
arr[1, :]           # entire row 1
arr[:, 2]           # entire column 2
arr[0:2, 0:2]       # sub-matrix

# Boolean masking (very common in analyst work)
arr[arr > 50]
arr[(arr > 10) & (arr < 100)]               # use & | ~, not and/or, with parentheses

# Fancy indexing (index with a list/array of positions)
arr[[0, 2, 4]]
arr[np.array([True, False, True])]

# np.where — get indices matching a condition, or conditional replace
np.where(arr > 50)                          # returns indices
np.where(arr > 50, 1, 0)                    # conditional replace, elementwise
```

**Gotcha:** basic slicing (`arr[2:5]`) returns a **view** (shares memory — editing it edits the original). Fancy/boolean indexing (`arr[[0,2,4]]`) returns a **copy**. Use `.copy()` explicitly when you need an independent array.

---

## 5. Reshaping

```python
arr.reshape(3, 4)          # returns a view when possible
arr.reshape(-1, 1)         # -1 means "infer this dimension"
arr.flatten()              # always returns a copy, 1D
arr.ravel()                # returns a view when possible, 1D (faster than flatten)
arr.T                      # transpose
arr.swapaxes(0, 1)

np.concatenate([a, b])              # join along existing axis
np.stack([a, b])                    # join along new axis
np.vstack([a, b])                   # stack vertically (row-wise)
np.hstack([a, b])                   # stack horizontally (column-wise)
np.split(arr, 3)                    # split into 3 equal parts
```

---

## 6. Math Operations

```python
a + b                # elementwise addition
a - b
a * b                # elementwise multiply (NOT matrix multiply)
a / b
a ** 2
np.sqrt(a)
np.exp(a)
np.log(a)
np.abs(a)
np.round(a, 2)

# Scalar broadcasts to every element
a * 10
a - a.mean()
```

**Broadcasting rule:** operations between arrays of different shapes work if, comparing shapes from the right, each dimension is either equal, or one of them is 1. `(100, 3) + (3,)` broadcasts fine — the `(3,)` applies to every row. `(100, 3) + (100,)` does not, without reshaping to `(100, 1)`.

---

## 7. Aggregations

```python
arr.sum()
arr.mean()
arr.std()
arr.var()
arr.min()
arr.max()
arr.argmin()          # index of min
arr.argmax()          # index of max
np.median(arr)
np.percentile(arr, 90)

# Along an axis (axis=0 -> collapse rows / per-column result, axis=1 -> per-row result)
arr.sum(axis=0)
arr.mean(axis=1)

# NaN-aware versions (ignore missing values instead of propagating NaN)
np.nansum(arr)
np.nanmean(arr)
np.nanstd(arr)
np.isnan(arr).sum()
```

---

## 8. Sorting & Searching

```python
np.sort(arr)                    # returns sorted copy
arr.sort()                      # sorts in place
np.argsort(arr)                 # indices that would sort the array
np.unique(arr)                  # sorted unique values
np.unique(arr, return_counts=True)   # values + how many of each
np.searchsorted(sorted_arr, 5)  # index where 5 would be inserted to keep order
```

---

## 9. Linear Algebra

Relevant for hydraulic network solving, regression, and anything matrix-based.

```python
A @ B                    # matrix multiplication (preferred syntax)
np.matmul(A, B)          # same as @
np.dot(A, B)             # matrix or vector dot product

A.T                       # transpose
np.linalg.inv(A)          # matrix inverse
np.linalg.det(A)          # determinant
np.linalg.solve(A, b)     # solve Ax = b directly (faster & more stable than computing inv(A) @ b)
np.linalg.eig(A)          # eigenvalues/eigenvectors
np.linalg.norm(v)         # vector magnitude / L2 norm
np.linalg.lstsq(A, b, rcond=None)   # least-squares solution (regression fits)
```

**Tip:** for solving linear systems (e.g. flow-balance equations across a pipe network), use `np.linalg.solve(A, b)` rather than `np.linalg.inv(A) @ b` — it's faster and numerically more stable.

---

## 10. Random Number Generation

Modern NumPy (1.17+) uses the `Generator` API instead of the legacy global `np.random.seed()` — prefer it for reproducibility and correctness.

```python
rng = np.random.default_rng(seed=42)

rng.random(5)                     # 5 floats in [0, 1)
rng.integers(0, 100, size=10)     # 10 random ints in [0, 100)
rng.normal(loc=0, scale=1, size=100)     # normal distribution
rng.uniform(0, 10, size=100)
rng.choice(['A', 'B', 'C'], size=5)      # random sample from a list
rng.shuffle(arr)                          # in-place shuffle
```

---

## 11. Set-like Operations

```python
np.intersect1d(a, b)
np.union1d(a, b)
np.setdiff1d(a, b)          # in a but not in b
np.isin(a, b)               # boolean: is each element of a in b?
```

**Gotcha:** `np.in1d` was removed in NumPy 2.0 — `np.isin` is the replacement
and returns the same boolean mask. `np.intersect1d(..., return_indices=True)`
gives you the positions, not just the values.

---

## 12. Handling Missing / Invalid Values

```python
np.isnan(arr)
np.isinf(arr)
np.isfinite(arr)
arr[~np.isnan(arr)]                  # drop NaNs
np.nan_to_num(arr, nan=0.0)          # replace NaN/inf with numbers
```

---

## 13. Performance & Best Practices

- **Vectorize everything.** A NumPy operation on a whole array is implemented in C — a Python `for` loop over array elements throws away nearly all of that speed.
- **Views vs. copies matter for memory and bugs.** Slicing shares memory with the original; reshaping/fancy-indexing sometimes doesn't. When unsure, check with `arr.base is None` (an independent array has `base is None`).
- **Preallocate arrays** (`np.zeros(n)`) instead of growing a Python list and converting at the end, when the final size is known.
- **Use the right dtype.** `float32` instead of `float64` halves memory for large arrays if you don't need double precision. Integer overflow is silent in NumPy fixed-width types — `np.int8` wraps around past 127.
- **Avoid `np.append` in loops** — it copies the entire array every call. Build a list and convert once, or preallocate.
- **`@` for matrix multiply, `*` for elementwise** — mixing these up is one of the most common NumPy bugs.

---

## 14. Common Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| Editing a slice changes the original array | Slicing returns a view, not a copy | Use `.copy()` if you need independence |
| `*` gives wrong-shaped or wrong-value result for matrices | `*` is elementwise, not matrix multiply | Use `@` or `np.matmul` |
| Integer array silently wraps/overflows | Fixed-width integer dtype (e.g. `int8`) overflowed | Use a wider dtype (`int64`) or `float` |
| `arr == np.nan` always `False` | NaN never equals itself | Use `np.isnan(arr)` |
| Shape mismatch error on `a + b` | Broadcasting rules not satisfied | Reshape one array, e.g. `a.reshape(-1, 1)` |
| Random results differ between runs despite "reproducible" code | Used legacy `np.random.seed()` inconsistently, or created a new default_rng each call | Create one `rng = np.random.default_rng(seed)` and reuse it |
| `AttributeError: module 'numpy' has no attribute 'in1d'` | `np.in1d` removed in NumPy 2.0 | Use `np.isin(a, b)` |
| `AttributeError` on `np.trapz`, `np.product`, `np.NaN`, `np.float_` | All removed in NumPy 2.0 | `np.trapezoid`, `np.prod`, `np.nan`, `np.float64` |
| A NumPy-1-era tutorial's `copy=False` silently clones | NumPy 2 changed `copy` semantics to a tri-state `True/False/None` | Pass `copy=None` when a copy is allowed but not required |

---

## 16. Hydraulics Moves

Pure-NumPy versions of the calculations that come up in open-channel and
flood-hydrology work. Units are annotated in every line: Q in m3/s, A in m2,
R and h in m, S in m/m.

```python
# Manning's equation — trapezoidal channel, SI throughout
# Q = (1/n) * A * R**(2/3) * S**(1/2)
n = 0.030      # Manning roughness (s/m^(1/3)) — vegetated earth channel
b = 6.0        # bed width (m)
z = 1.5        # side slope, horizontal:vertical
h = 1.2        # flow depth (m)
S = 0.0015     # longitudinal slope (m/m)

A = h * (b + z * h)                          # -> 9.36 m2
P = b + 2 * h * np.sqrt(1 + z**2)            # -> 10.327 m  wetted perimeter
R = A / P                                    # -> 0.9064 m  hydraulic radius
Q = (1 / n) * A * R**(2/3) * np.sqrt(S)      # -> 11.32 m3/s
```

```python
# Normal depth: invert Manning by scanning h and interpolating Q(h) = Q_target
# Q(h) is monotonic for a prismatic channel, so a grid + interp is safe
h_grid = np.linspace(0.05, 3.0, 400)
A_g = h_grid * (b + z * h_grid)
R_g = A_g / (b + 2 * h_grid * np.sqrt(1 + z**2))
Q_g = (1 / n) * A_g * R_g**(2/3) * np.sqrt(S)
h_n = np.interp(11.32, Q_g, h_grid)          # -> 1.2 m
```

```python
# Rating curve: Q = a * h**bb fitted as a straight line in log-log space
h_obs = np.array([0.42, 0.68, 0.95, 1.30, 1.72, 2.15, 2.60, 3.05])   # m
q_obs = np.array([0.35, 1.10, 2.40, 5.10, 9.80, 16.4, 24.9, 35.6])   # m3/s
bb, log_a = np.polyfit(np.log(h_obs), np.log(q_obs), 1)
a = np.exp(log_a)                            # -> 2.704
q_fit = a * h_obs**bb                        # -> [0.36, 1.10, 2.40, 4.99, 9.60, 16.17, 25.21, 36.60]
r2 = np.corrcoef(np.log(q_obs), np.log(q_fit))[0, 1]**2          # -> 0.9999
q_150 = a * 1.5**bb                          # -> 6.97 m3/s at h = 1.5 m
```

```python
# Unit-hydrograph convolution: effective rainfall (mm/h) x unit hydrograph
rain = np.array([0, 10, 25, 12, 3, 0, 0])            # mm/h excess
uh   = np.array([0, 2, 6, 9, 7, 4, 2, 1, 0]) / 10    # m3/s per mm
q_conv = np.convolve(rain, uh)[:len(rain)]           # -> [0, 0, 2, 11, 26.4, 37.3, 34.1]
q_peak = q_conv.max()                                # -> 37.3 m3/s
t_peak = int(q_conv.argmax())                        # -> 5 (hours from start)
```

```python
# Flow-duration curve: sort descending, pair with exceedance probability
q_daily = np.array([0.8, 1.2, 3.4, 0.4, 6.1, 2.2, 0.9, 11.5, 1.7, 0.6])   # m3/s
q_sorted = np.sort(q_daily)[::-1]
exceedance = np.arange(1, len(q_sorted) + 1) / (len(q_sorted) + 1) * 100   # %
q10 = np.interp(10, exceedance, q_sorted)            # -> 10.96 m3/s  (high flow)
q90 = np.interp(90, exceedance, q_sorted)            # -> 0.42 m3/s   (low flow)
```

```python
# Annual maxima from a datetime64 daily series (rng-seeded: reproducible)
dates = np.arange('2019-01-01', '2025-01-01', dtype='datetime64[D]')
rng = np.random.default_rng(7)
q_ts = 2 + 3 * np.sin(np.arange(len(dates)) / 58) + rng.gamma(2, 0.6, len(dates))
years = dates.astype('datetime64[Y]')
amax = np.array([q_ts[years == y].max() for y in np.unique(years)])
# -> 6 years, [8.22, 8.84, 9.01, 8.85, 9.40, 9.39] m3/s
```

```python
# Hydrograph volume: integrate Q(t) with trapezoid, hours -> seconds
t_h = np.arange(0, 25, 1.0)                          # hours
q_h = 40 * np.exp(-((t_h - 6)**2) / 8) + 5           # m3/s
volume_m3 = np.trapezoid(q_h, t_h) * 3600            # -> 1_152_739 m3
volume_hm3 = volume_m3 / 1e6                         # -> 1.153 hm3
```

**Note:** `np.trapz` is gone in NumPy 2 — `np.trapezoid` is the same function
under the new name. `np.convolve` returns length `len(a) + len(b) - 1`; slice to
the time axis you actually want.

---

## 17. Time Series in NumPy

NumPy's `datetime64` is the layer under pandas' timestamps — useful when you
need speed or when pandas is overkill.

```python
dates = np.arange('2024-01-01', '2024-01-11', dtype='datetime64[D]')
dates[0]                                      # -> np.datetime64('2024-01-01')
dates.astype('datetime64[M]')                 # month granularity
dates.astype('datetime64[Y]')                 # year granularity
dates[0] + np.timedelta64(30, 'D')            # -> 2024-01-31
np.datetime_as_string(dates[0], unit='D')     # -> '2024-01-01'
```

```python
# Monthly sums without pandas: find month boundaries, reduceat
dates = np.arange('2024-01-01', '2025-01-01', dtype='datetime64[D]')
rng = np.random.default_rng(0)
rain = rng.gamma(2, 4, len(dates))            # mm/day
months = dates.astype('datetime64[M]')
starts = np.flatnonzero(np.r_[True, months[1:] != months[:-1]])
monthly_mm = np.add.reduceat(rain, starts)    # -> 12 values, one sum per month
```

```python
# Detect gaps in a daily record: diff > 1 day means missing days
obs = np.delete(dates, [3, 4, 30])            # drop 3 days to simulate gaps
step_days = np.diff(obs).astype(int)          # -> mostly 1, 3 at the gap
bad = np.flatnonzero(step_days > 1)           # -> positions where a gap starts
missing = step_days[bad] - 1                  # -> how many days are missing
```

```python
# Sub-daily timestamps, durations as a number
t = np.array(['2024-03-01T06:00', '2024-03-01T12:00'], dtype='datetime64[m]')
(t[1] - t[0]) / np.timedelta64(1, 'h')        # -> 6.0 hours
t + np.timedelta64(90, 'm')                   # -> 06:00 -> 07:30, 12:00 -> 13:30
```

**Gotcha:** `np.datetime64` has no timezone. For local vs UTC hydrology
timestamps, localise in pandas or store UTC explicitly and convert on display.

---

## 18. Fast Recall Block

```python
arr = np.array(df['col'])                      # pandas Series -> array
arr.reshape(-1, 1)                             # column vector for sklearn etc.
arr[(arr > 0) & (arr < 100)]                   # boolean filter
np.where(arr > threshold, 1, 0)                # conditional flag
arr.mean(axis=0), arr.std(axis=0)              # per-column stats
np.linalg.solve(A, b)                          # solve linear system
rng = np.random.default_rng(42); rng.normal(size=1000)   # reproducible random draw
np.nanmean(arr)                                # mean ignoring NaNs
```
