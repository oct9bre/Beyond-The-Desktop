# Official OOP Resources

## Start here

| Resource | Why |
|---|---|
| [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html) | The official explanation of class and instance objects, methods, `self`, and inheritance. Read it after [Classes and Objects](../Examples/Classes%20and%20Objects.md). |
| [Python glossary: class](https://docs.python.org/3/glossary.html#term-class) | A precise one-paragraph definition, useful when a tutorial's wording feels loose. |
| [Python glossary: instance](https://docs.python.org/3/glossary.html#term-instance) | The companion definition — the difference between the two is the core idea. |

## Reference — when you need precision

| Resource | Use it for |
|---|---|
| [Python data model](https://docs.python.org/3/reference/datamodel.html) | Exact rules for attributes, special methods such as `__init__` and `__repr__`, and how calls are resolved. |
| [`dataclasses` module](https://docs.python.org/3/library/dataclasses.html) | Reducing boilerplate when a class mainly stores data. Useful *after* you understand ordinary classes. |
| [Python glossary: method](https://docs.python.org/3/glossary.html#term-method) | The exact distinction between a function and a method. |

## Later, when a program needs it

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance) — reusing behaviour across related classes.
- [Python data model: special method names](https://docs.python.org/3/reference/datamodel.html#special-method-names) — the full list of hooks such as `__len__`, `__eq__`, and `__repr__`.
- [Python tutorial: private variables](https://docs.python.org/3/tutorial/classes.html#private-variables-and-class-local-references) — Python's convention for attributes meant to be internal.

These are not required for the exercises here. Read a section when a program raises the question it answers. Avoid designing a hierarchy of classes before you have a concrete reason — abstraction without a problem to solve makes code harder to read.

## A reading habit

Keep one question in mind, search inside the page, read one example, and try a smaller version yourself. Official documentation is written as a reference; it is normal to use it in short visits rather than reading straight through.
