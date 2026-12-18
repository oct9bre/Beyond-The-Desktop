# SciPy Cheat Sheet — Data Analyst, Hydrology & Engineering Reference

The scientific toolbox that sits on top of NumPy: integration, interpolation, optimisation, statistics, signal processing, spatial queries. Everything here takes arrays and returns arrays, so the NumPy habits carry over directly. Written against SciPy 1.18 / NumPy 2.x; the legacy names (`interp1d`, `trapz`) are flagged rather than taught.

---

## 1. Setup

```python
import numpy as np
from scipy import integrate, interpolate, optimize, stats, signal, spatial, linalg, sparse, fft, constants
from scipy import special

rng = np.random.default_rng(0)      # reproducible random data
```

SciPy is organised into submodules. Import the submodule, not the whole package — `import scipy` alone gives you almost nothing.

---

## 2. Constants & Units

```python
from scipy import constants as C

C.g                 # 9.80665      standard gravity, m/s^2
C.pi                # 3.14159...
C.R                 # 8.314462     gas constant, J/(mol*K)
C.N_A               # 6.022e23     Avogadro
C.atmosphere        # 101325.0     Pa
C.bar               # 100000.0     Pa
C.psi               # 6894.757     Pa
C.foot              # 0.3048       m
C.inch              # 0.0254       m
C.hectare           # 10000.0      m^2
C.liter             # 0.001        m^3
C.gallon            # 0.003785     m^3  (US liquid gallon)
C.degree            # 0.0174533    radians

C.convert_temperature(20, "C", "K")     # 293.15
```

Use these instead of retyping `9.81` in five files. One typo in a constant is a silent wrong answer, not an error.

---

## 3. Special Functions

```python
from scipy import special

special.erf(1.0)                    # 0.8427   error function (normal CDF without the 1/2)
special.gamma(5.0)                  # 24.0     (4!)
special.beta(2.0, 3.0)              # 0.0833
special.expit(0.0)                  # 0.5      logistic: 1/(1+exp(-x)), numerically safe
special.logsumexp([1000, 1001])     # 1001.31  sum of exponentials without overflow
special.comb(10, 3)                 # 120.0    binomial coefficient
```

`special.expit` and `special.logsumexp` exist because the naive formulas overflow. Use them when numbers get large.

---

## 4. Integration

```python
from scipy.integrate import quad, trapezoid, cumulative_trapezoid, simpson

# A function you can evaluate anywhere -> (value, estimated error)
quad(lambda x: x**2, 0, 3)              # (9.0, 1e-13)  — always unpack both

# Discrete samples, no function — a hydrograph, a sensor trace
t = np.array([0., 1., 2., 3., 4.])
q = np.array([0., 5., 12., 9., 3.])

trapezoid(q, t)                          # total area = volume under the curve
cumulative_trapezoid(q, t, initial=0)    # running total, same length as q
simpson(q, x=t)                          # more accurate on smooth data, needs odd count
```

`quad` returns a **tuple**. `quad(f, 0, 1) > 0.5` silently compares a tuple to a float — unpack it first: `val, err = quad(...)`.

---

## 5. Interpolation

```python
from scipy.interpolate import CubicSpline, PchipInterpolator, interp1d, RegularGridInterpolator

# A stage-discharge rating curve from a handful of gaugings
stage = np.array([0.0, 0.5, 1.0, 1.5, 2.0])
disch = np.array([0.0, 1.2, 3.8, 8.1, 14.0])

CubicSpline(stage, disch)(1.25)         # smooth — but can overshoot between points
PchipInterpolator(stage, disch)(1.25)   # monotone, no overshoot — safer for rating curves

# 1-D linear, legacy API (still works, emits a deprecation warning)
interp1d(stage, disch, kind="linear")(1.25)

# 2-D and n-D on a regular grid
grid = RegularGridInterpolator((stage, stage), np.outer(disch, disch))
grid((1.25, 1.5))                       # note: one tuple argument, not two
```

Choose deliberately: `CubicSpline` for smooth physical quantities, `PchipInterpolator` when the curve must not overshoot (concentrations, depths, anything non-negative).

---

## 6. Optimisation & Curve Fitting

