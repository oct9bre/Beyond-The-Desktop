# Running and Debugging

## What is it?

A **debugger** is a tool that runs your program while letting you pause it, look at the values it holds, and continue one step at a time. A **breakpoint** is a marker you place on a line: when execution reaches that line, the program stops.

This is not a different way of running code. It is the same interpreter, with a control panel attached.

## Why does it exist?

`print()` answers "what is this value at this moment?" — if you remembered to add it and then remove it. A debugger answers the same question without changing the program. It is especially useful when:

- a loop produces the wrong total on one particular iteration;
- a variable has a value you did not expect;
- a function is called with arguments you did not intend.

Using a debugger is another form of reading an error, not an admission that the code is bad.

## What problem does it solve?

Consider a function that adds up readings above a threshold and returns a result two too large. Staring at the code tells you little. Pausing inside the loop and watching `total` and `value` change shows exactly which iteration added the wrong thing. The debugger turns a guess into an observation.

## How does it work?

Open `total_above.py` containing:

```python
def total_above(values, limit):
    """Add up the readings strictly greater than limit."""
    total = 0
    for value in values:
        if value > limit:
            total = total + value
    return total

readings = [1, 3, 5, 2]
print("Total above 2:", total_above(readings, 2))
```

1. Click in the **gutter** — the narrow space left of the line numbers — next to `total = total + value`. A red dot appears: that is the breakpoint.
2. Press **F5** or open the Run and Debug view with **Ctrl+Shift+D** (Cmd+Shift+D on macOS) and start debugging. For a single Python file, VS Code uses the selected interpreter; no extra configuration is needed.
3. The program stops at the breakpoint. The line about to run is highlighted. The **Variables** panel shows `total`, `value`, `limit`, and `readings`.
4. Press **F10** (Step Over) to run one line. Watch `total` change from `0` to `3`, then to `8`.
5. Press **F5** (Continue) to run to the next breakpoint or to the end. The result `Total above 2: 8` appears in the terminal.

Useful controls:

| Control | Shortcut | Meaning |
|---|---|---|
| Continue | F5 | Run until the next breakpoint or the end. |
| Step Over | F10 | Run one line; treat a function call as one line. |
| Step Into | F11 | Enter a function call to see its lines. |
| Step Out | Shift+F11 | Finish the current function and return to the caller. |
| Restart | Ctrl+Shift+F5 | Start the program again from the top. |
| Stop | Shift+F5 | End the debugging session. |

The **Call Stack** panel shows which function called which. The **Debug Console** can evaluate expressions using the current values — try typing `value * 2` while paused.

## Practical examples

Change one line in the example so it shows a mistake:

```python
total = total + len(values)
```

Run the debugger again. On the first pass you will see `total` become `4`, not `1`. The mistake is visible at the moment it happens, instead of hidden inside a final answer. Now undo the change and run it normally once — the contrast is the point of the exercise.

For a loop that runs a thousand times, a breakpoint that stops every pass is tedious. Right-click the breakpoint and set a **condition**, such as `value > 4`, so it only stops on interesting iterations. Check the official [debugging guide](https://code.visualstudio.com/docs/editor/debugging) for the exact menu in your version.

## When to use a debugger and when to use `print`

- Use `print` for a quick check, a long-running script, or a program whose output you want to keep.
- Use a debugger when you need to inspect many values at one moment or follow a loop step by step.
- Use neither until you have predicted what you expect. Without a prediction, an observed value means less.

## Common mistakes and misconceptions

- **Forgetting to save.** The debugger runs the saved file, not the text in the editor.
- **Stepping over the line you care about.** F10 treats a function call as a single step. Use F11 if the interesting behaviour is inside that function.
- **Too many breakpoints.** Ten stops you every time. Start with one.
- **Assuming the debugger fixes logic.** It shows you what happens. You still decide what should happen.
- **Debugging the wrong file.** Check the filename in the Run and Debug panel and the folder shown in the terminal.
- **Skipping the prediction.** Before stepping, say what you expect `total` to become. That is what turns stepping into learning.

## Expected result

You can pause a running program, read current values, step through a loop, and explain which iteration caused a wrong result.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Breakpoint is grey | The Python extension may not be active, or the file is not saved. |
| Program does not stop | The line may never execute; add a breakpoint on the function call. |
| Variables panel is empty | You may have stopped between files; check the Call Stack. |
| A message asks for a launch configuration | For a single file, `Python File` / `Current File` is enough. A `launch.json` is only needed for more complex setups. |

## Independent challenge

Take the rainfall example from [Loops](<../../01 - PYTHON/Basics/Loops.md>) and set a breakpoint inside the loop. Predict `total` and `wet_days` before each of the first three iterations, then step through and check. Write down any mismatch and explain it.

## Further reading

- [VS Code: debugging](https://code.visualstudio.com/docs/editor/debugging) — official guide to the controls and panels.
- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html) — what Python reports when something goes wrong.
