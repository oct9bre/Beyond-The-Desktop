# My Rules

Three rules I work by, and one project I cannot finish because I did not.

## 1. If it exists, someone has already built it in the open

Before you write something, search for it. Not to copy the answer — to see what
the people who met the problem first decided.

If a library does the job, use it. If it almost does, read its source, then
write only the part that is missing. Spending a month rebuilding something that
already exists, and is better tested than yours will be, is the worst trade in
this work.

Search first. Build second.

## 2. Comment everything. More comment than code.

I am not exaggerating, and I am not joking. This is the rule I paid for.

## 3. Do not trust your memory

Not because your memory is bad. Because it is not there when you need it.

The person who wrote this file six months ago is not the person reading it now.
That person knew why every line was there. They did not write it down, and they
are not coming back to explain.

## The project I cannot finish

There is a project on this machine that runs. Nothing in it is broken. I cannot
continue it.

To change anything I have to trace the code back, line by line, working out what
each part was for. Parts of it I can follow. The joins between them I cannot —
nothing says what they were for. The structure turned into spaghetti, and I
cannot untangle it because nobody wrote down the shape it was supposed to have.

That is the cost of not commenting: not an afternoon of tidying. The project.

And you cannot add the comments later. Later, you will not know what you meant —
that is the entire problem. You have to write the comment while you still
understand the line, or it is gone.

## In one line

Write it down while you still know why, because the person who knew is leaving.

---

## A note on rule 2

*Written by whoever assembled this folder, not by its author. Cut it if you
disagree.*

"More comment than code" can be read as narrating every line. That produces
this:

```python
i += 1   # add one to i
```

which is worse than nothing — noise you have to read past. It is not what the
rule is aiming at. The thing the project above lost is **why**:

```python
# Gaugings below 0.2 m are unreliable, so the rating curve starts at 0.2.
stage = stage[stage >= 0.2]
```

The first comment repeats the code. The second records a decision you cannot
recover by reading the line. Aim for the second. Where a stretch of code needs
no comment because the names and structure already carry it, that is good code,
not a broken rule.
