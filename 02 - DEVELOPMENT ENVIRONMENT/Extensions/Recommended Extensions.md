# Recommended Extensions

## What an extension is

An **extension** is an add-on for VS Code that gives it extra abilities. An editor on its own knows how to display and edit text. A Python extension teaches it about Python: colours for keywords, completions for names, and how to start the interpreter.

An extension does **not** install Python. It is a bridge between the editor and an interpreter that already exists. That is why [Installing Python](../Python%20Setup/Installing%20Python.md) comes before this page.

## Why not install everything?

Extensions are convenient, but each one adds something to learn and something that can behave unexpectedly. A small, justified set is easier to understand than a large collection you installed "just in case". Add an extension when you have a task it solves.

## The essential one

**Python — published by Microsoft.** This is the extension used throughout these materials. It provides:

- syntax colours and brackets matching;
- the **Select Interpreter** command;
- running a file from the editor;
- debugging support (see [Running and Debugging](../VS%20Code/Running%20and%20Debugging.md));
- Pylance, which offers completions and shows information about functions as you hover over them.

Check the publisher name before installing. Extension names are not unique, and a lookalike is not the same tool.

## Optional, with a reason

| Extension | Why you might want it | When |
|---|---|---|
| **Jupyter** (Microsoft) | Opens `.ipynb` notebooks, which mix code, output, and notes — see [Jupyter Notebooks](<../../04 - SCIENTIFIC PYTHON/Jupyter Notebooks.md>) | When working with notebooks, including those in `08 - A REAL NOTEBOOK` |
| **GitLens** | Shows line-by-line history in the editor | After Git makes sense; not needed to learn Git itself |
| **EditorConfig for VS Code** | Applies formatting rules from a project's `.editorconfig` file | When a project asks for consistent formatting across editors |

None of these is required for this section or the next one. Jupyter becomes relevant when you reach [`04 - SCIENTIFIC PYTHON`](<../../04 - SCIENTIFIC PYTHON/README.md>), and GitLens only after you have used Git for a while.

## How to install

1. Open the Extensions view with Ctrl+Shift+X (Cmd+Shift+X on macOS).
2. Search for the exact name, for example `Python`.
3. Check the publisher and read a sentence of the description.
4. Click **Install**. If asked to reload the window, do so.

To check an extension is working, open a `.py` file: keywords should be coloured and hovering over `print` should show a short description. If that does not happen, return to [Setting Up VS Code](../VS%20Code/Setting%20Up%20VS%20Code.md) and check the interpreter selection.

## Common mistakes and misconceptions

- **Installing an extension instead of Python.** The extension cannot run code on its own.
- **Ignoring the publisher.** Several extensions share similar names. The official Python extension is published by Microsoft.
- **Installing many extensions at once.** If something breaks, you will not know which one did it.
- **Assuming an extension is teaching you.** It provides features; you still decide what the code means.
- **Trusting completions blindly.** A suggested method may exist but not be the right one. Check the [official documentation](https://docs.python.org/3/) when a completion is unfamiliar.

## Further reading

- [Visual Studio Marketplace](https://marketplace.visualstudio.com/) — where extensions are published.
- [VS Code Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial) — official guide to Python features in the editor.

## Small exploration task

Install the Python extension if it is not already present. Open `01_variables_and_output.py` from the [examples](<../../01 - PYTHON/Examples/>) and hover over `print`. Write down what VS Code shows. Now temporarily disable the extension, reload the window, and look at the same file. Re-enable it. Describe the difference in your own words — that difference is the extension's job.
