# Python Projects — reimagined projects from Al Sweigart's book

Repository with projects from [*The Big Book of Small Python Projects*](https://nostarch.com/big-book-small-python-programming) by Al Sweigart, rewritten in my own interpretation.

The original code in the book is written for beginners and intentionally simplified. Here I rewrite each project focusing on:

- **clean code** — meaningful names, single-responsibility functions, no giant blocks of code;
- **DRY (Don't Repeat Yourself)** — extracting repeated logic into separate functions/constants;
- **performance** — replacing inefficient algorithms (e.g. nested loops) with faster solutions (`set`, `Counter`, generators, etc.);
- **Python best practices** — docstrings, type hints where appropriate, using the standard library instead of reinventing the wheel.

### Structure

All projects live in the repository root as individual files, with no per-project folders.

### Note

This is a learning repository: the goal isn't just to copy the code from the book, but to understand why the original solution works the way it does, and to find a better alternative.