# Official Git and GitHub Resources

A short list, not a collection of links. Read one thing, try the commands it describes, then decide whether you need the next.

## Start here

| Resource | Why | Level |
|---|---|---|
| [Pro Git, Chapter 1: Getting Started](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) | The clearest explanation of why version control exists and how Git differs from copying folders. Read this before memorising commands. | Beginner |
| [Pro Git, Chapter 2: Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository) | Repositories, staging, commits, status, diff, log, undo. Matches the [Everyday Commands](../Documentation/Everyday%20Commands.md) guide. | Beginner |
| [GitHub: Hello World](https://docs.github.com/en/get-started/quickstart/hello-world) | A short hands-on introduction to repositories, branches, commits, and pull requests in the browser. Do it after the local Git challenges. | Beginner |

The whole [Pro Git book](https://git-scm.com/book/en/v2) is free and maintained by the Git project. Chapters 1–3 cover almost everything a beginner needs. Later chapters are reference material to visit when a question arises, not a reading assignment.

## Reference — use when you need an exact answer

| Resource | Use it for |
|---|---|
| [Git command reference](https://git-scm.com/docs) | Exact flags and behaviour of a specific command. Search the page rather than reading it. |
| [GitHub documentation home](https://docs.github.com/en/get-started) | Any question about GitHub's web interface, authentication, repositories, or collaboration. |
| [GitHub: about authentication](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) | Why HTTPS pushes need a token or SSH key, and how to set one up. |
| [GitHub Skills](https://skills.github.com/) | Free interactive courses when you prefer doing over reading. Start with the introductory course. |

## Later, when the basics are comfortable

- [Pro Git, Chapter 3: Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell) — read alongside [Branches and Merging](../Documentation/Branches%20and%20Merging.md).
- [Pro Git, Chapter 5: Distributed Git](https://git-scm.com/book/en/v2/Distributed-Git-Distributed-Workflows) — how teams organise contributions.
- [Pro Git, Chapter 10: Git Internals](https://git-scm.com/book/en/v2/Git-Internals-Plumbing-and-Porcelain) — what objects and references actually are. Only interesting once you want to know how Git works underneath.

## How to read technical documentation

Open the page with a question in mind: "what exactly does `--staged` change?" Search inside the page, read one example, then try it in a scratch repository. Close the page once you have the answer.

Be wary of old tutorials that use `git add -A` for everything, call the default branch `master` without explanation, or describe password-based pushes to GitHub. The official pages above reflect current behaviour. If a guide disagrees with them, check the date and the version.

## Small exploration task

Open the Pro Git table of contents. Choose one chapter title that answers a question you currently have. Read only that section, try one command from it in a scratch repository, and write down one thing you understand better now.
