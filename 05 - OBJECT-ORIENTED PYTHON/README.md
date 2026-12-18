# Object-Oriented Python

This section introduces classes and objects. It comes last because classes solve an organisational problem that you can only appreciate after writing programs that became awkward to manage.

## What is here

| File | Purpose |
|---|---|
| [`Classes and Objects`](<./Examples/Classes%20and%20Objects.md>) | What a class is, why it exists, and how instances, attributes, methods, `self`, and `__init__` fit together. |
| [`gauge.py`](<./Examples/gauge.py>) | A small runnable example you can change and break. |
| [`Exercises`](<./Exercises/Exercises.md>) | Predict, explain, fix, modify, and decide tasks. |
| [`Solutions`](<./Exercises/Solutions.md>) | Separate explanations for the exercises. |
| [`Official Resources`](<./Reading/Official%20Resources.md>) | A short list of authoritative references. |

## Why this section exists now

Early programs are naturally procedural: data in variables, functions that transform it, a linear flow from input to output. That works well. The trouble starts when you have several related things — two gauges, three accounts, ten sensors — and every function needs to receive a growing collection of dictionaries describing them.

A class lets you put the data and the behaviour that belongs to it in one place. `north.add_reading(2.4)` says something that `add_reading(north, 2.4)` says less clearly: the reading belongs to that gauge, and the gauge knows what to do with it.

Classes are a tool, not a requirement. Many good programs use few of them. The goal here is to recognise when the tool helps, not to write everything as a class.

## Prerequisites

You should be comfortable with:

- functions, parameters, and return values;
- dictionaries and lists;
- the idea that a variable name refers to an object.

These come from [`01 - PYTHON`](<../01 - PYTHON/README.md>). You do not need NumPy or Git for this section, though both are useful in the projects that follow.

## What comes next

With procedural and object-oriented tools available, you are ready for [`06 - PROJECTS`](<../06 - PROJECTS/>): planning, building, documenting, and revising something of your own. The [Hydro-Freq repository](https://github.com/oct9bre/hydro-freq) can then be read as a case study of a real package and CLI — one small part at a time.
