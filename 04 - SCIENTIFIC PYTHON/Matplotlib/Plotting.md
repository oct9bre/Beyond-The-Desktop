# Plotting with Matplotlib

## What is it?

Matplotlib is a plotting library. Two objects do most of the work:

- A **Figure** is the whole canvas — the page or window.
- An **Axes** is one plotting area inside it, with its own labels, scales, and data.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 5, 2])
```

`plt.subplots()` creates both objects and returns them. `ax.plot(...)` draws on that specific area. The older `plt.plot(...)` form also works; it draws on "the current axes" behind the scenes. Using `fig` and `ax` explicitly is clearer once you have more than one plot.

## Why does it exist?

A table of numbers can hide a trend, an outlier, or an obvious mistake. A plot shows these immediately. Matplotlib exists to make figures programmatically: the same code that analysed the data produces the picture, so the plot can be regenerated when the data changes.

That reproducibility matters more than appearance. A plot made by hand cannot be checked or repeated.

## What problem does it solve?

Suppose an annual maximum series has one value ten times too large because of a unit error. The mean is distorted and you may not notice in a printed summary. A line plot with markers shows a single point far above the rest, and you investigate. Plotting is a checking tool before it is a presentation tool.

## How does it work?

### A basic plot

```python
import matplotlib.pyplot as plt

years = [2019, 2020, 2021, 2022, 2023]
ams_m3s = [120, 145, 132, 167, 151]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(years, ams_m3s, marker="o", linewidth=1.5)

ax.set_xlabel("Year")
ax.set_ylabel("Annual maximum flow (m3/s)")
ax.set_title("Annual maximum series")
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("ams.png", dpi=150)
plt.show()
```

`figsize=(7, 4)` sets the size in inches. `marker="o"` puts a dot at each data point; without it, a line alone can imply values between measurements that were never observed. `alpha=0.3` makes the grid faint so it does not compete with the data. `tight_layout()` adjusts spacing so labels are not cut off. `dpi=150` controls the resolution of the saved file.

`plt.show()` opens a window in an interactive session. In a script it may do nothing, depending on the environment. Saving with `fig.savefig()` is the reliable way to keep the result. Save **before** calling `show()`, because some backends clear the figure after showing it.

### Several plots in one figure

```python
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4))

ax1.plot(years, ams_m3s, "o-")
ax1.set_title("As a line")

ax2.bar(years, ams_m3s)
ax2.set_title("As bars")

for ax in (ax1, ax2):
    ax.set_xlabel("Year")
    ax.set_ylabel("Flow (m3/s)")

fig.tight_layout()
fig.savefig("two_views.png", dpi=150)
```

The string `"o-"` is a compact format meaning "dots connected by lines". Line styles and colours are worth learning only when you need to distinguish several series; clarity comes first.

### Plotting from NumPy or Pandas

Matplotlib accepts NumPy arrays and Pandas Series directly:

```python
ax.plot(readings["year"], readings["flow_m3s"], marker="o")
```

The data does not need converting to lists first. That is why the libraries work well as a stack.

## Practical examples

A plot that makes a check easy:

```python
import numpy as np
import matplotlib.pyplot as plt

ams = np.array([120.0, 145.0, 132.0, 900.0, 151.0])
years = np.array([2019, 2020, 2021, 2022, 2023])

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(years, ams, marker="o")
ax.axhline(ams.mean(), color="gray", linestyle="--", label="mean")
ax.set_xlabel("Year")
ax.set_ylabel("Annual maximum flow (m3/s)")
ax.legend()
fig.tight_layout()
fig.savefig("check_outlier.png", dpi=150)
```

The fourth value is obviously wrong once plotted — likely a typo or a unit mismatch. No statistical test was needed. `ax.axhline` draws a horizontal reference line, and `ax.legend()` uses the label supplied to it.

## Common mistakes and misconceptions

- **No labels or units.** A plot without them cannot be interpreted later, including by you.
- **Plotting time series out of order.** Matplotlib connects points in the order given. Sort by date first.
- **Truncated axes used to exaggerate a difference.** A y-axis that does not start at zero can be legitimate for some data, but it must be obvious. Check the ticks before sharing.
- **Calling `savefig` after `show`.** You may save a blank figure. Save first.
- **Assuming a smooth line means continuous measurements.** Markers tell the reader where observations actually exist.
- **Choosing colours by preference rather than meaning.** Consistent colours with a legend are easier to read than many bright colours.
- **Treating a default plot as finished.** Defaults are a starting point; labels, title, and a sensible figure size are part of the work.

## Further reading and official documentation

- [Matplotlib: pyplot tutorial](https://matplotlib.org/stable/tutorials/introductory/pyplot.html) — official introduction.
- [`matplotlib.pyplot.plot` reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html) — formats, markers, and line options.
- [Matplotlib gallery](https://matplotlib.org/stable/gallery/index.html) — examples to borrow *ideas* from, not blocks to paste.

## Small exploration tasks

1. Reproduce the basic plot with your own five numbers. Predict what changes if you remove `marker="o"`, then run it.
2. Make the same data as a bar chart and as a scatter plot. Which representation makes a trend clearest? Which makes individual values clearest?
3. Add a second series to the same axes with a label, then call `ax.legend()`. Give both series meaningful labels.
4. Look up `ax.set_ylim` in the reference. Set the y-axis to a misleading range, then to an honest one. Describe the difference a reader would see.
5. Save your figure as both `.png` and `.svg`. Open both. What is different about them? Read the [Matplotlib savefig documentation](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.savefig.html) if you are curious why.