```python
from scipy.optimize import curve_fit, minimize

# Fit Q = a * (h - h0)**b — a rating curve, fitted instead of tabulated
def rating(h, a, h0, b):
    return a * np.power(h - h0, b)

popt, pcov = curve_fit(rating, stage, disch, p0=[1.0, 0.0, 2.0])
popt                                    # fitted a, h0, b
perr = np.sqrt(np.diag(pcov))           # 1-sigma uncertainty per parameter

# Minimise a function of several variables
res = minimize(lambda x: (x[0] - 3)**2 + (x[1] + 1)**2, x0=[0.0, 0.0])
res.x                                   # array([ 3., -1.])
res.success, res.fun, res.nit           # did it converge, final value, iterations

# With bounds — parameters that cannot go negative
minimize(lambda x: (x[0] - 5)**2, x0=[0.0], bounds=[(0, 10)])
```

Always pass `p0`. Without a sensible starting guess, `curve_fit` wanders and returns nonsense with a successful-looking result. Check `pcov` for `inf` — that means the parameters are not identifiable from the data.

---

## 7. Root Finding

```python
from scipy.optimize import brentq, root

brentq(lambda x: x**3 - 2*x - 5, 1, 3)      # 2.0945...  needs a sign change in [1, 3]
root(lambda x: x**2 - 4, x0=1.0).x          # array([2.])  Newton-style, needs a guess
```

`brentq` is the one to reach for: give it a bracket where the function changes sign and it cannot fail to find a root inside it. `root` needs a good starting point and can converge to the wrong root.

---

## 8. Linear Algebra

```python
from scipy import linalg

A = np.array([[3., 1.], [1., 2.]])
b = np.array([9., 8.])

linalg.solve(A, b)          # exact solution — never inv(A) @ b
linalg.inv(A)
linalg.det(A)               # 5.0
linalg.eig(A)               # eigenvalues, eigenvectors
linalg.norm(b)              # Euclidean norm
linalg.lstsq(A, b)          # least squares, works when A is not square
```

`solve` is faster and more accurate than inverting the matrix. Inverting is a separate operation with its own rounding error, and you almost never need the inverse itself.

---

## 9. Sparse Matrices

```python
from scipy import sparse

# 10 000 x 10 000 with three diagonals: 30 000 stored numbers, not 100 million
n = 10_000
D = sparse.diags([1, -2, 1], offsets=[-1, 0, 1], shape=(n, n))
D.shape, D.nnz              # ((10000, 10000), 29998)

x = sparse.linalg.spsolve(D.tocsc(), np.ones(n))
x[:3]
```

Use sparse when the matrix is mostly zeros — finite-difference grids, network adjacency, anything physical and large. A dense array of that size is 800 MB; this is a few hundred kilobytes.

---

## 10. Statistics — Distributions

```python
from scipy import stats

# Any distribution object has the same four methods
stats.norm.pdf(0.0)             # density
stats.norm.cdf(1.96)            # 0.975  cumulative probability
stats.norm.ppf(0.975)           # 1.96   inverse: the value at a probability
stats.norm.rvs(size=5)          # random draws

# Fit a distribution to data — returns (shape, loc, scale), in that order
data = rng.normal(50, 8, 200)

mu, sd = stats.norm.fit(data)               # normal has no shape parameter
stats.gumbel_r.fit(data)                    # (loc, scale) for Gumbel
stats.genextreme.fit(data)                  # (shape, loc, scale) for GEV

# Flood frequency: the 1-in-100 estimate
loc, scale = stats.gumbel_r.fit(data)[-2:]
stats.gumbel_r.ppf(0.99, loc=loc, scale=scale)
```

**The return order changes per distribution.** `norm.fit` gives `(loc, scale)`, `genextreme.fit` gives `(shape, loc, scale)`. Unpack by name, never by position you assumed.

---

## 11. Statistics — Tests & Regression

```python
from scipy import stats

x = rng.normal(10, 2, 50)
y = 3.0 * x + rng.normal(0, 1, 50)

stats.linregress(x, y)          # slope, intercept, rvalue, pvalue, stderr
stats.pearsonr(x, y)            # correlation and its p-value
stats.spearmanr(x, y)           # rank correlation — use when the relation is monotone, not linear
stats.ttest_ind(x, y)           # two-sample t-test
stats.shapiro(x)                # normality test
stats.chisquare([10, 20, 30], [20, 20, 20])
```

`linregress` returns a result object in recent SciPy — access `.slope`, `.intercept`, `.rvalue`, `.pvalue`, or unpack it in that order.

---

## 12. Signal Processing

