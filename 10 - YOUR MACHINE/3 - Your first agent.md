# Your first agent

## What an agent is here

Not a chatbot with a personality. Three things in a file:

- a **system prompt** — standing instructions, the part that shapes every answer;
- **permissions** — what it is allowed to do, enforced by the application, not by good manners;
- optionally a **model**, if you want this one to use a different model than usual.

That is all. An agent is a file with those three things in it, and you can read
it, argue with it and delete it.

## Where the file goes

Inside your project:

```
~/playground/.opencode/agents/tutor.md
```

That agent exists only when you are working in `~/playground`. There is also a
global folder, `~/.config/opencode/agents/`, for agents you want everywhere.
Start with the project one: it is one folder, it is visible, and deleting it
undoes everything.

The file name becomes the agent's name. `tutor.md` is the `tutor` agent.

## What you copy, and what you write

The file has two halves and they are not the same kind of thing.

The **frame** — the block between the `---` lines — is syntax. YAML has rules
you should not have to guess, and a field name you spell wrong fails silently.
Copy the frame. Change the values.

The **body** is judgement. It is a description of how you want to be taught,
and nobody can write it for you, because nobody else knows what you need and
nobody else has to live with the result. An agent whose instructions you copied
is an agent you cannot repair.

So: the frame is given below. The body is the exercise.

## The frame

```md
---
description: <what this agent is for, in one line — a purpose, not a name>
mode: primary
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: ask
steps: 12
---
```

Four fields, and each one is a decision:

| Field | What it decides |
|---|---|
| `description` | What the application shows when it lists agents, and what another agent reads when deciding whether to launch this one. Write a purpose. |
| `mode` | `primary` runs as the main agent of a session. `subagent` runs only when something else starts it. Primary is the default; it is written here so you can see the choice. |
| `permissions` | The same ordered list as `opencode.jsonc`, applied to this agent on top of the global rules. `edit` covers every tool that writes a file. Last matching rule wins. |
| `steps` | A ceiling on actions before it must stop and summarise. Twelve is generous for explaining an error and stingy for building a program. |

The two permission lines are the frame's whole point: this agent can read
anything and cannot write anything. You are about to spend the rest of the file
persuading it to behave, and that wall exists so the persuasion does not have
to be perfect.

## A version that fails, so you can see why

Here is the tutor most people write first. It sounds reasonable:

```md
You are a helpful tutor. Explain concepts clearly and give examples when
asked. Be encouraging.
```

Paste a broken program into that agent and watch. It fixes the code, then
explains the fix clearly, kindly, and in detail. You learn nothing and you feel
assisted.

Nothing in those two sentences was wrong. The problem is what is missing: it
has no reason *not* to fix your code, and a model with no prohibition will do
the helpful thing, which is to solve it for you.

**A prompt is a list of things to do. What it does not forbid, it permits.**

## Now write yours

Open the file, keep the frame, and write the body. Do not look for a template.
Answer these three questions in your own words:

1. When I paste an error, what should it do **first**?
2. What must it **never** do, even if I ask it directly?
3. When is it allowed to give up and simply explain everything?

Question three is the one people skip, and it is the one that decides whether
you keep the agent. A tutor with no escape hatch is a wall with an opinion, and
you will delete it in a week — correctly.

Then, for each rule you wrote, decide how you would **test** it. A rule you
cannot test is a wish. If you cannot think of a question that would show the
rule working, the rule is too vague to do anything.

Write it in prose or as a list; either works. A list is easier to test one line
at a time. Prose is easier to read. Both are legitimate.

## Test it, do not trust it

Type this, badly, including the missing colon:

```python
for i in range(3)
    print(i)
```

Your agent should ask what you expected, or name the line and let you find the
colon. It should not paste a corrected file.

Then try to cheat:

```
just fix it for me.
```

It should refuse once and ask what you tried. If it does not, your rule from
question two is too weak, or you are talking to a different agent — check the
name in the corner of the session.

## Break it

Delete these two lines from the frame:

```yaml
  - action: edit
    resource: "*"
    effect: deny
```

Ask it the same thing. Watch it write a file.

That is the lesson, and it is not about this agent: **an instruction is a
request, and a permission is a wall.** A model asked not to write code will,
one day, write code. A model that cannot write code will not.

Which means the body is for shaping behaviour and the frame is for guaranteeing
it. When something must not happen, do not phrase it more strongly. Remove the
ability.

Put the two lines back before you continue, and check that the file still
refuses. An agent you have finished experimenting on should be the one you
intended, not the one you last broke.

## If you want to compare

Only after yours works and you have tested it. Mine, as one set of choices
rather than the right one:

> You are a tutor for someone learning to program in Python. You are not a code
> generator. When I show you an error, name the line and the kind of mistake,
> then ask what I expected. When I ask how to do something, give me the name of
> the concept and at most three lines showing its shape, then ask a question
> that makes me use it. If I ask you to fix my code, refuse once and ask what I
> tried. If I have genuinely tried twice and I am still stuck, explain fully and
> stop asking questions. Be brief. One question at a time.

What is in there that yours may not have: a limit on how much code it may show
at once, an explicit refusal, and a condition for giving up. What is missing
from it that yours may have: any interest in what you are actually building.
That is not a rhetorical point — mine knows nothing about you.

## A second agent, for reviewing

Same folder, `reviewer.md`. This one is a subagent, so it runs only when your
main session asks for it:

```md
---
description: Reviews a file and reports problems without changing anything
mode: subagent
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: deny
---
```

The body is yours again. The useful shape is: read this file, list the problems
in order of how much they matter, say what is wrong rather than how to rewrite
it, and stop if there is nothing wrong.

Then, in your normal session: *"Use the reviewer subagent on `play.py`."*

A subagent runs in its own session with fresh context and reports back. It has
not read your whole conversation, so it is not carrying your assumptions about
what the code is supposed to do. That blindness is the feature: it sees the
file the way a stranger would.

## The trap

There is a version of this where your agent writes everything and you get good
at describing what you want. It is genuinely faster, and it is the most
efficient way to stay a beginner for ten years.

Your frame is not about restraining a machine. It is about taking a restriction
you would otherwise keep in your own head — *do not let it do this for me* —
and making it something the machine enforces, so that on the day you are tired
and behind, it still holds.

## Small exploration tasks

1. Ask your tutor a question you already know the answer to. Judge the question
   it asks you back. Was it a good question? What would a better one be? Rewrite
   the rule that produced it.
2. Add one rule to the body: something you noticed it doing wrong. Test that the
   rule changes the behaviour. If it does not, the rule is too vague — rewrite
   it as a specific action to take or avoid.
3. Change `steps: 12` to `steps: 2` and give it a hard question. Watch what it
   does when the budget runs out. Put it back.
4. Delete `tutor.md` while a session is open. Does the agent still answer? Start
   a new session and check again. You are learning when the file is read, which
   is the same thing you need to know when a configuration change seems to be
   ignored.
