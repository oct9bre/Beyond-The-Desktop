# Pandas Cheat Sheet — Data Analyst, Hydrology & Engineering Reference

A practical, copy-paste reference covering the pandas operations that come up constantly in real analyst work: loading data, cleaning it, reshaping it, aggregating it, and not shooting yourself in the foot with warnings and silent bugs. Written against pandas 3.x — copy-on-write is the only mode and the frequency aliases changed; both are called out where they bite.

---

## 1. Setup

```python
import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)   # show all columns
pd.set_option('display.width', None)         # don't wrap wide frames
pd.set_option('display.max_rows', 100)
```

---

## 2. Reading & Writing Data

```python
# Reading
df = pd.read_csv('data.csv', sep=',', header=0, index_col=0,
                  usecols=['a', 'b', 'c'], dtype={'id': str},
                  parse_dates=['date'], na_values=['NA', '-'],
                  encoding='utf-8')

df = pd.read_excel('data.xlsx', sheet_name='Sheet1')
df = pd.read_sql('SELECT * FROM stations', con=engine)
df = pd.read_parquet('data.parquet')          # fast, preserves dtypes
df = pd.read_json('data.json')

# Reading big files in chunks (avoid loading everything into memory)
for chunk in pd.read_csv('huge.csv', chunksize=100_000):
    process(chunk)

# Writing
df.to_csv('out.csv', index=False)
df.to_excel('out.xlsx', index=False)
df.to_sql('table_name', con=engine, if_exists='replace', index=False)
df.to_parquet('out.parquet')                   # preferred for pipelines
```

**Tip:** `parse_dates` at read time saves you from doing `pd.to_datetime` later on every date column.

---

## 3. First Look at Data

```python
df.head(10)
df.tail()
df.shape                  # (rows, cols)
df.info()                 # dtypes + non-null counts + memory
df.describe()             # numeric summary stats
df.describe(include='object')  # categorical summary
df.dtypes
df.columns.tolist()
df.sample(5)               # random rows, better than head() for sanity checks
df.isna().sum()             # missing values per column
df.nunique()                 # cardinality per column
df['col'].value_counts()
df['col'].value_counts(normalize=True)  # as proportions
```

---

## 4. Selecting & Indexing

```python
df['col']                     # Series
df[['col1', 'col2']]          # DataFrame subset

df.loc[5:10, ['col1', 'col2']]   # label-based (inclusive of end)
df.iloc[0:5, 0:3]                # position-based (exclusive of end)

df.at[5, 'col']                # fast scalar access, label-based
df.iat[0, 0]                   # fast scalar access, position-based

# Boolean filtering
df[df['discharge'] > 50]
df[(df['station'] == 'S1') & (df['year'] == 2025)]     # use & | ~, not and/or
df[df['col'].isin(['a', 'b', 'c'])]
df[df['value'].between(10, 20)]

# Readable filtering with query (good for long conditions)
df.query('discharge > 50 and station == "S1"')
```

**Gotcha:** always wrap conditions in parentheses when combining with `&`/`|` — operator precedence will bite you otherwise (`df[df.a > 1 & df.b < 2]` breaks; `df[(df.a > 1) & (df.b < 2)]` works).

---

## 5. Cleaning Data

```python
# Missing values
df.isna().sum()
df.dropna()                          # drop rows with any NaN
df.dropna(subset=['col1', 'col2'])   # only consider these columns
df.dropna(thresh=3)                  # keep rows with at least 3 non-NaN
df.fillna(0)
df.fillna({'col1': 0, 'col2': 'unknown'})   # per-column fill
df['col'].fillna(df['col'].mean(), inplace=False)   # prefer reassignment
df['col'].interpolate(method='linear')      # good for time series gaps

# Duplicates
df.duplicated().sum()
df.drop_duplicates()
df.drop_duplicates(subset=['id'], keep='last')

# Type conversion
df['col'] = df['col'].astype(str)
df['col'] = pd.to_numeric(df['col'], errors='coerce')   # bad values -> NaN
df['date'] = pd.to_datetime(df['date'], errors='coerce', format='%Y-%m-%d')

# Renaming
df.rename(columns={'old_name': 'new_name'}, inplace=True)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Replacing values
df['col'] = df['col'].replace({'Y': 1, 'N': 0})
df['status'] = df['status'].map({'active': 1, 'inactive': 0})  # unmapped -> NaN
```

