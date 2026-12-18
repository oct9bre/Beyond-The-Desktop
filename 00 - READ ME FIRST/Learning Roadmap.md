# Learning Roadmap

This is a map, not a schedule. It shows why the topics are ordered the way they are and roughly where each folder fits. You can move back and forth; nothing here has to be finished before you glance at the next stage.

**Labels:** **Essential** means you will need this for almost anything that follows. **Optional** means it depends on what you want to build. **Later** means there is no reason to learn it yet.

## The stages

| Stage | Folder | Status | You are ready to move on when… |
|---|---|---|---|
| 0. Orientation | [`00 - READ ME FIRST`](<./Welcome.md>) | Essential | You know how to use a guide and where to find help. |
| 1. Python fundamentals | [`01 - PYTHON/Basics`](<../01 - PYTHON/Basics/>) | Essential | You can write a short program using variables, conditions, loops, lists, dictionaries, and functions. |
| 2. Experiment freely | [`01 - PYTHON/Examples`](<../01 - PYTHON/Examples/>) and [`Exercises`](<../01 - PYTHON/Exercises/>) | Essential | You can predict, modify, and debug small programs without a step-by-step recipe. |
| 3. Development environment | [`02 - DEVELOPMENT ENVIRONMENT`](<../02 - DEVELOPMENT ENVIRONMENT/>) | Essential at this point | You can run your code from a terminal and organise files in a project folder. |
| 4. Git and GitHub | [`03 - GIT AND GITHUB`](<../03 - GIT AND GITHUB/>) | Essential once you want history or sharing | You can save changes, go back to an earlier version, and publish a repository. |
| 5. Scientific Python | [`04 - SCIENTIFIC PYTHON`](<../04 - SCIENTIFIC PYTHON/>) | Optional, central for data and engineering work | You can load data, compute with arrays, and make a plot you can explain. |
| 6. Object-oriented Python | [`05 - OBJECT-ORIENTED PYTHON`](<../05 - OBJECT-ORIENTED PYTHON/>) | Later — after Stage 2 feels easy | You can say what problem a class solves in a program you have already written. |
| 7. Independent projects | [`06 - PROJECTS`](<../06 - PROJECTS/>) | Essential | You can plan, build, document, and revise something of your own. |
| Reference shelf | [`07 - LIBRARY`](<../07 - LIBRARY/>) | Use throughout | You know which resources you trust and when to reach for them. |

## What each stage is really about

### 0. Orientation

Learn how to learn here. Read [Welcome](<./Welcome.md>) and [How to Learn Independently](<./How to Learn Independently.md>). The habits in the second file matter more than any single topic in this roadmap.

### 1. Explore Python examples and fundamentals

Start with [How Python Runs Code](<../01 - PYTHON/Basics/How%20Python%20Runs%20Code.md>), then variables and types, conditions, loops, data structures, and functions. Keep programs tiny. The goal is a working mental model, not a large project.

### 2. Become comfortable experimenting

Use the [examples](<../01 - PYTHON/Examples/>) and [exercises](<../01 - PYTHON/Exercises/Exercises.md>). Spend time on the tasks that ask you to predict an output or find a bug. Read [Reading Errors](<../01 - PYTHON/Basics/Reading%20Errors.md>) when an error confuses you — it will keep confusing you until you can read it.

### 3. Set up a development environment

Only now does an editor and a proper Python installation become interesting: you have code you want to keep and run repeatedly. Learn what an interpreter is, what an extension does, and how to move around a terminal. The [VS Code documentation](https://code.visualstudio.com/docs) is the source of truth for editor details.

Once a terminal stops being frightening, [`10 - YOUR MACHINE`](<../10 - YOUR MACHINE/README.md>) is where you make the tool your own — the configuration that limits what it may do, and an agent that refuses to write your code for you.

### 4. Learn Git and GitHub

Once you care about earlier versions of your work, Git stops being abstract. Clone a repository, change something small, and track the change. Use the [Git documentation](https://git-scm.com/doc) and [GitHub documentation](https://docs.github.com/) rather than memorising a list of commands.

### 5. Discover scientific Python

NumPy, Pandas, Matplotlib, and SciPy solve problems that plain Python lists do not: efficient numerical work, labelled data, plots, and scientific algorithms. This stage is optional in the sense that a web application may never need it — but for engineering and data work it is central. Most of this work starts in a notebook: read [Jupyter Notebooks](<../04 - SCIENTIFIC PYTHON/Jupyter Notebooks.md>) for what a `.ipynb` is and where to run one (VS Code, Google Colab, JupyterLab). See the [official docs](https://numpy.org/doc/) for NumPy.

### 6. Introduce object-oriented programming

Classes are introduced here, not at the beginning. They make sense once you have written procedural programs that became awkward to organise. If you have not yet felt that awkwardness, this stage can wait.

### 7. Build independent projects

A project is where the previous stages become one skill: choosing a problem, structuring code, documenting it, versioning it, and improving it after it works. The [Starter Project](<../06 - PROJECTS/Starter Project/>) and [Ideas](<../06 - PROJECTS/Ideas/>) folders support this. A real tool such as [Hydro-Freq](https://github.com/oct9bre/hydro-freq) — a Python package and CLI for flood-frequency analysis of an Annual Maximum Series — can be studied as a case study later. You do not need to understand a whole application to learn from one part of it.

## A possible first week

This is an example, not a rule:

1. Read the three files in `00 - READ ME FIRST`.
2. Read the [Python section overview](<../01 - PYTHON/README.md>) and the first three basics guides.
3. Run every example in [`01 - PYTHON/Examples`](<../01 - PYTHON/Examples/>) after predicting its output.
4. Do four or five [exercises](<../01 - PYTHON/Exercises/Exercises.md>) and check your reasoning against the separate solutions file.
5. Try one [challenge](<../01 - PYTHON/Challenges/Challenges.md>) without looking for an answer.

If that takes three weeks, that is fine. If you finish it in two days and want to build something, build something.

## Revisiting

The stages are not one-way. You will come back to variables when a function behaves strangely, to errors when a library raises something unfamiliar, and to documentation habits throughout. Returning to a topic with a real question in mind teaches more than reading it a second time passively.
