# Why the terminal

This is the argument I made the first time we talked, written down properly.

You already have a computer that works. This file is not about making it work.
It is about the thing that turns it into a different computer — one where the
work happens in text, and where a second kind of worker can use the same tools
you do.

## Three things, not two

People say "the terminal" as though it were one thing. Three are worth
separating, because you will use all three today and they are not the same.

**A GUI** is what you already know. You point at things. A file manager, a
settings window, a browser. The program decides what you can see and what you
can do, and it shows you only that.

**A CLI** is a program you talk to in text. You type a line, press Enter, it
prints something and exits. `git status`. `python3 hello.py`. It has no window
of its own; it borrows the one it was started in.

**A TUI** is a program that takes over that window and draws a whole interface
inside it — panels, borders, keys instead of clicks. `opencode` is one. So are
`htop`, `vim` and `lazygit`. It looks like a GUI and is made entirely of text.

The **terminal** is the window. The **shell** is the program inside it that
reads your line and runs what you named. A CLI or a TUI is just a program the
shell started.

## What is actually happening

A shell is small, and its job is dull: read a line, find the program named in
it, run it, show you what it printed. When you type `ls` and press Enter,
nothing mysterious occurs — a program called `ls` prints the names of the files
in the current folder.

It feels powerful for one reason, and it is not cleverness. The output is
**text**, and text can be handed to another program.

## The four things a GUI cannot do

### 1. Composition

The pipe `|` takes what the program on the left printed and feeds it to the
program on the right. Three programs, one line:

```bash
du -ah . | sort -rh | head -8
```

`du` lists every file with its size. `sort` orders those lines by size, largest
first. `head` keeps the first eight and throws the rest away. On this folder:

```
12M     .
11M     ./08 - A REAL NOTEBOOK
9.8M    ./08 - A REAL NOTEBOOK/Python by Example - Nichola Lacey (2019).pdf
916K    ./08 - A REAL NOTEBOOK/2 - Python Journey
256K    ./08 - A REAL NOTEBOOK/2 - Python Journey/Matplotlib/first_session.ipynb
```

In a file manager: right-click the folder, ask for properties, get one number.
Then open each subfolder and repeat, a dozen times, until you find the file that
is nine tenths of the total. Ten clicks, and you still do not have the list
sorted. Here it is one line, and the line is worth keeping.

Notice that `head` discards the output. `du` printed every file it found — two
hundred and sixty-three lines in this folder, of which you read eight. That is
not a detail. That is the point.

### 2. Repetition

A click evaporates. Nobody can run last Tuesday's click again. A line can be
put in a file, and then it runs tomorrow, on four hundred files, at three in
the morning, without you.

Anything you do twice should be a command. Anything you do ten times should be
a file you can run. The shell also remembers: press Up and your last commands
come back, so a thing you did clumsily last week is still there, editable.

### 3. Distance

Over SSH you sit at your laptop and type into a machine that may be in another
building, or another country. Your laptop draws characters. The heavy work
happens over there.

A graphical desktop cannot do this well, and the reason is physics: it has to
send pictures. That is why remote desktops are sluggish and an SSH session
feels instant — one sends a compressed image of a screen, the other sends a
line of text.

This is the part I meant by *my space*. The machine in front of you stops being
the machine the work happens on. You can use a server you rent for four euros a
month, the university's machine, or a Raspberry Pi in another room, and it
behaves exactly like the computer you are touching.

### 4. Another program can use it

This one is new, and it is the reason this folder exists now.

An agent reads text and runs programs. It can call `git status` and read the
answer, because the answer is text with a shape. Ask it to click a button in a
window and it has to pretend to be a human with a mouse: find the pixels, hope
the window is where it was, hope the theme has not changed. Fragile, slow, and
blind — it cannot see whether it worked.

> Any tool that exists only as a GUI is a tool the agent cannot use with you.

If you remember one line from this folder, that one. It is why every serious
tool ships a command line, and why when you have a choice you should choose the
one that has one.

## Where the GUI wins

I am not going to pretend the terminal is better at everything, because it is
not, and you would find out in a week.

Images, video, three-dimensional models, maps, spreadsheets, and anything where
you are *discovering what exists* are better with a mouse. At the beginning, a
file manager teaches you what a filesystem looks like in a way `ls` does not.
Dragging a photo into the right folder is not a failure of character. Nobody
edits a video in a shell.

| Task | Better in |
|---|---|
| Rename two hundred files the same way | shell |
| Crop a photograph | GUI |
| Find what is eating the space on a disk | shell |
| Drag a file into an email | GUI |
| Run the same analysis on every file in a folder | shell |
| Learn what folders exist on a new machine | GUI, at first |

"Forget the GUI" is wrong as a rule. It is right as a direction of travel: as
you get better, more of your work moves into text, because text is the only
form you can compose, repeat, send, and let something else run.

## The claim about memory, corrected

Someone will tell you the terminal uses less memory. It is half true, and the
half that is false matters.

A terminal window is cheap: on my laptop, about 40 MB. But OpenCode, which is a
TUI, was using around 490 MB while I wrote this. It is a large application that
happens to draw inside a terminal. The terminal does not make a program small.

Where the claim holds is *distance*: over SSH your machine holds characters
instead of pixels, and that difference is enormous. The honest version of the
rule is that the terminal is lighter for the same job — not lighter than
everything.

## What this means for you

You do not need to memorise commands. You need five, and you need to stop being
afraid of the blank line with the cursor on it.

[`02 - DEVELOPMENT ENVIRONMENT/Terminal/Terminal Basics`](<../02 - DEVELOPMENT ENVIRONMENT/Terminal/Terminal Basics.md>)
teaches the commands: where you are, what is here, how to move, how to run a
file. Read it with the terminal open beside it, and type everything.

This file is only the argument for why it is worth the first uncomfortable
hour. The next two files are the setup.

## Small exploration tasks

1. Open a terminal and run the `du` line above in a folder of your own. Change
   `head -8` to `head -20`. Then remove `head` entirely and press `q` when you
   have seen enough. You just built a pipeline and then took it apart.
2. Run the same line again, but press Up first instead of retyping. Then press
   Up twenty times. Your history is a record of your own work — read it.
3. Find one task you did today with clicks that had a folder, a list, or a name
   in it. Write down what you clicked. Ask whether a line could have done it.
   Do not look the answer up; the question is the exercise.
4. Explain to someone — out loud, no notes — why an agent finds a command line
   easier to use than a button. If you cannot, reread section four. It is the
   reason everything else in this folder exists.
