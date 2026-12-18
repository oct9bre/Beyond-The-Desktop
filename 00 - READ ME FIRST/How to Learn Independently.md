# How to Learn Independently

## What "independent" means here

Independent does not mean knowing everything, and it does not mean never asking for help. It means being able to make progress when nobody is standing next to you:

- You can work out what an unfamiliar piece of code does.
- You can find an answer in documentation instead of guessing.
- You can read an error message and decide what to try next.
- You can tell when an explanation is unclear, and look for a better one.

These are habits, not talents. They come from practising a specific loop.

## The basic loop

Use this whenever you meet a new concept:

1. **Predict.** Before running code, say what you think will happen. Guessing wrong is useful — it shows you where your mental model differs from reality.
2. **Run.** Actually execute the code. Use the smallest example that shows the behaviour.
3. **Compare.** Look at the difference between your prediction and the result. Name the difference precisely: "I expected a number, got text" is more useful than "it broke".
4. **Change one thing.** Alter a value, a condition, or a line, and run again. One change at a time keeps the cause visible.
5. **Explain.** Put the idea into your own words without looking at the source. If you cannot, you have found the part to revisit.

A tiny example. Predict both lines before running anything:

```python
print(2 + 3)
print("2" + "3")
```

The first prints `5`. The second prints `23`, because `+` means concatenation for text. If that surprised you, the surprise is the lesson: the same symbol can behave differently depending on the kind of value it receives.

## Reading documentation

Official documentation is often written for reference, not as a story. It can feel terse. That is normal, and it gets easier with practice.

How to approach it:

- **Start with a tutorial**, then use the reference. A tutorial gives you a path; a reference gives you complete, precise details. Python has both: the [tutorial](https://docs.python.org/3/tutorial/index.html) and the [library reference](https://docs.python.org/3/library/index.html).
- **Check the version.** Documentation pages usually have a version selector. Python 2 instructions are obsolete; use Python 3 documentation.
- **Search inside the page** with Ctrl+F (Cmd+F on macOS). Reference pages are long; you rarely read them from top to bottom.
- **Read the examples first.** A short code block often explains a function faster than three paragraphs of prose.
- **Use the [glossary](https://docs.python.org/3/glossary.html)** when a term is unfamiliar. Terms such as *iterable*, *expression*, or *mutable* appear everywhere, and they have precise meanings.
- **Search the web with a site filter**, for example `site:docs.python.org/3 str.strip`. Prefer an official page over a blog post when both explain the same thing.

You are allowed to stop reading a page once you have the answer. Documentation is a tool, not an assignment.

## Treating errors as information

An error is the program reporting exactly where its understanding and yours diverged. The instinct to panic or to change several things at once is understandable, but it throws away the information.

A general approach:

1. Read the **last line** first. It usually names the error type and gives a message.
2. Find the **first line that points to your own code**, with a filename and line number.
3. Look at that line and the lines just above it. What did the program assume that was not true?
4. **Reduce the problem**: copy the failing part into a tiny file and remove everything unrelated. If the error disappears, something you removed caused it.
5. Search the **exact error message** if you are still stuck, then compare the explanation with your own code.
6. Change one thing, run again, and note what happened.

For the anatomy of a Python traceback and a list of common error types, see [Reading Errors](../01 - PYTHON/Basics/Reading%20Errors.md).

## Struggling productively

Being stuck is not the same as failing. It becomes wasteful only when you stay stuck without a strategy.

- Give a real problem a real attempt — roughly 15 minutes of focused effort — before looking for help.
- When the attempt fails, **shrink the question**. "My program is broken" cannot be investigated; "this function returns `None` when I expect a number" can.
- Change one thing and observe. Random edits teach you nothing about cause and effect.
- Explain the problem out loud or in notes. Problems often become clearer when stated precisely.
- Step away briefly. Returning with fresh attention is not cheating.
- Ask for help with a specific question. "How do I make this work?" gives the other person nothing to work with.

## Asking a useful question

The same structure works for a search query, a forum post, or a message to a friend:

```
What I want to do: ...
What I tried: ...
What I expected: ...
What happened instead (exact error message): ...
The smallest code that shows it: ...
Python version and operating system: ...
```

Including the smallest reproducing example is the single most helpful thing you can do. If you cannot build one, that is itself useful information: it means you have not yet isolated which part is responsible.

## Keep a notebook

A plain Markdown file, a physical notebook, or a folder of scratch files is enough. Record:

- What you were trying to do.
- What surprised you.
- The exact error and what actually fixed it.
- The explanation **in your own words**, not a copy of the docs.

Writing "I thought `range(1, 5)` included 5; it stops before 5" is far more valuable than copying a definition of `range`. Your notebook becomes a map of your own misunderstandings, which is exactly what a personal learning environment should contain.

If you have never written a Markdown file, the symbols take ten minutes:
[`Markdown for Notes`](<../07 - LIBRARY/Cheat Sheets/Markdown for Notes.md>). Copy
the patterns, do not memorise them.

## How do I know I am ready to move on?

You do not need perfect recall. You are ready when you can:

- Explain the concept in your own words without looking.
- Use it in a small program you wrote yourself.
- Recognise when it is the wrong tool for the job.
- Read a short piece of code that uses it and say what happens.

If you can do three of these four, continue and revisit later. Waiting for total certainty slows learning more than a quick review does.

## Small exploration tasks

1. Take `print(2 + 3)` and change exactly one character. Predict the result, run it, and explain the difference.
2. Look up *expression* in the [Python glossary](https://docs.python.org/3/glossary.html). Write your own definition, then find a line of code in the examples that contains an expression.
3. Deliberately misspell a variable name in a tiny script. Read the error, then fix it without changing anything else.
4. Find the documentation page for one built-in function you have used, such as `print` or `len`. Read only the first paragraph and one example. Write down one detail you did not know before.
