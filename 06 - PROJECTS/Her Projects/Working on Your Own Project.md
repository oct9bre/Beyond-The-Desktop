# Working on Your Own Project

## Starting

Write a short note before the code: what problem this solves, who will use it, and what the first usable version must do. Two paragraphs are enough. The note stops you from adding features that do not serve the goal.

Then create the folder with at least:

```
project-name/
├── README.md
├── main.py            (or a small package once it grows)
├── requirements.txt   (only if you install third-party packages)
├── .gitignore
└── tests/             (when you start writing tests)
```

Do not start with a complex package layout, build system, or framework. Add structure when the code makes the need obvious. A single file that works is a better starting point than six empty modules.

## Growing the code

A common and healthy progression:

1. One script with a few functions.
2. The script gets long; related functions move into a second file (a **module**).
3. Several modules need to share state; a class may help.
4. Other programs need to use the calculations; the modules become an importable package.

Each step answers a problem you have actually met. If you make the jump early, you spend your time managing structure instead of solving the problem.

## Version control as a working habit

- Commit when something works, not only when everything is finished.
- Write messages that say what changed and why.
- Before a risky change, check `git status` so you know what you might disturb.
- Use a branch for an experiment that could take several commits.
- Never commit credentials, private data, or generated environments. Add `.venv/` and `__pycache__/` to `.gitignore`.

A clean history is not a record of perfection. It is a record of decisions, including the ones you later reversed.

## Documentation while you work

Keep the README honest and current:

- Say what the tool does and what it does **not** do.
- Show one command that actually works.
- Record the conventions you chose — units, file formats, defaults. These are decisions a reader cannot infer safely.
- Write a short note when you change a convention later.

If a README claim stops being true, fix it in the same commit as the code. Documentation that drifts is worse than no documentation, because people trust it.

The same applies inside the file, and it is where most projects quietly die. When a line is there for a reason a reader cannot guess, write the reason next to it. [`09 - CULTURE/My Rules`](<../../09 - CULTURE/My Rules.md>) is about what happens when you do not.

## Reading other projects

To learn from a repository such as [Hydro-Freq](https://github.com/oct9bre/hydro-freq):

1. Read the README for purpose and scope.
2. Look at the folder tree before any source file.
3. Open one small module and read it fully; do not try to understand everything.
4. Read one test to see what behaviour the author considered important.
5. Write down one idea you could use in your own project.

Copying an idea is normal. Copying code without understanding it teaches nothing and often brings dependencies you did not intend.

## Knowing when to stop

Stop adding features when the "must do" list is empty and the tool does what you needed. Then spend a short pass on:

- clearer names;
- removing repeated code;
- one test for the calculation you trust least;
- an honest "Limitations" section.

Resist the urge to polish indefinitely. Finishing a small project and starting another teaches more than endlessly refining one.

## Asking for help

Include the exact command, the exact output, what you expected, and the smallest code that shows the problem. Say what you already tried. This makes it possible for someone else to help — and often reveals the answer while you are writing it down. See [How to Learn Independently](<../../00 - READ ME FIRST/How to Learn Independently.md>).

## Reflecting afterwards

Write five sentences: what you built, what was harder than expected, which document you used, what you would change, and what you want to build next. Keep the note in the repository or your own notebook. That reflection is how a project becomes experience rather than just a folder of files.
