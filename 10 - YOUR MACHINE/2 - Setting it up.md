# Setting it up

## Objective

Two text files that belong to you: `opencode.jsonc`, which decides how the
application behaves, and `AGENTS.md`, which tells it what your project is. By
the end you will have changed a setting, seen it take effect, and broken the
file on purpose to learn what a broken one looks like.

## Prerequisites

OpenCode is already installed on your machine, so nothing here installs it. You
need a folder you are allowed to make a mess in, and you need to be able to
send it a prompt — if the first run asked you to sign in or connect a model
provider, do that before starting.

## What you are configuring

An application with a settings window keeps its state in a database you cannot
read. OpenCode keeps its state in files. Everything it knows about a project is
a file you can open, copy, edit and delete — and if you delete it, the
behaviour goes back to the default, which is a much better failure than a
settings window you cannot remember changing.

There are two kinds of file, and they answer different questions:

- **Configuration** — how it behaves. Which model, what it may run. This file.
- **Instructions** — what it should know. The next section.

## Step 1 — make a folder and open it in it

The folder you open is the folder OpenCode searches, reads, and runs commands
in. Not your whole disk. Make one:

```bash
mkdir -p ~/playground
cd ~/playground
opencode
```

In the desktop application, open that folder the same way you would open a
project.

Everything below goes in `~/playground`. Do not put it in your home folder: a
configuration file at home applies to everything you ever open under it, and
you are not ready for that yet.

### Where to open it, and where not to

The folder you open is the project. That has a consequence worth knowing before
you click anything:

- **Open the folder where you write.** `~/playground` for now, a real project
  folder later. This is the folder your agent may read, run things in, and
  change.
- **Do not open Beyond the Desktop.** It is a book, not a workspace. It has no
  configuration of its own, so nothing in it limits what an agent may do — and
  an agent given a reasonable-sounding instruction will rewrite files. Ask it to
  "fix the examples" in the wrong folder and the only copy of your exercises is
  gone.
- **Open the book in a viewer.** A file manager, a markdown reader, an editor
  with no agent attached. Reading lives over here; writing lives over there.

The rule of thumb is short: open the folder you are *writing* in, not the folder
you are *reading*.

If you later want to ask questions about the book itself, that is a different
job and needs a different agent — one that can read and cannot edit. [`Your
first agent`](<./3 - Your first agent.md>) shows the two lines that make that
true; a `reader.md` with `edit: deny` and `shell: deny` is enough, and it will
answer about the collection without being able to touch it.

## Step 2 — the configuration file

Create `opencode.jsonc` in the folder. The extension allows comments, which
matters, because a configuration file you cannot explain later is a
configuration file you will eventually paste over.

```jsonc
{
  "$schema": "https://opencode.ai/config.json",

  // Deliberately absent. Run /models, pick one, and only then add a line like
  // "model": "some-provider/some-model",  -- using the exact ID you saw.

  "permissions": [
    { "action": "shell", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "git status *", "effect": "allow" },
    { "action": "shell", "resource": "git diff *", "effect": "allow" },
    { "action": "shell", "resource": "git push *", "effect": "deny" },
    { "action": "shell", "resource": "rm -rf *", "effect": "deny" }
  ]
}
```

`$schema` is not decoration. It is what lets your editor tell you that you
misspelled `permissions` before the application does.

The `permissions` list is read top to bottom and **the last matching rule
wins**. That is why the broad rule comes first and the exceptions after it: the
first line says ask before anything, then four lines carve out the cases. Get
the order backwards and the broad rule silently overrules everything.

If a command matches no rule, you are asked. If a pattern is slightly wrong,
you are asked. That is the safe direction for a mistake to fall — it is worth
knowing that before you trust a deny rule to protect you.

## Step 3 — the instructions file

Create `AGENTS.md` in the same folder. This is read at the start of every
session, and it is the difference between an assistant that treats your project
as a generic repository and one that knows who it is working with.

```md
# This project

- I am learning Python. Do not write a finished program for me.
- When I show you an error, name the line and the kind of mistake. Ask me what
  I expected before you explain.
- If you show me code, the comments explain *why*, not *what*.
- If I ask you to just fix it, ask me what I tried first.
```

Every line there is an instruction you would otherwise have to repeat in every
conversation, and would forget to repeat exactly when you were frustrated.
Written once, it applies to every session in this folder.

There is also a global version at `~/.config/opencode/AGENTS.md` that applies
everywhere, and files closer to the code are combined with the further ones
rather than replacing them. Keep the global file for things that are true of
you rather than of a project.

[`09 - CULTURE/My Rules`](<../09 - CULTURE/My Rules.md>) is what my global file
is built from. Yours should say something different, because your rules are
not mine, but it should exist.

## Step 4 — watch it take effect

Send one prompt that needs to look at files:

```
What is in this folder?
```

It will read and list. Nothing is asked, because reading is not dangerous.
Then ask for something that runs a program:

```
Show me the git status of this folder.
```

A prompt appears asking permission for a shell command. Read it before you
answer it — the whole habit is in that pause. Then open `/models` and choose a
model from the list. Copy the ID from the picker rather than from a tutorial,
including this one: availability depends on your account and on the project you
are in, and an ID copied from someone else fails with an error that does not
explain why.

## Step 5 — break it, on purpose

Delete one closing brace from `opencode.jsonc` and reopen the folder. You will
get an error instead of a session.

Read it. It names the file and roughly the position. Then put the brace back
and watch the session start normally. Five minutes here will save you an hour
the first time you edit this half-asleep and wonder why your rules stopped
working.

## Expected result

A folder containing `opencode.jsonc` and `AGENTS.md`, a model you chose
yourself, an assistant that reads freely, asks before it runs anything, and
cannot push to a remote.

## Troubleshooting

- **Nothing changed.** The file is in the wrong folder. It must be the folder
  you opened, not its parent, not your home folder.
- **It asks permission for everything.** Either you are in a different folder
  than you think, or a comment swallowed the rest of the file, or the broad
  `"*"` rule is listed last.
- **It ignores `AGENTS.md`.** Edits to the root file are picked up before the
  next message. Files in deeper folders are loaded when the agent first reads
  that area, and are not re-read after that — start a new session for those.
- **A deny rule does not fire.** Check the pattern against the exact command
  text. Shell rules match the line as typed and do not expand `~`.

## Independent challenge

Write three of your own rules into `AGENTS.md`. Then, for each one, find a
question that would break it if the rule were not there, and ask. Then delete
one rule and ask the same question again.

If nothing changes, the rule was doing nothing, and you have learned something
more useful than a rule that works.
