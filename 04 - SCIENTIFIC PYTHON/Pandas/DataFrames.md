# Pandas DataFrames

## What is it?

A **Series** is a one-dimensional column with labels for its entries. A **DataFrame** is a table of Series sharing the same row labels, called the **index**. Pandas is built on NumPy, but it adds names, mixed column types, and tools for messy real data.

```python
import pandas as pd

readings = pd.DataFrame({
    "station": ["north", "south", "north", "south"],
    "year": [2019, 2019, 2020, 2020],
    "flow_m3s": [12.4, 9.8, 14.1, 10.2],
})
```

Each column has a name; each row has an index (`0`, `1`, `2`, `3` by default).

## Why does it exist?

NumPy arrays are excellent when every value has the same type and the position carries the meaning. Real data rarely fits that description. A CSV of gauge readings has station names, dates, numbers, and occasional missing values. You want to ask questions like "mean flow per station" or "rows from 2020" — questions about labels, not positions.

Pandas exists to make those questions short and readable.

## What problem does it solve?

Without a labelled table you track which column index holds the year and which holds the flow, then slice arrays carefully. A single inserted column breaks everything. With a DataFrame you refer to `readings["year"]` by name, and the meaning survives changes to the file.

## How does it work?

### Looking at data

```python
print(readings.head(2))     # first two rows
print(readings.columns)     # column names
print(readings["flow_m3s"]) # one column, as a Series
```

`head()` is useful for checking that a file was read correctly before doing anything with it.

### Selecting and filtering

```python
print(readings.loc[0, "flow_m3s"])     # label-based: row 0, column name
print(readings.iloc[0, 2])             # position-based: row 0, column 2

high = readings[readings["flow_m3s"] > 12]
print(high)
```

`readings["flow_m3s"] > 12` gives a Series of booleans; putting it inside `[]` keeps the rows where the value is `True`. This is the same mask idea as in NumPy, but with labels.

Use `.loc[...]` when you are thinking in labels and `.iloc[...]` when you are thinking in positions. Mixing them is a common source of confusing results.

### Grouping and missing values

```python
means = readings.groupby("station")["flow_m3s"].mean()
print(means)
```

`groupby` splits the rows by a column, applies an operation to each group, and combines the answers. Here it gives one mean flow per station.

Real datasets contain gaps. Pandas represents them as `NaN` ("not a number"):

```python
flow = pd.Series([12.4, float("nan"), 14.1])
print(flow.isna().sum())    # 1
print(flow.mean())          # 13.25 — NaN is skipped by default
```

That default is convenient but worth knowing: a mean over a column with gaps uses fewer values than the row count suggests. Check `isna().sum()` before trusting a statistic.

### Reading files

```python
readings = pd.read_csv("flows.csv")
```

`read_csv` assumes the first row contains column names. If your file has no header, the first data row becomes the header — a classic mistake that silently drops a reading. Pass `header=None` when appropriate, or add a header row to the file.

## Practical examples

A short session that asks a real question of a small table:

```python
import pandas as pd

readings = pd.DataFrame({
    "station": ["north", "south", "north", "south"],
    "year": [2019, 2019, 2020, 2020],
    "flow_m3s": [12.4, 9.8, 14.1, 10.2],
})

per_station = readings.groupby("station")["flow_m3s"].mean()
print(per_station)

recent = readings[readings["year"] == 2020]
print("Mean in 2020:", recent["flow_m3s"].mean())
print("Wettest row:")
print(readings.loc[readings["flow_m3s"].idxmax()])
```

`idxmax()` returns the index label of the largest value; passing it to `.loc` retrieves the whole row. Notice that each step is a small question: group, filter, find. That is easier to read and debug than one long expression.

## Common mistakes and misconceptions

- **Series vs. DataFrame.** `df["flow"]` gives a Series; `df[["flow"]]` gives a one-column DataFrame. Methods such as `to_csv` behave slightly differently on the two.
- **Assuming index labels are data.** The index is a label, not automatically a column. `reset_index()` turns it into one; `set_index()` does the reverse.
- **Chained indexing.** `df[df["a"] > 1]["b"] = 0` may modify a copy rather than the original. Use `.loc[mask, "b"] = 0` instead. Pandas calls out the problem with a `SettingWithCopyWarning`.
- **Forgetting that missing values are skipped.** A mean over a column with `NaN` uses only the present values. Check counts.
- **Trusting `read_csv` guesses.** Check `head()`, column names, and row counts after reading a file.
- **Thinking Pandas replaces NumPy.** It uses NumPy underneath. Use arrays for pure numerical work and DataFrames when labels and tables help.

## Further reading and official documentation

- [Pandas: getting started tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/) — short, official, hands-on introduction.
- [`pandas.DataFrame` reference](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html) — all methods and parameters.
- [Pandas indexing guide](https://pandas.pydata.org/docs/user_guide/indexing.html) — the precise rules for `.loc` and `.iloc`.

## Small exploration tasks

1. Build a DataFrame with four rows and two columns. Predict what `df.iloc[1, 0]` and `df.loc[1, "your_column"]` return. Check them.
2. Add a `NaN` to a numeric column using `float("nan")`. Compare `len(df)`, `df["col"].count()`, and `df["col"].mean()`. Explain the difference.
3. Group the readings by year instead of station. What does `groupby` change about the result?
4. Write a CSV file from your DataFrame with `to_csv("scratch.csv", index=False)`, then read it back with `read_csv`. Explain why `index=False` matters.
5. Find `fillna` in the [DataFrame reference](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html). Use it on a column with a missing value and explain when filling is appropriate and when it would be dishonest.
