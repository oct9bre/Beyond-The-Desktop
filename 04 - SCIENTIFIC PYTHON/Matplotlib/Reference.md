# Matplotlib Cheat Sheet — Data Analyst, Hydrology & Engineering Reference

Choosing the right plot and not fighting the library. The object API, sensible
defaults, and the hydrology plots that come up in reports and memoire figures.
Written against matplotlib 3.11.

---

## 1. Setup

```python
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.dates as mdates
import numpy as np
import pandas as pd

# Headless script (no display, e.g. on a remote server): set BEFORE importing pyplot
# import matplotlib
# matplotlib.use('Agg')
```

**Default to the object API** — `fig, ax = plt.subplots()` — not the stateful
`plt.plot(...)` calls. Every function that draws should receive or return an `ax`
so figures don't leak state into each other.

---

## 2. Figure & Axes Anatomy

```python
fig, ax = plt.subplots(figsize=(8, 4.5), layout='constrained')   # one panel
fig, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)      # stacked panels
fig, ax = plt.subplots()

# Multi-panel with deliberate naming instead of numeric indexing
fig, axs = plt.subplot_mosaic([['hydro', 'fdc'], ['hydro', 'rating']],
                              figsize=(10, 5), layout='constrained')
axs['hydro'].plot([1, 2, 3])          # access by name
axs['fdc'].plot([3, 2, 1])

ax.set_xlabel('Time (h)')
ax.set_ylabel('Q (m3/s)')
ax.set_title('Hydrograph')
ax.set_xlim(0, 24)
ax.set_ylim(0, 50)
```

**Layout:** `layout='constrained'` is the default-choice in modern matplotlib —
it handles shared axes and long labels better than `fig.tight_layout()`.

---

## 3. Styling

```python
# Reusable engineering style — put this at the top of a script
plt.rcParams.update({
    'figure.figsize': (8, 4.5),
    'figure.dpi': 110,                 # screen preview
    'savefig.dpi': 300,                # print / PDF export
    'font.size': 10,
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.linestyle': ':',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'lines.linewidth': 1.8,
    'legend.frameon': False,
})
```

```python
# Built-in styles are a one-liner starting point
plt.style.use('seaborn-v0_8-whitegrid')     # or 'ggplot', 'bmh', 'classic'
```

**Gotcha:** `plt.style.use()` resets every rcParam you set before it. Set styles
first, then your overrides — or override into a dict and pass once.

---

## 4. Lines, Markers, Colours

```python
t = np.arange(0, 24, 1.0)
q = 20 * np.exp(-((t - 6) ** 2) / 8) + 3

fig, ax = plt.subplots()
ax.plot(t, q, label='Q', color='#0072B2', linestyle='-', linewidth=2)
ax.plot(t, q * 0.5, label='Q baseflow', color='#D55E00', linestyle='--')
ax.scatter(t[::4], q[::4], s=25, color='#009E73', zorder=3, label='obs')
ax.legend()
```

**Colour-blind-safe palette (Okabe-Ito)** — use these for anything printed or
presented in a memoire:

```python
OKABE_ITO = ['#000000', '#E69F00', '#56B4E9', '#009E73',
             '#F0E442', '#0072B2', '#D55E00', '#CC79A7']
ax.set_prop_cycle(color=OKABE_ITO)      # or pass color= per call
```

Style reference: `'-'` solid, `'--'` dashed, `':'` dotted, `'-.'` dash-dot;
markers `'o'` circle, `'s'` square, `'^'` triangle, `'.'` point; `'C0'`..`'C9'`
select the active colour cycle by index.

---

## 5. Axes, Scales, Ticks

```python
fig, ax = plt.subplots()
ax.plot([0.4, 1, 2, 3, 4], [0.3, 1.1, 4.2, 12.5, 24.0], marker='o')
ax.set_yscale('log')                     # log y — rating curves, discharge
ax.set_xscale('log')                     # log x
ax.set_ylabel('Q (m3/s)')
ax.grid(True, which='both', alpha=0.3)   # both major and minor gridlines
```

