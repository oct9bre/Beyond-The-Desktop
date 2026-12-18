# Jupyter Notebooks

## What is it?

A Jupyter notebook is a document that mixes **code**, the **output** of that code, and **notes** in the same file. The file ends in `.ipynb` (short for IPython Notebook). Instead of one long program that runs from top to bottom, a notebook is a sequence of **cells**:

- a **code cell** holds Python. You run it, and its result — a number, a table, a plot, a message, an error — appears directly underneath.
- a **markdown cell** holds ordinary writing: headings, explanations, equations, links, lists.

The code stays in its cell after it runs, so you can change one line and run that cell again without running the whole file. That single ability is the reason notebooks exist.

## Why does it exist?

Ordinary Python files pretend you know what you are going to do before you do it. That is not how engineering or data work actually goes. In real work you write a few lines, look at the output, notice something odd, change a value, plot it, stare at the plot, check one number by hand, and only then decide what the next step is. The notebook is a workspace shaped around that loop: **run a little, look, think, adjust**.

A terminal or a script makes you rerun everything from the beginning for each small check. A spreadsheet lets you look and adjust instantly, but its cells are a grid of numbers, not named calculations that a colleague can read. A notebook sits between the two: live feedback like a calculator, but with code you can read, explain, version, and rerun.

## What is inside a notebook

You do not need to know the file format, but it helps to know it is just a text file (JSON) containing cells and their saved outputs. That explains both its strengths and its annoyances.

When you open a notebook you are looking at:

- **Cells**, in order. Each one can be run on its own.
- **A kernel** — the Python process that actually runs the cells and remembers their variables. The notebook is only the page; the kernel is the calculator behind it. Two cells in the same session share variables, so defining `q = 12` in one cell makes `q` available in the next.
- **Execution counts** — the `[3]`, `[7]` beside a cell. They record the order cells were run, which is not always the order they appear in.

That last point is the most important thing to understand about notebooks before trusting one. The cells can be run in any order, and the kernel only remembers what happened in the order you clicked. A notebook can look clean on the page while containing a hidden shortcut: cell 5 uses a variable that was defined in cell 9 on an earlier run. This is called **hidden state**, and it is the source of most notebook confusion.

## Where can you run a notebook?

A `.ipynb` file is just a file. You can open it in several different programs, and they all work with the same format. You do not need all three — pick one and stay comfortable in it.