**Prefer reassignment over `inplace=True`** — `inplace` doesn't always save memory, breaks method chaining, and pandas has been moving away from it. `df = df.fillna(0)` is safer than `df.fillna(0, inplace=True)`.

---

## 6. Creating & Transforming Columns

```python
# Vectorized (always prefer this — fast, uses compiled C code under the hood)
df['ratio'] = df['a'] / df['b']

# assign() — chainable, doesn't mutate in place
df = df.assign(ratio=lambda d: d['a'] / d['b'])

# Conditional columns
df['flag'] = np.where(df['discharge'] > 50, 'high', 'normal')
df['category'] = np.select(
    [df['val'] < 10, df['val'] < 50],
    ['low', 'medium'],
    default='high'
)

# apply() — only when vectorized ops won't work (row-wise custom logic)
df['result'] = df.apply(lambda row: row['a'] + row['b'] if row['c'] else 0, axis=1)

# map() — element-wise on a Series (fast lookup/dict/function)
df['name_upper'] = df['name'].map(str.upper)

# Binning continuous values
df['bucket'] = pd.cut(df['value'], bins=[0, 10, 50, 100], labels=['low', 'mid', 'high'])
df['quartile'] = pd.qcut(df['value'], q=4, labels=False)
```

**Speed order (fastest → slowest):** vectorized arithmetic > `.map()` > `.apply()` on Series > `.apply(axis=1)` on DataFrame > Python `for` loop. Reach for `apply(axis=1)` only when there's genuinely no vectorized alternative.

---

## 7. GroupBy & Aggregation

```python
df.groupby('station')['discharge'].mean()

df.groupby('station').agg({'discharge': 'mean', 'rainfall': 'sum'})

# Named aggregation — clean column names, multiple stats per column
df.groupby('station').agg(
    mean_discharge=('discharge', 'mean'),
    max_discharge=('discharge', 'max'),
    n_readings=('discharge', 'count')
)

# Multiple grouping keys
df.groupby(['station', 'year'])['discharge'].sum().reset_index()

# transform() — broadcast group stat back to original row shape (great for normalization)
df['discharge_pct_of_station_avg'] = (
    df['discharge'] / df.groupby('station')['discharge'].transform('mean')
)

# filter() — keep only groups matching a condition
df.groupby('station').filter(lambda g: g['discharge'].mean() > 20)

# Pivot table (groupby + reshape in one step)
pd.pivot_table(df, values='discharge', index='station', columns='year', aggfunc='mean')

# Crosstab (frequency counts between two categoricals)
pd.crosstab(df['station'], df['flag'])
```

---

## 8. Merging, Joining, Concatenating

```python
pd.merge(df1, df2, on='station_id', how='left')     # how: left/right/inner/outer
pd.merge(df1, df2, left_on='id', right_on='station_id')
pd.merge(df1, df2, on='id', how='left', indicator=True)   # adds _merge column, great for debugging
pd.merge(df1, df2, on='id', validate='one_to_many')        # raises if key assumption is wrong

df1.join(df2, how='left')            # joins on index by default

pd.concat([df1, df2], axis=0)        # stack rows (same columns)
pd.concat([df1, df2], axis=1)        # stack columns (same index)
pd.concat([df1, df2], ignore_index=True)   # reset index after stacking
```

**Always check row counts before/after a merge.** A silent many-to-many key collision will duplicate rows without throwing an error — `validate=` and `indicator=True` are your safety net.

---

## 9. Reshaping

```python
# Wide -> long
df_long = df.melt(id_vars=['station', 'date'], value_vars=['temp', 'rainfall'],
                   var_name='variable', value_name='value')

# Long -> wide
df_wide = df.pivot(index='date', columns='station', values='discharge')

# Stack/unstack (works on MultiIndex)
df.stack()
df.unstack()

# Explode a list-like column into separate rows
df.explode('tags')
```

---

## 10. Time Series

```python
df['date'] = pd.to_datetime(df['date'])
df = df.set_index('date').sort_index()

# Accessing date parts
df['year'] = df.index.year
df['month'] = df.index.month
df['dow'] = df.index.dayofweek

# Resampling (aggregating over time buckets — very common for hydro/climate data)
# Resample a single numeric series: on a mixed frame, .mean() raises (see Gotcha)
q = df['discharge']
q.resample('ME').mean()       # monthly average, month-END label
q.resample('YE').sum()        # yearly total, year-END label
q.resample('7D').mean()       # 7-day average (fixed window)
q.resample('MS').sum()        # monthly, month-START label
```

