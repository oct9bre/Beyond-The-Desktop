# The Book Behind the Basics

**Python by Example: Learning to Program in 150 Challenges**
Nichola Lacey — Cambridge University Press, 2019 — ISBN 978-1-108-71683-3
(The PDF is in this folder: `Python by Example - Nichola Lacey (2019).pdf`)

## Why it is in this folder

Look at the folder names inside [`2 - Python Journey`](<./2 - Python Journey/>):

```
Tuples, Lists and Dictionaries
Numeric Arrays
More String Manipulation
Reading and Writing to a Text File
Reading Writng in CSV
```

Those are not names I chose. They are this book's chapter titles, copied onto
folders and then filled with my own attempts. The chapters on lists, tuples,
dictionaries, numeric arrays, file writing and CSV were where I learned to
handle data before I ever opened pandas.

So this is not a book recommendation. It is the source of the work sitting next
to it, and the reason that work is worth reading.

## What the book is

150 numbered challenges, in two parts.

**Part I — Learning Python (challenges 1–145)**

| Challenges | Topic | Page |
|---|---|---|
| 1–11 | The Basics | 11 |
| 12–19 | If Statements | 17 |
| 20–26 | Strings | 24 |
| 27–34 | Maths | 31 |
| 35–44 | For Loop | 35 |
| 45–51 | While Loop | 40 |
| 52–59 | Random | 45 |
| 60–68 | Turtle Graphics | 51 |
| **69–79** | **Tuples, Lists and Dictionaries** | **58** |
| 80–87 | More String Manipulation | 67 |
| **88–95** | **Numeric Arrays** | **72** |
| **96–103** | **2D Lists and Dictionaries** | **79** |
| **105–110** | **Reading and Writing to a Text File** | **86** |
| **111–117** | **Reading and Writing to a .csv File** | **91** |
| 118–123 | Subprograms | 99 |
| 124–132 | Tkinter GUI | 110 |
| 133–138 | More Tkinter | 124 |
| 139–145 | SQLite | 134 |

**Part II — Chunky Challenges (146–150)** — Shift Code, Mastermind, Passwords,
Times Table, Art Gallery. Each one takes a sitting or two.

Each challenge is a short task with an explanation before it and example code
after it. The example code is the answer. That is the one thing to be careful
about: **cover it with your hand and try first**, or you will read the answer and
learn nothing, which is exactly what this whole environment is trying to avoid.

## Do these before pandas

This is the part I actually want you to take seriously.

The chapters from 69 onward make you handle data **by hand**:

- slicing a string into fields with `split(",")` and finding out what happens
  when a field contains a comma
- reading a file line by line, and dealing with the blank line at the end
- `open()`, `.read()`, `.write()`, `.close()`, and what happens when you forget
  the last one
- writing to a file and discovering you erased the old contents, or appending
  and discovering you did not
- turning text into numbers, and meeting the line where that fails
- 2D lists, where a row is a list inside a list, and one index gets you a row
  while two get you a value
- dictionaries, where the key decides everything and a missing key raises an
  error instead of returning nothing

Every one of those is an edge case. Pandas does all of them for you, silently,
and correctly — most of the time. When it does not, the failure looks like a
wrong number, not an error message. If you have never parsed a CSV with
`split(",")`, you cannot tell which of those situations you are in.

Learn what the tools are doing before you let them do it. Then pandas is a
convenience instead of a mystery.

## How I would work through it

1. **If you have worked through [`01 - PYTHON/Basics`](<../01 - PYTHON/Basics/>)**
   you can skim challenges 1–59 — they cover the same ground, through doing
   rather than reading. Do the ones that look unfamiliar. **If you have not,
   start at challenge 1** and go in order; this book is a perfectly good
   teacher of the fundamentals.
2. Then **69** (Tuples, Lists and Dictionaries), **88** (Numeric Arrays),
   **96** (2D Lists and Dictionaries). Take these in order — 96 assumes 69.
3. Then **105** and **111** — the text file and CSV chapters. These two are the
   most useful chapters in the book for anyone who will touch real data.
4. Do **118–123** (Subprograms) before you meet classes in
   [`05 - OBJECT-ORIENTED PYTHON`](<../05 - OBJECT-ORIENTED PYTHON/>).
   Functions first, then objects. That order exists for a reason.
5. Skip **60–68** (Turtle) and **124–138** (Tkinter) unless drawing or a window
   interests you. They teach a library, not a habit. Come back if you want them.
6. **139–145** (SQLite) is worth doing when you get to the SQL section, not
   before.

One challenge per sitting is enough. Type it, run it, break it, then check.

## The honest part

I did not finish this book. I did the chapters I needed, and skipped the ones I
did not. That is a reasonable way to use a book like this, and you have my
permission to do the same.

What mattered was not completion. It was that every one of those chapters made
me write something that failed, and then find out why.
