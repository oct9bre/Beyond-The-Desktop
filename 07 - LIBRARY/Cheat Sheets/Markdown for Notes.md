# Markdown for Your Notes

You are going to keep notes. Every file in this environment is a note, and every
one of them is written in Markdown — plain text with a few symbols that a reader
turns into headings, lists and code.

It is not a programming language and there is nothing to install. You type it in
any text editor and save the file with `.md` at the end. That is the whole
system.

**Do not memorise this page.** Write a note, notice you want a heading, come
back, copy the pattern, close the page. After a week you will not need it.

## The eight things you will actually use

### A heading

```markdown
# The title of the note
## A section inside it
### A subsection
```

One `#` for the title, two for a section. Do not jump from `#` to `###` because
you prefer the size — the number is the level, not the font size.

### Emphasis

```markdown
**bold** — for the thing you must not miss
*italic* — for a word you are defining, or a title
`inline code` — for anything you would type
```

### A list

```markdown
- one item
- another item
  - a sub-item, indented by two spaces
- a third item

1. ordered
2. when the order matters
```

Use `-` when order does not matter, numbers when it does. Mixing `*` and `-` in
one list works, but it looks careless.

### Code

One line inside a sentence:

```markdown
Run `python3 script.py` in the folder that contains it.
```

A whole block, with the language named so it gets coloured:

````markdown
```python
for name in names:
    print(name)
```
````

### A table

```markdown
| What | Why |
|---|---|
| `open()` | to read a file |
| `.close()` | so the write is not lost |
```

The second line of dashes is required. Without it, the table renders as plain
text.

### A link

```markdown
[the text she clicks](https://example.com)
```

### A quote

```markdown
> Something worth pulling out of the surrounding text.
```

### A horizontal rule

```markdown
---
```

Three hyphens on their own line. Use it to separate two unrelated thoughts in
one file — not as decoration between every section.

## The mistakes that will actually happen

- **No space after `#` or `-`.** `#Heading` is not a heading and `-item` is not
  a list item. The space is part of the syntax.
- **No blank line before a list.** Some renderers need it. If your list appears
  as one long paragraph, add an empty line above it.
- **A pipe inside a table cell.** `|` splits the column even inside backticks.
  Avoid it, or write it as `\|`.
- **Indenting with tabs.** Use spaces. A tab is a different width in every
  editor, and nested lists break in ways that look like a bug in the editor.

## Where to check it

Markdown looks different depending on what renders it. Before you trust a file:

- **VS Code** — open the file, press `Ctrl+Shift+V` (`Cmd+Shift+V` on macOS).
  For side-by-side, `Ctrl+K` then `V`.
- **GitHub** — the preview is what most people will see. If it looks right
  there, it is probably fine.
- **Terminal** — `glow notes.md`, if you have it installed.

Check once, in one place. Chasing pixel-identical output across three renderers
is a way to spend an evening not writing.

## What matters more than the syntax

A note with no headings, no code blocks and no structure is still a useful note
if it records what you did and what surprised you. The formatting exists so that
*you*, six months later, can find the one line you need.

So: write first, format second. A messy note that exists beats a well-formatted
one you never wrote.

## Where this fits

- [`08 - A REAL NOTEBOOK`](<../../08 - A REAL NOTEBOOK/>) is a folder of notes
  written before any of this was tidy. Look at how little formatting they use.
- [`00 - READ ME FIRST/How to Learn Independently.md`](<../../00 - READ ME FIRST/How to Learn Independently.md>)
  is the method these notes are meant to serve.
