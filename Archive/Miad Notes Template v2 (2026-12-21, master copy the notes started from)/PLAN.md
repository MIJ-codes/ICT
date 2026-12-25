# Plan for this book: read this after CLAUDE.md

Course: (code and title). Exam: (date).

## Status

| Chapter | File | Status |
| --- | --- | --- |
| Demo (delete when chapter 1 is accepted) | `Chapter1_Demo.tex` | template example |

Update this table after every chapter.

## Chapter scope

For each chapter, before writing it:

- **Sources:** class-note pages, slides, textbook sections used for checking.
- **Topics in story order,** each with its past-paper years and marks (e.g. "First Erlang formula derivation (2020, 13)").
- **Choices made** (how an unclear question was read).
- **Left out,** with the reason.
- **Tools:** `_tools/chN_figs.py` (figures NN to NN), `_tools/chN_numbers.py` (checks the numbers).

## Topics moved to later chapters (don't lose them)

-

## Tools (`_tools/`, run from this folder)

- `bash _tools/build.sh ChapterN_Name`: build one chapter (or `Book`) and print the problems.
- `powershell -ExecutionPolicy Bypass -File build_books.ps1`: build Book and Book_iPad.
- `PYTHONIOENCODING=utf-8 python _tools/linkcheck.py Book.pdf`: broken links, links without hover.
- `python _tools/pages.py Book.pdf 28 6 3 out.png`: several pages in one picture.
- `python _tools/sheet.py out.png ch1/01_name ch1/02_name`: stack figures for a look.
- `_tools/figlib.py`: drawing helpers; `save('chN/NN_name', W, H)` writes SVG, PDF and PNG to `Figures/`.
- `python _tools/cover_figs.py`: redraws the cover art in `Figures/cover/`.
