# A Real Notebook

Everything else in Beyond the Desktop was written to teach you something. This
folder was not. It is two of my own learning records, unedited — including the
mistakes, the dead ends, and the sentences I would write differently now.

It is here because a clean explanation can leave you with the impression that
people who understand computers think in clean lines. They do not. They type
something wrong, stare at it, guess, guess again, and eventually work out what
actually happened. This is what that looks like from the inside.

Read it after you have tried a little Python of your own. It will mean more when
you have already been stuck once.

## The two journeys

| Folder | What it is | Why it is here |
|---|---|---|
| [`1 - Learning Git.md`](<./1 - Learning Git.md>) | A conversation, written while learning Git for the first time | It shows the argument, not the answer |
| [`2 - Python Journey`](<./2 - Python Journey/>) | Notebooks and scripts from about a year of learning | It shows the mess behind the skill |

## The book behind the notebooks

[`3 - The book behind the basics.md`](<./3 - The book behind the basics.md>)
explains one thing you should know before you read the notebooks: the folder
names in there are not mine, they are chapter titles from **Python by Example**
by Nichola Lacey (2019), which is sitting in this folder as a PDF.

Those chapters — lists, tuples, dictionaries, numeric arrays, 2D lists, text
files, CSV files — are where the work in `2 - Python Journey` came from, and I
would rather you did them than read my attempts at them. They are the edge cases
that pandas hides from you, and the reason its silent wrong answers are so hard
to spot if you have never written the parsing by hand.

## How to read the Git story

It is a dialogue. One voice explains, the other interrupts. Watch who is
driving: the learner refuses a suggestion, demands an explanation of a flag,
and gets a whole paragraph because they asked. At one point the learner is
told to save a commit message in an editor, discovers it is Vim, and panics
about how to get out — which is a completely normal thing to panic about.

The part I actually want you to notice is the argument. "Emm NO.. i want to use
ssh." Nothing in that exchange would have happened if the learner had simply
accepted the first instruction. That refusal is the skill this whole
environment is trying to build.

There is also this, halfway down, which I left in because it is true:

> i mocked you for forgeting and i was the bucket who licked memories..

Losing work happens. Losing your place happens. The useful response is to
laugh, then run `git status`.

## How to read the notebooks

Never opened a `.ipynb` file? Read [`Jupyter Notebooks`](<../04 - SCIENTIFIC PYTHON/Jupyter Notebooks.md>) first — it explains what the format is, how to run one in VS Code, Google Colab or JupyterLab, and why hiding outputs or running cells out of order can fool you.

Open one, read the cells, run them. Some will fail. That is not damage to the
material — that is the material.

- `Numpy/5_weeks_plan.ipynb` — a study plan written for one person, not for a
  course. Note that it ends with "then read scipy source code", because the
  point of learning the tool is to stop needing to be taught it.
- `Challanges/First Week.ipynb` — cleaning dirty price data. The code is
  written twice: once awkwardly, then again after it became clear what the
  awkwardness was.
- `Numerical Method/Bisection method.ipynb` — an engineering method implemented
  by hand before using a library for it.
- `WNTR/first.py` — a first attempt at a real hydraulics library.

The examples are about wells, rainfall, hydraulic gradient and dam overflow,
because that is the work I was doing. Yours will be about something else. The
subject does not matter; the shape of the effort does.

## Three rules for this folder

1. **Do not trust these files.** They are not models of correct code. Some
   cells are wrong, some are half-finished, and some comments are wrong about
   what the line does.
2. **Try to find the errors before opening `ERRORS.md`.** The habit of noticing
   that something is off is worth more than the fix.
3. **Expect your own notebook to look worse.** Mine was written over months,
   with help, at different levels of understanding. Yours will start the same
   way, and that is the correct starting point.

## What you should take from it

Not the code. The posture: try it, look at what happened, change one thing,
and keep a written record of what surprised you. That record is the only part
that has lasting value — the code becomes obsolete, the notes stay useful.

When you have kept notebooks of your own for a few months, come back and read
one of these again. You will notice different things, and you will be able to
see exactly how far you have moved.
