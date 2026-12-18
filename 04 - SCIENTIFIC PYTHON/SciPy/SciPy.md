# SciPy

## What is it?

SciPy is a collection of Python modules implementing scientific algorithms: statistical distributions and tests, optimisation, integration, interpolation, signal processing, and linear algebra. It is built on NumPy arrays.

```python
from scipy import stats
```

You import only the part you need. `stats` contains probability distributions and statistical functions; `optimize` contains minimisation and root-finding routines; `integrate` computes integrals numerically.

## Why does it exist?

NumPy provides arrays and elementary operations. It does not provide mature implementations of, for example, a Gumbel distribution or a numerical optimiser. Writing those correctly is a substantial task, and an incorrect implementation looks plausible. SciPy supplies tested implementations so you can focus on the question you are asking.

## What problem does it solve?

Suppose you have an Annual Maximum Series of five flows and want a quantile associated with a 100-year return period under a Gumbel model. You could write the formulas yourself. SciPy gives you the distribution function and a fitting routine, so you can check your understanding against a widely used reference.

The important word is **check**. SciPy does not decide which model is appropriate. That remains a decision based on data, conventions, and domain knowledge.

## How does it work?

### Describing and fitting

```python
from scipy import stats

ams = [120.0, 145.0, 132.0, 167.0, 151.0]

print(stats.describe(ams))

loc, scale = stats.gumbel_r.fit(ams)
level_100 = stats.gumbel_r.ppf(0.99, loc=loc, scale=scale)

print("loc (u):", loc)
print("scale (alpha):", scale)
print("100-year level:", level_100)
```

`describe` returns count, minimum, maximum, mean, variance, skewness, and kurtosis. `gumbel_r.fit` estimates the two parameters of a right-skewed Gumbel distribution from the sample. `ppf` is the **percent point function**: given a probability, it returns the value below which that fraction of the distribution lies. For a return period of 100 years, the exceedance probability is `1/100`, so the cumulative probability is `0.99`.

Each distribution object has the same family of methods:

| Method | Question it answers |
|---|---|
| `pdf(x)` | How dense is the distribution at `x`? |
| `cdf(x)` | What fraction of values are at or below `x`? |
| `sf(x)` | What fraction are above `x`? (`sf` = survival function) |
| `ppf(q)` | Which value has fraction `q` below it? |
| `rvs(size=...)` | Generate random values from this distribution. |

Learning these five names makes most of `scipy.stats` readable.

### Parameters are conventions, not truth

SciPy describes the Gumbel distribution using `loc` and `scale`. Hydrology texts often write the same model with parameters `u` and `alpha`; here `u` corresponds to `loc` and `alpha` to `scale`. The GEV case is trickier: SciPy's `genextreme` uses a shape parameter called `c`, whose sign convention is the opposite of the `ξ` used in many hydrological texts.

This is not a minor detail. Two tools can produce different numbers while both being internally correct, simply because their parameters mean different things. Always read the parameter definitions in the [SciPy distribution documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.gumbel_r.html) before comparing results.

The Hydro-Freq project exists partly because of this issue: its public documentation records its chosen conventions and deliberate differences explicitly, rather than letting a library's defaults decide silently. That is a useful pattern for any engineering tool.

### Other SciPy modules

You do not need these now. Know they exist so you can look them up when a problem calls for them:

- `scipy.optimize` — find a minimum or the root of an equation.
- `scipy.integrate` — numerical integration.
- `scipy.interpolate` — estimate values between known points.
- `scipy.signal` — filtering and signal processing.
- `scipy.spatial` — distances and geometric structures.

The [SciPy tutorial](https://docs.scipy.org/doc/scipy/tutorial/index.html) introduces each with examples.

## Practical examples

Use SciPy as an independent check on a calculation you wrote yourself. For a Gumbel fit, the hydrological formula for a quantile is `x_T = u - alpha * ln(-ln(1 - 1/T))`. After estimating `u` and `alpha` with `fit`, compare that expression with `ppf(0.99, ...)`. They should agree.

```python
import numpy as np
from scipy import stats

ams = np.array([120.0, 145.0, 132.0, 167.0, 151.0])
u, alpha = stats.gumbel_r.fit(ams)

T = 100
manual = u - alpha * np.log(-np.log(1 - 1 / T))
library = stats.gumbel_r.ppf(1 - 1 / T, loc=u, scale=alpha)

print("manual:", manual)
print("library:", library)
```

If the two numbers disagree, either the formula or your understanding of the parameters is wrong. Investigating that difference teaches more than accepting either number.

Five values are far too few for a design estimate; this example is about checking a computation, not about making an engineering decision.

## Common mistakes and misconceptions

- **Using a distribution without reading its parameter definitions.** `loc` and `scale` are not the same across families, and sign conventions differ.
- **Confusing `cdf`, `sf`, and `ppf`.** `cdf` takes a value and gives a probability; `ppf` takes a probability and gives a value. `sf` answers the "above" question directly.
- **Treating a fitted model as the data.** A fit is an assumption with parameters. Check how well it agrees with the observations before using it.
- **Assuming more scipy functions means better analysis.** Model choice is a statistical and domain decision. A library cannot make it for you.
- **Mixing up Hydrological and SciPy parameter names.** Write down the mapping in your notes whenever you switch between sources.
- **Skipping the sample-size question.** Quantiles at long return periods extrapolate far beyond a short record. The uncertainty is often large.

## Further reading and official documentation

- [SciPy tutorial](https://docs.scipy.org/doc/scipy/tutorial/index.html) — official introduction to the library's modules.
- [SciPy statistics tutorial](https://docs.scipy.org/doc/scipy/tutorial/stats.html) — distributions and statistical functions.
- [`scipy.stats.gumbel_r` reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.gumbel_r.html) — the exact parameterisation used in the example.

## Small exploration tasks

1. Run the fitting example. Then replace `gumbel_r` with `norm` and compare the 100-year level. Which part of your code changed, and what does that tell you?
2. Look up `genextreme` in the [SciPy reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genextreme.html). Write down how its `c` parameter is defined and how it relates to `ξ` in hydrology.
3. For one distribution, print `cdf(ppf(0.9))`. What do you get, and why? Try it with several probabilities.
4. Use `stats.describe` on a NumPy array and on a Python list. Does it matter which you pass?
5. Create a sample with one extreme outlier, fit the distribution again, and compare the parameters. What does this tell you about fitting short records?