| Tool | What it is | When it is the right choice |
|---|---|---|
| **VS Code** | Your editor, plus the Jupyter extension. Reads and runs notebooks in the same window as the rest of your folder. | Everyday work on a project that is already on your machine. This is the default for this learning path. |
| **Google Colab** | A notebook in the browser at [colab.research.google.com](https://colab.research.google.com/), running on Google's machines. No installation. | A borrowed or weak computer, quick shared exercises, or when you need a library pre-installed. |
| **JupyterLab** (or classic Jupyter Notebook) | The original notebook environment, installed locally. Opens in your browser but runs on your own machine. | Long local analysis sessions, file browsing, and when you want the notebook family without VS Code. |
| **Observable, Databricks, Kaggle**, … | Hosted notebook products built around the same idea. | Specialised work; not required to learn the idea. |

### In VS Code

1. Install the **Jupyter** extension (Microsoft), along with the **Python** extension you already set up in [`02 - DEVELOPMENT ENVIRONMENT`](<../02 - DEVELOPMENT ENVIRONMENT/README.md>). See [Recommended Extensions](<../02 - DEVELOPMENT ENVIRONMENT/Extensions/Recommended Extensions.md>).
2. Open any `.ipynb` file from this repository — for example `08 - A REAL NOTEBOOK/2 - Python Journey/Numerical Method/Bisection method.ipynb`.
3. If asked for a **kernel**, choose the Python interpreter you installed. The kernel is the same Python; the extension is just connecting the notebook cells to it.
4. Click in a cell and press **Shift+Enter** to run it and move to the next one. The first run may ask you to install the `ipykernel` package; accept it.

VS Code also shows a notebook's saved outputs from whoever last ran it, even before you run anything yourself. That is useful — you can read results without executing code — but remember those outputs may come from a different machine.

### In Google Colab

Go to [colab.research.google.com](https://colab.research.google.com/) with a Google account, choose **Upload** (or **File → Open notebook → Upload**) and select an `.ipynb` file from this repository. Run cells with **Shift+Enter**, exactly as in VS Code.

Colab is genuinely useful: nothing to install, common data libraries are already there, and a link can be shared with a classmate or a teacher. Its weaknesses are on the other side of the same coin:

- your file lives in Colab's temporary machine, not your folder — **download it or save it back to Drive** before closing the tab, or you lose the changes;
- notebooks do not automatically see the rest of your project's files; upload them or connect Google Drive;
- sessions shut down after inactivity and every variable is lost;

For a quick experiment in a borrowed lab computer, Colab is excellent. For a project you keep in Git on your laptop, VS Code is less friction.

### In JupyterLab

If you want the standalone notebook experience, install it inside a virtual environment (see [Virtual Environments](<./Virtual%20Environments.md>)):

```bash
pip install jupyterlab
jupyter lab
```

`jupyter lab` starts a small local web server and opens your browser to a file browser rooted where you started it. From there you can create new notebooks, rename files, and open existing `.ipynb` files on your disk. `pip install notebook` installs the older, simpler interface if you prefer a single document window.

The install confusion to avoid: **Jupyter is not a language and not a replacement for Python.** It is a set of tools for running notebooks; the code inside is still normal Python, using the same interpreter and packages. Installing JupyterLab does not install NumPy or Pandas; install those as usual.

## Why this matters for engineering work

Engineering calculations are rarely a straight line from input to answer. You have a method, some data, a formula you are half sure of, and a result that has to be sanity-checked before you believe it. A notebook is a very good electronic lab notebook for that exact process.

Here is what it gives you that a plain script does not:

**You can see the steps.** Load a rainfall file, print its first rows, compute a mean, plot it, and notice a gap. Each step is a cell, and each stays on the page with its output. A colleague — or you in three months — can see the intermediate table instead of guessing what the final number came from.

**Checking a number is cheap.** A miscalculated discharge should be caught by hand before it becomes a design. In a notebook you can put the formula in one cell, the unit conversion in another, and compare them immediately. If a result looks wrong, you change one line and rerun one cell rather than rebuilding the whole program.

**Calculations stay next to their explanation.** The figure, the table, the formula in Markdown, and the paragraph explaining the assumption all live in the same file. A report where the method and the result drifted apart is a real failure mode; in a notebook they are the same document.

**It becomes the report.** Notebooks export to HTML or PDF with code, outputs, and prose together. That is how a lot of exploratory work in hydrology, civil engineering, and research is actually delivered: not a 400-line script and a separate Word document, but a readable record of the analysis.

**You can compare scenarios.** Run a calculation for a 10-year storm, then a 50-year storm, see both plots side by side, change an assumption, and do it again. Each scenario is a cell or a parameter, not a copy of the project folder.

**It works with real messy data.** Engineering data arrives as awkward CSVs, station files, spreadsheets, and exports. The notebook loop — load, inspect, clean, plot, check, repeat — is exactly how you find out what is wrong with a dataset before trusting it in a calculation.

### It also matches how engineering is learned

The chapters of *Python by Example* in [`08 - A REAL NOTEBOOK`](<../08 - A REAL NOTEBOOK/README.md>) talk about parsing files by hand before using pandas. Notebooks are a good place to do both: one cell parses a line with `split(",")`, the next checks the result, the next prints the number of rows. The feedback is immediate, and the mistake stays visible instead of being hidden behind a fixed script. That visible record of mistakes is valuable — this repository's own learning notebooks are deliberately kept with theirs in `ERRORS.md`.

## How to work in a notebook without getting lost

Notebooks are powerful, and a little too forgiving. These habits keep them honest:

1. **Restart and run all before you trust the result.** The kernel menu has "Restart Kernel and Run All Cells" (in VS Code: Restart and Clear Outputs, then Run All). If the notebook only works in the order you happen to have clicked, it is not reproducible. Running top-to-bottom from a fresh kernel is the test.
2. **Explain the "why" in markdown cells.** A notebook of code cells alone is a script with extra steps. Put the question, the assumptions, and what you concluded in text.
3. **One notebook per question.** "Rainfall summary" and "pump head loss" should not sit in the same 80-cell file. When a notebook becomes a scrapbook, split it.
4. **Put imports and configuration in the first cell.** Re-running that cell should be enough to set the scene.
5. **Keep units in names and comments.** `q_m3s`, `head_m`, `rho_kgm3`. Engineering code without units is a source of quiet, expensive errors.
6. **Do not hide failures.** If a cell raised an error and you fixed it, rerun so the final page is clean. If an assumption is still shaky, write that down in a markdown cell.
7. **When the code settles, move it into a `.py` file.** A notebook is for exploring and explaining. Code that will be imported, tested, or shipped belongs in a module (see [`05 - OBJECTIVE-ORIENTED PYTHON`](<../05 - OBJECT-ORIENTED PYTHON/README.md>) and the [Python Journey projects](<../08 - A REAL NOTEBOOK/2 - Python Journey/Projects/>)).

## What notebooks are bad at

Be clear-eyed about the limits, so you use notebooks on purpose:

- **Version control.** A `.ipynb` file stores code, formatting, execution counts, images, and outputs together as JSON. Git sees a huge, noisy diff if you run the notebook again. That is why notebooks are awkward in review and why many people clear outputs before committing. Keep stable code in `.py` files; keep notebooks for analysis and explanation.
- **Hidden state and out-of-order runs.** Already mentioned, and worth repeating: a notebook can lie. Restart and run all.
- **Large outputs.** A single cell that prints 100,000 rows or saves a 10 MB image bloats the file and makes it slow to open. Slice data before printing; save big figures separately.
- **Production code and shared libraries.** Notebooks cannot be imported cleanly, are hard to test, and are fragile as dependencies. They are calculators and lab notes, not the application.
- **Secrets.** A token pasted into a cell is saved in the file's outputs. Never put credentials in a notebook; use environment variables and keep them out of version control.

## Common mistakes and misconceptions

- **"It ran, so it works."** It ran in the order you clicked with this kernel's state. Restart and run all before believing it.
- **"Jupyter is a language."** It is a tool for running notebooks; the code is Python (or R, or Julia, in other kernels). The package is `ipykernel`; the editor extension connects to it.
- **"I need Anaconda for notebooks."** Anaconda bundles Jupyter with hundreds of packages. For this path, a virtual environment with `pip install jupyterlab` or the VS Code Jupyter extension is much smaller and easier to understand.
- **"A notebook should be tidy from the start."** Your notebook is a workspace, not a newspaper. Make a mess while you investigate; delete the dead ends or write down why they failed before you share it.
- **"Colab is my storage."** Colab is a temporary machine. Download the notebook or save it to Drive, then keep the authoritative copy in your folder or repository.
- **Trusting someone else's notebook.** Opening a notebook and pressing Run All runs arbitrary code with whatever access your machine gives it. The same caution applies as with any downloaded program.

## First five minutes

Open one existing notebook from this repository — for instance `08 - A REAL NOTEBOOK/2 - Python Journey/Numerical Method/Bisection method.ipynb` — in VS Code, or upload it to Colab. Then:

1. Run its cells one by one from the top. Notice the `[1]`, `[2]` counters and that each output appears under the cell that made it.
2. Change one number in the code and run that cell alone. The rest of the notebook still contains outputs from the old run.
3. Restart the kernel (Restart and Run All). Every output disappears and is recomputed in order. Now you have seen the hidden state problem and its cure.
4. Add a **markdown cell** above the code: write the question the notebook answers, in your own words.
5. Look at a notebook where something is wrong — pick a cell from `ERRORS.md` — and see if you can spot the mistake before reading the explanation.

## Further reading

- [Jupyter — official site](https://jupyter.org/) and [Jupyter documentation](https://docs.jupyter.org/)
- [VS Code — Working with Jupyter notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [Google Colab — welcome](https://colab.research.google.com/)
- [JupyterLab documentation](https://jupyterlab.readthedocs.io/)