**Gotcha:** pandas 3 **raises `ValueError`** for the old aliases. Use `ME`/`YE`/`QE`
(period end) and `MS`/`YS`/`QS` (period start). `'M'` means *minute* now, and
`'Y'` no longer parses at all.

**Gotcha:** aggregating a frame that still holds a string column raises
`TypeError: dtype 'str' does not support operation 'mean'`. pandas 2 dropped
nuisance columns with a warning; pandas 3 refuses. Either resample one numeric
series (as above) or pass `numeric_only=True`.

```python

# Rolling / moving windows
df['discharge'].rolling(window=7).mean()     # 7-day rolling average
df['discharge'].rolling(window=30, min_periods=1).max()

# Shifts & differences
df['discharge_lag1'] = df['discharge'].shift(1)
df['discharge_diff'] = df['discharge'].diff()
df['discharge_pct_change'] = df['discharge'].pct_change()

# Date ranges
pd.date_range(start='2025-01-01', end='2025-12-31', freq='D')

# Timezones
df.index = df.index.tz_localize('Africa/Algiers')
df.index = df.index.tz_convert('UTC')
```

---

## 11. String Operations (`.str` accessor)

```python
df['name'].str.lower()
df['name'].str.strip()
df['name'].str.contains('station', case=False, na=False)
df['name'].str.startswith('S')
df['code'].str.extract(r'(\d+)')          # regex capture group
df['full'].str.split('_', expand=True)    # split into separate columns
df['name'].str.len()
df['name'].str.replace('old', 'new', regex=False)
```

---

## 12. Sorting & Ranking

```python
df.sort_values('discharge', ascending=False)
df.sort_values(['station', 'date'])
df.sort_index()
df['rank'] = df['discharge'].rank(ascending=False)
df.nlargest(5, 'discharge')
df.nsmallest(5, 'discharge')
```

---

## 13. Window & Cumulative Functions

```python
df['cumsum'] = df['discharge'].cumsum()
df['cummax'] = df['discharge'].cummax()
df['expanding_mean'] = df['discharge'].expanding().mean()   # running average since start
```

---

## 14. Quick Visualization

```python
df['discharge'].plot()                      # line plot, index as x-axis
df.plot(x='date', y='discharge', kind='line')
df['category'].value_counts().plot(kind='bar')
df['discharge'].plot(kind='hist', bins=30)
df.plot.scatter(x='rainfall', y='discharge')
```

Uses matplotlib under the hood — fine for quick exploratory checks, but reach for seaborn/plotly/matplotlib directly for anything presentation-quality.

---

## 15. Performance & Best Practices

- **Vectorize, don't loop.** `df['c'] = df['a'] + df['b']` beats any `for`/`apply` equivalent by 10-100x.
- **Use `.loc` for assignment**, not chained indexing. In pandas 3 copy-on-write is the only mode, so `df[df.a > 1]['b'] = x` raises `ChainedAssignmentError` and never writes anything. Do `df.loc[df.a > 1, 'b'] = x` instead.
- **Categorical dtype** for low-cardinality string columns saves memory and speeds up groupby: `df['station'] = df['station'].astype('category')`.
- **Nullable integer dtype** (`Int64`, capital I) keeps integer columns as integers even with missing values, instead of silently upcasting to float.
- **`copy()` explicitly** when you branch off a subset you intend to modify: `sub = df[df.a > 1].copy()`.
- **`eval()`/`query()`** on large frames can be faster than boolean masking because they avoid intermediate temporary arrays.
- **Copy-on-write is mandatory in pandas 3.** Any modification to a subset produces a copy, never a view. Chained assignment fails loudly with `ChainedAssignmentError`; `SettingWithCopyWarning` no longer exists as a class. Write `.loc`-based code and stop worrying about view vs copy.
- **String dtype is `str` by default in pandas 3**, not `object`. A column of strings reports `dtype='str'`; use `df.select_dtypes(include='str')` where you used to look for `object`.

---

