# Miad Notes Template v2

The note style of the TNS book (Dec 2026), ready for a new course. Open `Book.pdf` to see it.

## Start a new course

1. Copy this whole folder to a new place and give it the course's name.
2. Put the course material in `Sources/`: class notes, slides, previous year questions, books, other notes.
3. Open the folder in VS Code and start a Claude chat there. Say: *"New course. Read CLAUDE.md and set up the notes."*
   Claude reads `CLAUDE.md` (all the rules), fills `style/note-settings.tex`, writes `PLAN.md`, and starts chapter 1.
4. When a chapter is finished, say *"Chapter N is done"*. Claude builds both books, updates the plan, commits and pushes.

## What is where

| Path | What it is |
| --- | --- |
| `CLAUDE.md` | every rule for writing the notes (Claude reads it by itself) |
| `PLAN.md` | status and scope of each chapter, so a new chat can continue |
| `Book.tex`, `Book_iPad.tex` | the whole book (PC with hover text, iPad with plain links) |
| `Chapter1_Demo.tex` | one tiny chapter that shows every pattern; delete it later |
| `style/note-settings.tex` | course name, teacher, cover title: the only style file to edit per course |
| `style/words.tex` | the meaning of every new word and symbol (the hover text) |
| `style/additions.tex` | links, symbols row, figures, word list commands |
| `style/` (rest) | the base design: boxes, watermark, cover. Change only on purpose |
| `Figures/` | `cover/` art, and one folder per chapter (`ch1/`, `ch2/`, …) |
| `_tools/` | build, link check, page preview and figure scripts |
| `build_books.ps1` | builds both books |

Needs: MiKTeX or TeX Live (pdfLaTeX, latexmk), VS Code with LaTeX Workshop, and for figures
Python with `pymupdf` and `pillow`, plus Google Chrome.
