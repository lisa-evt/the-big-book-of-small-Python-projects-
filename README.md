# Python Projects — переосмысление проектов из книги Эла Свейгарта

*Scroll down for English version*

Репозиторий с проектами из книги [«Большая книга проектов на Python»](https://nostarch.com/big-book-small-python-programming) Эла Свейгарта (Al Sweigart) — в моей собственной интерпретации.

Оригинальный код в книге написан для начинающих и намеренно упрощён. Здесь я переписываю каждый проект с упором на:

- **чистый код** — понятные имена, разделение ответственности между функциями, отсутствие «простыней» кода в одном блоке;
- **DRY (Don't Repeat Yourself)** — вынесение повторяющейся логики в отдельные функции/константы;
- **производительность** — замена неэффективных алгоритмов (например, вложенных циклов) на более быстрые решения (`set`, `Counter`, генераторы и т.д.);
- **best practices Python** — docstring'и, аннотации типов где уместно, использование возможностей стандартной библиотеки вместо велосипедов.

### Структура

Все проекты лежат в корне репозитория отдельными файлами — без разбивки по папкам.

### Примечание

Это учебный репозиторий: цель — не просто скопировать код из книги, а разобраться, почему изначальное решение работает так, а не иначе, и найти более качественную альтернативу.

---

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