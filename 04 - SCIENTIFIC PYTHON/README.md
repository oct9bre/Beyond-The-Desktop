# Scientific Python

This section introduces the libraries that make Python useful for numerical and data work: NumPy, Pandas, Matplotlib, and SciPy. They are added now because you can already write loops and functions, and because there is real work they do better than plain Python.

## What is here

| File | What it covers |
|---|---|
| [`Jupyter Notebooks`](<./Jupyter%20Notebooks.md>) | What a `.ipynb` file is, where to open one (VS Code, Google Colab, JupyterLab), and why notebooks matter in an engineering workflow. Read before the libraries. |
| [`Virtual Environments`](<./Virtual%20Environments.md>) | Giving each project its own set of installed packages, and why that matters. Start here. |
| [`NumPy/Arrays`](<./NumPy/Arrays.md>) | The array, element-wise computation, broadcasting, and why it is faster than looping over lists. |
| [`Pandas/DataFrames`](<./Pandas/DataFrames.md>) | Labelled tables, selecting and filtering data, grouping, and missing values. |
| [`Matplotlib/Plotting`](<./Matplotlib/Plotting.md>) | Figures, axes, labels, and saving plots that communicate something. |
| [`SciPy/SciPy`](<./SciPy/SciPy.md>) | What SciPy adds beyond NumPy, using statistics and fitting as examples. |

NumPy, Pandas, Matplotlib and SciPy each also contain a `Reference.md`: the
complete command list for that library, written for lookup rather than for
reading. Use it when you know what you want to do and cannot remember the
syntax — not as a second lesson.

## Why these libraries matter

Plain Python can do arithmetic on a list of numbers. It cannot do it quickly on a million numbers, it has no concept of a labelled column, and it has no plotting system. These libraries fill those gaps:

- **NumPy** stores numbers in compact arrays and applies operations to whole arrays at once.
- **Pandas** organises data into tables with named rows and columns.
- **Matplotlib** turns data into figures you can inspect and share.
- **SciPy** provides established algorithms for statistics, optimisation, integration, and more.

They form a stack: Pandas tables are built on NumPy arrays, Matplotlib plots them, and SciPy analyses them. Learning them in that order makes each one easier.

## Prerequisites

- Comfort with variables, loops, data structures, and functions from [`01 - PYTHON`](<../01 - PYTHON/README.md>).
- Python installed and a working editor from [`02 - DEVELOPMENT ENVIRONMENT`](<../02 - DEVELOPMENT ENVIRONMENT/README.md>).
- Basic Git from [`03 - GIT AND GITHUB`](<../03 - GIT AND GITHUB/README.md>) is helpful but not required to read the guides.

You do not need a statistics background. Each guide explains the idea it uses. Statistical terms are introduced gradually and linked to the official documentation.

## A note about scope

These guides do not try to replace the official documentation of four large libraries. They teach the mental model and the few operations you will use first. When you need a specific function, read the official reference linked at the end of each guide — that is the habit this environment is meant to build.

The [Hydro-Freq repository](https://github.com/oct9bre/hydro-freq) is a real example of this stack in use. Its [public README](https://github.com/oct9bre/hydro-freq) lists NumPy, SciPy, Pandas, and Matplotlib as runtime dependencies. You can study one small part of it later without needing to understand the whole tool.

## What comes next

When you have written programs where data and behaviour belong together, move to [`05 - OBJECT-ORIENTED PYTHON`](<../05 - OBJECT-ORIENTED PYTHON/README.md>). Classes are introduced last because they solve an organisational problem you can only appreciate after writing procedural programs that became awkward to manage.