```python
# Date axes: locators and formatters
idx = pd.date_range('2024-01-01', periods=120, freq='D')
s = pd.Series(np.sin(np.arange(120) / 10) + 2, index=idx)

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(s.index, s.values)
ax.xaxis.set_major_locator(mdates.MonthLocator())            # one tick per month
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))  # 'Jan 2024'
fig.autofmt_xdate()                                          # rotate/align labels
```

```python
# Secondary y-axis for a second unit on the same time axis
fig, ax1 = plt.subplots()
ax2 = ax1.twinx()                        # shares x, independent y on the right
ax1.plot(t, q, color='#0072B2')
ax1.set_ylabel('Q (m3/s)', color='#0072B2')
ax2.bar(t, q * 0.2, width=0.8, alpha=0.3, color='#56B4E9')
ax2.set_ylabel('Rain (mm)', color='#56B4E9')
ax2.invert_yaxis()                       # hyetograph hangs from the top
```

**Note:** for a unit conversion rather than a second quantity, prefer
`ax.secondary_yaxis('right', functions=(m3s_to_mm_day, mm_day_to_m3s))` — it
keeps one plotted series and a derived axis.

---

## 6. Labels, Legends, Annotations

```python
fig, ax = plt.subplots()
ax.plot(t, q, color='#0072B2', label='Q (m3/s)')
ax.set_xlabel('Time since start (h)')     # units in the label, always
ax.set_ylabel('Discharge (m3/s)')
ax.set_title('Storm hydrograph — S1, 2024-03-01')
ax.legend(loc='upper left', ncol=2)       # loc='best' guesses; be explicit
```

```python
peak_i = int(q.argmax())
ax.annotate(
    f'peak {q[peak_i]:.1f} m3/s',
    xy=(t[peak_i], q[peak_i]),                  # point being labelled
    xytext=(t[peak_i] + 4, q[peak_i] + 1),      # where the text sits
    arrowprops=dict(arrowstyle='->', color='#444444'),
    fontsize=9,
)
ax.text(0.02, 0.95, 'HRU: wadi S1', transform=ax.transAxes, va='top', fontsize=8)
```

**Use `transform=ax.transAxes`** for corner notes: coordinates are 0..1 across
the panel, so the note stays put whatever the data limits are.

---

## 7. Bars, Error Bars, Fills

```python
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
rain_mm = np.array([78, 62, 51, 38, 22, 8])
err_mm = np.array([6, 5, 4, 3, 2, 1])

fig, ax = plt.subplots()
ax.bar(months, rain_mm, yerr=err_mm, capsize=3, color='#56B4E9', edgecolor='black')
ax.set_ylabel('Rainfall (mm/month)')
```

```python
# Filled band: uncertainty or range around a series
low, high = q * 0.8, q * 1.2
fig, ax = plt.subplots()
ax.plot(t, q, color='#0072B2')
ax.fill_between(t, low, high, alpha=0.2, color='#0072B2', label='±20%')
ax.legend()
```

```python
# Inverted hyetograph over a hydrograph (standard hydrology layout)
rain = np.array([0, 4, 9, 14, 8, 5, 3, 1, 0, 0])
q_sim = np.array([2, 3, 6, 14, 26, 33, 28, 20, 14, 10])

fig, (ax_r, ax_q) = plt.subplots(2, 1, figsize=(8, 5), sharex=True,
                                 gridspec_kw={'height_ratios': [1, 2]})
ax_r.bar(np.arange(len(rain)), rain, color='#56B4E9', width=0.8)
ax_r.invert_yaxis()                       # rain hangs down from the top
ax_r.set_ylabel('Rain (mm)')
ax_q.plot(np.arange(len(q_sim)), q_sim, color='#0072B2', marker='o', ms=4)
ax_q.set_ylabel('Q (m3/s)')
ax_q.set_xlabel('Time step (h)')
```

---

## 8. 2D Fields (DEM, Grids)