```python
from scipy.signal import find_peaks, savgol_filter, detrend

trace = np.array([0, 1, 4, 9, 4, 1, 0, 2, 6, 2, 0], dtype=float)

find_peaks(trace, height=3, distance=2)     # (array([3, 8]), {...})  indices and properties
find_peaks(trace, prominence=2)[0]          # only the indices

savgol_filter(trace, window_length=5, polyorder=2)   # smooth without flattening peaks
detrend(trace)                                        # remove a linear trend
```

`find_peaks` returns a **tuple** `(indices, properties)`. Indexing `[0]` is usually what you want. `window_length` must be odd and greater than `polyorder`.

---

## 13. Spatial — Nearest Neighbours

```python
from scipy.spatial import cKDTree

points = rng.random((1000, 2))
tree = cKDTree(points)

dist, idx = tree.query([[0.5, 0.5]], k=3)   # 3 nearest points and their distances
tree.query_pairs(r=0.05)                    # every pair closer than r
tree.query_ball_point([0.5, 0.5], r=0.1)    # all points within r of one location
```

For a few thousand points this is instant. For real geospatial work with coordinate systems and polygons, use GeoPandas instead — see [`GeoPandas`](<../../07 - LIBRARY/Cheat Sheets/GeoPandas.md>).

---

## 14. FFT

```python
from scipy import fft

signal_1d = np.sin(2 * np.pi * 3 * np.arange(128) / 128)    # 3 cycles over 128 samples

spectrum = fft.rfft(signal_1d)                  # real-input FFT, half the output
freqs = fft.rfftfreq(len(signal_1d), d=1.0)     # d = spacing between samples
back = fft.irfft(spectrum, n=len(signal_1d))    # round trip

freqs[np.argmax(np.abs(spectrum))]              # dominant frequency
```

Use `rfft` for real data — the full `fft` wastes half its output on a mirrored spectrum you throw away.

---

## 15. ODEs

```python
from scipy.integrate import solve_ivp

# A tank draining: dh/dt = -k * sqrt(h)
def tank(t, h, k):
    return -k * np.sqrt(np.maximum(h, 0.0))

sol = solve_ivp(tank, (0, 50), [4.0], args=(0.2,), dense_output=True)

sol.t               # the time points it actually used
sol.y[0]            # the solution at those points
sol.sol(10.0)       # interpolate at any time you like
sol.success         # always check this
```

`solve_ivp` adapts its step size, so `sol.t` is not evenly spaced. With `dense_output=True` you get a callable and can ask for any time instead of interpolating yourself.

---

## 16. Version Gotchas

| Old name | Current name | Note |
|---|---|---|
| `integrate.trapz` | `integrate.trapezoid` | renamed in 1.14, old name deprecated |
| `integrate.simps` | `integrate.simpson` | renamed; both exist for now |
| `interpolate.interp1d` | `CubicSpline`, `PchipInterpolator` | legacy API, still works, warns |

Also worth knowing:

- `quad` and `find_peaks` return tuples. Unpack them.
- `.fit()` parameter order differs per distribution.
- `curve_fit` without `p0` often "succeeds" with a wrong answer.
- `scipy.stats` result objects support unpacking, but the field names are clearer.

---

## 17. Fast Recall Block

```python
integrate.quad(f, a, b)                     # (value, error)
integrate.trapezoid(y, x)                   # area from samples
interpolate.CubicSpline(x, y)(xq)           # smooth interpolation
interpolate.PchipInterpolator(x, y)(xq)     # monotone interpolation
optimize.curve_fit(model, x, y, p0=...)     # (popt, pcov)
optimize.minimize(f, x0=..., bounds=...)    # result.x
optimize.brentq(f, lo, hi)                  # root in a bracket
linalg.solve(A, b)                          # exact linear system
sparse.linalg.spsolve(A, b)                 # sparse linear system
stats.norm.ppf(0.975)                       # value at a probability
stats.linregress(x, y)                      # slope, intercept, r, p, stderr
signal.find_peaks(y, height=..., distance=...)   # (indices, props)
spatial.cKDTree(pts).query(pt, k=5)         # (distances, indices)
fft.rfft(y), fft.rfftfreq(len(y), d=dt)     # spectrum and frequencies
integrate.solve_ivp(f, (t0, t1), y0)        # ODE solution
```

---

## 18. Where this sits

SciPy assumes you already think in arrays. If `arr.reshape` and boolean masking are not yet automatic, do [`NumPy/Arrays`](<../NumPy/Arrays.md>) first — everything here is built on it.

The teaching file for this library is [`SciPy`](<./SciPy.md>). Read that first; this sheet is the lookup table you keep afterwards.
