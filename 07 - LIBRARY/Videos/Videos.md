# Videos

Video is good for seeing someone reason through a problem. It is poor as a substitute for running code yourself. Watch in short pieces, pause, predict what the next line will do, then try it in your own file.

## CS50's Introduction to Programming with Python

[Free course from Harvard](https://cs50.harvard.edu/python/). Ten weeks of lectures, short demonstrations, problem sets, and a final project. It covers variables, conditionals, loops, exceptions, libraries, tests, file input/output, regular expressions, and classes — closely matching the progression of this environment.

Use it when you want a second explanation of a topic, or when you prefer watching a problem being worked through. Do the problem sets; watching alone will not teach you to debug. The course is freely available as OpenCourseWare, with an optional paid certificate if you want one.

## The Missing Semester of Your CS Education

[Free course from MIT](https://missing.csail.mit.edu/). Short lectures on the shell, command-line tools, Git, editors, automation, and debugging — the layer that graphical interfaces hide.

This is **later** material. Some sessions assume more background than this environment does. Watch the shell and Git sessions after the corresponding sections here, and skip the rest until a project needs it. The value is in seeing how experienced users work, not in memorising every tool mentioned.

## Channels I actually use

Three resources I have returned to. They are here because I used them, not
because they are the biggest. None of them replaces doing the work.

### [Bro Code — Python tutorial for beginners](https://www.youtube.com/playlist?list=PLZPZq0r_RZOOkUQbat8LyQii36cJf2SWT) — the one I used when stuck

A playlist rather than a course, split into short videos by topic. This is the
one I meant when I say a five-minute video once saved me an evening.

What I used it for: an exercise from
[Python by Example](<../../08 - A REAL NOTEBOOK/3 - The book behind the basics.md>)
would not work, and I did not yet know enough to search for the right words.
Watching someone type the thing and explain it in five minutes gave me the
syntax, or the missing piece of logic, faster than I could phrase a search for a
problem I could not yet name.

Because it is organised by topic, jump to the video you need and leave. Do not
watch it front to back — the book is already making you type the material, and a
second full pass through it is time spent watching instead of doing.

One caution: it demonstrates, it does not interrogate. You will see how
something is written, not why that shape was chosen or when it breaks. If you
notice yourself on the third consecutive video, that is usually a sign you are
avoiding the exercise rather than learning from it.

### [Luke Barousse](https://www.youtube.com/@LukeBarousse/courses) — full data analyst course

A free data analyst course on the channel's **Courses** tab, alongside a large
library of shorter videos.

This is a different kind of resource from the one above. It is a course with a
direction: spreadsheets, SQL, statistics, visualisation, and the working habits
of an analyst. Useful **after** the basics, when you want to see where the
skills lead and whether that direction interests you at all.

His examples are sales and business data because that is his background. The
ideas transfer; the subject matter does not. Treat the course as a map of the
field, not as a set of facts to memorise — and keep writing your own code
alongside it, or you will finish it able to follow a video and unable to start a
file.

### [ArjanCodes](https://www.youtube.com/@ArjanCodes) — design, objects, and building something real

The best free material I know on how to structure a program that has grown too
big for one file: classes that earn their place, interfaces, design patterns,
refactoring, testing, and the reasoning behind each choice.

**A warning, because it matters.** Most of his examples are backend services
and REST APIs. That is a narrow slice of software, and building an API is not
the same as building a tool. If you watch a series and follow along, you will
end up with half of a web application and no understanding of why it was shaped
that way.

Watch one video for one idea — when a class should become an interface, or how
to tell that a function is doing too much — then **apply it to a project of
your own.** Implement it yourself, on your own problem. Copying his example
teaches you his example. Changing one of your own programs teaches you the
idea.

Come to this channel after you have written something that became awkward to
change. That discomfort is what makes the design advice make sense; without it,
the videos are just vocabulary.

## A habit for watching

1. Choose one topic and one video. Do not start a playlist.
2. Write down the question you want answered.
3. Pause when code appears. Predict the output before continuing.
4. Reproduce a smaller version of the example yourself.
5. Write one sentence in your own words about what you learned.

If you cannot reproduce anything after watching, treat it as a preview rather than learning. Return with a specific question and read the [official documentation](../Documentation/Documentation.md) instead.