```python
# Synthetic DEM patch: elevation in metres
yy, xx = np.mgrid[0:60, 0:80]
z = 300 + 40 * np.sin(xx / 12) + 25 * np.cos(yy / 9) - 0.6 * xx

fig, ax = plt.subplots(figsize=(7, 5))
cf = ax.contourf(xx, yy, z, levels=20, cmap='terrain')
cs = ax.contour(xx, yy, z, levels=10, colors='black', linewidths=0.4, alpha=0.5)
ax.clabel(cs, fontsize=7, inline=True)
cb = fig.colorbar(cf, ax=ax, label='Elevation (m)')
ax.set_aspect('equal')                    # maps must not stretch
ax.set_xlabel('Easting (m)')
ax.set_ylabel('Northing (m)')
```

```python
# Raster field via imshow — grid extent sets the axes, origin sets row order
fig, ax = plt.subplots(figsize=(7, 5))
im = ax.imshow(z, origin='lower', extent=[0, 80, 0, 60],
               cmap='Blues', aspect='equal')
fig.colorbar(im, ax=ax, label='Elevation (m)')
```

---

## 9. Saving

```python
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(t, q)

fig.savefig('hydrograph.png', dpi=300, bbox_inches='tight')      # screen / slides
fig.savefig('hydrograph.pdf', dpi=300)                            # vector, for print
fig.savefig('hydrograph.svg')                                     # editable vector
# plt.show()
```

**Rule of thumb:** `dpi=150` for screen, `dpi=300` for print, PDF/SVG whenever
the figure goes into a WeasyPrint report — raster PNG at 300 dpi is also fine
and more predictable in print CSS.

**Gotcha:** `savefig` before `plt.show()`. `show()` clears the current figure
in some backends, and a blank file is the classic result.

---

## 10. Hydraulics Plots

```python
# Hydrograph with peak annotated
t_h = np.arange(0, 25, 1.0)                          # hours
q_h = 40 * np.exp(-((t_h - 6) ** 2) / 8) + 5         # m3/s

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t_h, q_h, color='#0072B2')
i = int(q_h.argmax())
ax.annotate(f'{q_h[i]:.1f} m3/s', xy=(t_h[i], q_h[i]),
            xytext=(t_h[i] + 3, q_h[i]), arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('Time (h)')
ax.set_ylabel('Discharge (m3/s)')
ax.set_title('Storm hydrograph')
```

```python
# Rating curve on log-log with the fitted power law annotated
h_obs = np.array([0.42, 0.68, 0.95, 1.30, 1.72, 2.15, 2.60, 3.05])
q_obs = np.array([0.35, 1.10, 2.40, 5.10, 9.80, 16.4, 24.9, 35.6])
bb, log_a = np.polyfit(np.log(h_obs), np.log(q_obs), 1)
a = np.exp(log_a)
h_line = np.logspace(np.log10(h_obs.min()), np.log10(h_obs.max()), 50)

fig, ax = plt.subplots(figsize=(6, 5))
ax.loglog(h_obs, q_obs, 'o', color='#0072B2', ms=6, label='observed')
ax.loglog(h_line, a * h_line**bb, '-', color='#D55E00',
          label=f'Q = {a:.2f} h^{bb:.2f}')
ax.set_xlabel('Stage h (m)')
ax.set_ylabel('Discharge Q (m3/s)')
ax.grid(True, which='both', alpha=0.3)
ax.legend()
ax.set_title('Rating curve')
```

```python
# Gumbel / return-period plot with plotting positions
amax = np.array([8.22, 8.84, 9.01, 8.85, 9.40, 9.39])      # m3/s, annual maxima
n_y = len(amax)
rank = np.arange(1, n_y + 1)
T = (n_y + 1) / rank[::-1]                                  # empirical return period
reduced = -np.log(-np.log(1 - 1 / T))                       # Gumbel reduced variate
slope, icpt = np.polyfit(reduced, np.sort(amax), 1)

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(reduced, np.sort(amax), 'o', color='#0072B2', label='annual maxima')
ax.plot(reduced, icpt + slope * reduced, '-', color='#D55E00',
        label=f'fit: {icpt:.2f} + {slope:.2f} u')
ax.set_xlabel('Gumbel reduced variate  u = -ln(-ln(1 - 1/T))')
ax.set_ylabel('Annual maximum Q (m3/s)')
ax.legend()
ax.set_title(f'Flood frequency — Q100 ≈ {icpt + slope * (-np.log(-np.log(1 - 1/100))):.1f} m3/s')
```