## 16. Common Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| `ChainedAssignmentError` | Chained indexing (`df[cond]['col'] = x`) under mandatory copy-on-write | Use `.loc[cond, 'col'] = x` |
| `ValueError: Invalid frequency: M` (or `Y`, `Q`) | Old resample aliases removed in pandas 3 | `'ME'`, `'YE'`, `'QE'`; `'MS'`, `'YS'`, `'QS'` for period start |
| `TypeError: dtype 'str' does not support operation 'mean'` | Aggregating a frame that still holds string columns | Resample/group a numeric series, or pass `numeric_only=True` |
| `ValueError: include_groups=True is no longer allowed` | `groupby.apply` no longer receives the grouping columns | Don't pass the argument; read the key from `g.name` inside the function |
| `AttributeError: 'DataFrame' object has no attribute 'append'` | Removed in pandas 2.0 | `pd.concat([df1, df2], ignore_index=True)` |
| `Series.dtype` prints `str` where you expected `object` | pandas 3 default string dtype | Expected — filter with `select_dtypes(include='str')` |
| Comparing to `NaN` always `False` | `NaN != NaN` by IEEE float rules | Use `.isna()` / `.notna()` |
| Int column became float | NaN present forces upcast | Use nullable `Int64` dtype |
| Merge silently duplicated rows | Non-unique keys on one side | `validate='one_to_one'` or check `indicator=True` |
| `apply` is slow on large data | Row-wise Python loop in disguise | Vectorize, or use `.map()`/`np.where` |

---

## 18. Hydrology Workflows

The operations that turn a gauging-station record into numbers you can defend.
Units are carried in the column name or the comment: `q_m3s` is m3/s, volumes
come out in hm3 (1 hm3 = 1e6 m3).

```python
dates = pd.date_range('2020-01-01', '2024-12-31', freq='D')
rng = np.random.default_rng(3)
q = pd.Series(rng.gamma(2, 4, len(dates)), index=dates, name='q_m3s')

q_monthly = q.resample('ME').mean()                       # mean flow per month, m3/s
q_annual_hm3 = q.resample('YE').sum() * 86400 / 1e6       # m3/s * s -> m3 -> hm3
```

```python
# 7-day low flow: rolling mean, then the annual minimum of that
q7 = q.rolling(7, min_periods=7).mean()                   # m3/s
q7_min = q7.resample('YE').min()                          # annual 7-day low flow
```

```python
# Annual maxima (flood peaks) and their empirical return period
amax = q.resample('YE').max()                             # one peak per water year
T_yr = (len(amax) + 1) / amax.rank(ascending=False)       # Weibull plotting position
```

```python
# Gap filling with an explicit flag — never silently invent a value
raw = q.copy()
raw.iloc[10:15] = np.nan                                  # simulate a 5-day outage
filled = raw.interpolate(method='time', limit=3)          # fill gaps up to 3 days
was_filled = raw.isna() & filled.notna()                  # True where interpolated
out = pd.DataFrame({'q_obs': raw, 'q_filled': filled, 'is_interpolated': was_filled})
```

```python
# Merge station metadata onto observations without duplicating rows
stations = pd.DataFrame({
    'station': ['S1', 'S2'],
    'area_km2': [120.5, 340.0],
    'lat': [36.5, 36.7],
    'lon': [2.8, 3.1],
})
obs = pd.DataFrame({
    'station': ['S1', 'S1', 'S2'],
    'date': ['2024-01-01', '2024-01-02', '2024-01-01'],
    'q_m3s': [1.2, 2.0, 4.5],
})
obs = obs.merge(stations, on='station', how='left', validate='many_to_one')
# -> 3 rows; area_km2 attached to every observation, no duplication
```

```python
# Specific discharge in mm/day over the catchment (rainfall-equivalent depth)
obs['q_mm_day'] = obs['q_m3s'] * 86400 / (obs['area_km2'] * 1e6) * 1000
# S1, q = 1.2 m3/s over 120.5 km2 -> 0.86 mm/day
```

**Note:** a `many_to_one` merge is the common hydrology shape — many readings
per station, one metadata row per station. Passing `validate=` makes pandas
raise instead of quietly duplicating rows if the metadata has a duplicate.

---

## 19. Fast Recall Block

```python
df.info()                                          # structure overview
df.isna().sum()                                    # missing values
df.groupby('key').agg(mean=('val','mean'))          # group + aggregate
df.loc[df['a'] > 5, 'b'] = 0                        # safe conditional assignment
df.merge(other, on='key', how='left', indicator=True)  # traceable join
df.set_index('date').resample('ME').mean()           # monthly time series aggregation
df.pivot_table(values='v', index='r', columns='c', aggfunc='sum')  # reshape + aggregate
```