```python
# Channel cross-section with water surface
x = np.array([0, 2, 5, 8, 11, 14, 16])                      # m across section
bed_z = np.array([4.2, 3.0, 1.5, 1.0, 1.6, 3.1, 4.0])       # m elevation
water_level = 2.6                                           # m

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(x, bed_z, color='#444444', marker='o', ms=4, label='bed')
ax.fill_between(x, bed_z, water_level, where=bed_z <= water_level,
                color='#56B4E9', alpha=0.5, label='flow')
ax.axhline(water_level, color='#0072B2', linestyle='--',
           label=f'WS {water_level:.1f} m')
ax.set_xlabel('Distance across channel (m)')
ax.set_ylabel('Elevation (m)')
ax.legend()
ax.set_title('Cross-section')
```

```python
# Longitudinal profile: thalweg and water surface
dist_km = np.array([0, 1.5, 3.0, 4.5, 6.0, 7.5, 9.0])
bed_el = np.array([210, 196, 184, 173, 163, 155, 148])      # m

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(dist_km, bed_el, color='#444444', marker='o', ms=4)
ax.plot(dist_km, bed_el + 1.8, color='#0072B2', linestyle='--',
        label='water surface (+1.8 m)')
ax.fill_between(dist_km, bed_el, bed_el + 1.8, color='#56B4E9', alpha=0.4)
ax.set_xlabel('Chainage (km)')
ax.set_ylabel('Elevation (m)')
ax.legend()
```

---

## 11. Common Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| Blank or wrong content in the saved file | `plt.show()` called before `savefig` | Save first, show last |
| Second figure keeps drawing on the first | Bare `plt.plot` uses the current global axes | Always `fig, ax = plt.subplots()` and call `ax.plot` |
| `tight_layout` warns or ignores labels | It cannot handle constrained-layout features | Use `layout='constrained'` at figure creation |
| Font size unchanged when dpi goes up | `dpi` scales pixels, not point sizes | Set `font.size` and `figsize`, not font-in-pixels |
| Date axis ticks show numbers or overlap | No locator/formatter set | `mdates.MonthLocator()` + `DateFormatter` + `autofmt_xdate()` |
| Legend covers the curve | `loc='best'` picked the wrong corner | Place explicitly (`'upper left'`) or put it outside with `bbox_to_anchor` |
| Colour cycle restarts unpredictably between figures | `plt.style.use` resets `axes.prop_cycle` | Set `ax.set_prop_cycle(color=OKABE_ITO)` after styling |
| `plt.style.use` undercuts your rcParams | It overwrites everything set before | Call styles first, then `rcParams.update` |
| `imshow` grid looks flipped vertically | Row 0 is drawn at the top by default | `origin='lower'` |

---

## 12. Fast Recall Block

```python
fig, ax = plt.subplots(figsize=(8, 4.5), layout='constrained')   # default entry
ax.plot(x, y, color='#0072B2', label='series'); ax.legend()
ax.set_xlabel('Time (h)'); ax.set_ylabel('Q (m3/s)')             # units in labels
ax.set_yscale('log'); ax.grid(True, which='both', alpha=0.3)     # log + grid
ax2 = ax1.twinx(); ax2.invert_yaxis()                            # second axis / hyetograph
ax.annotate('peak', xy=(xp, yp), xytext=(xp+3, yp), arrowprops=dict(arrowstyle='->'))
ax.text(0.02, 0.95, 'note', transform=ax.transAxes, va='top')    # corner note
fig.savefig('out.png', dpi=300, bbox_inches='tight')             # save BEFORE show
```
