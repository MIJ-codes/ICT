# ICT student notes: instructions for Claude

These are Miad's notes **for his HSC (Class 11–12) ICT students**, built on "Miad Notes Template v2"
(the untouched master copy is `../Miad Notes Template v2/`; its own CLAUDE.md was written for Miad's
university exam notes and does **not** apply here where it differs from this file).
Read this file first, then `PLAN.md`. The old notes are in `../Archive/` (read only, never edit).

## Who reads these notes

- First-time learners who **do not like reading long text**. Knowledge stays; words go.
- They read on **phones/iPads**: only the plain-link book is built (`Book.tex` defines `\miadplainlinks`).
  No hover text, no `words.tex` entries, no `\miadpreview`. Normal `\miadlink`, `\figref`, `\secref` links are fine.

## How to write

- **Short.** Bullets, tables and figures instead of paragraphs. One idea per bullet. At most 2 levels of nesting.
- **Plain English.** A technical term is explained the first time it appears. No Bengali in the prose.
- **Every idea once.** No definition repeated, no topic explained in two places (link instead).
- **A figure wherever a picture teaches better than text** (SVG via `_tools/chN_figs.py` + `figlib`, saved to `Figures/chN/`,
  included with `\FigMid`/`\FigRight`). Look at the PNG before using it.
- **One figure scale**, so the lettering is the same size in every figure: a 900-px-wide SVG is `\FigMid{.86}`
  (others in proportion: 660 px = .63). A figure that is naturally tall and narrow goes beside its bullets with
  `\FigRight` (text left, figure right); keep the block short, it cannot break across a page.
- **Board-exam coverage stays complete**, including old HTML tags marked "exam/reference only".
- **Not used in student notes:** "Where Are We?" sections, the end-of-chapter "Checklist / covered topics" table,
  `\WMCPYQ` / `\WMCSuggestion` (unless Miad gives board questions), summary boxes that repeat.
- `alertbox[Common mistakes:]` for real common mistakes only.
- **Boxes** (Miad approved the look, 2026-12-21; `style/ictboxes.tex`): new boxes belong to the template family, built on
  `style/miad-boxes.tex`, colours from `style/ictcolors.tex` (template colours with a new hue). No window bars, no
  `\htmlblocktitle` (swirly arrow) titles. Program box (amber, like Example), syntax box (slate, like Theorem),
  framed code / output / browser boxes with one slim slate header.
- **One program box for every language** (HTML, C, later SQL): the amber Program box holds the code box and the
  output; only the output differs (terminal for C, browser window for HTML). The Example box is not used for code.
- **Textbook mistakes:** `\bookwrong{says}{correct}`; several in one place go into one box
  (`\begin{bookmistakes} \mistake{..}{..} ... \end{bookmistakes}`): two alert boxes never touch.
- **Tables:** `wmctable` with `|L{..}|` dividers, a header in every column, caption ending in a full stop, and the
  last rule written `\tablastrule` (not `\hline`), so the caption is never left alone on a new page.

## C programs (Chapter 5)

- Every program has **four parts: algorithm, flowchart, code, output** (`cprogram` pattern, see Chapter 5).
- **The same program in for / while / do-while / goto stays**: students are learning the language.
  When `for` and `while` have the identical algorithm and flowchart, show them once with both codes.
- **Everything must be checked, nothing trusted from the old notes:**
  - Compile and run every program with gcc using the input shown; the output box shows the **real** output.
    The sources live in `_tools/c/` and `_tools/run_c.py` runs them all.
  - Every algorithm step and every flowchart arrow is traced against the code.
- **Comments:** the first program of a topic is commented line by line in plain teacher language;
  later variants comment only what is new or different. No comments on bare braces or `return 0;`.
- **Coding standard: a uniform pattern beats shorter code** (students memorise by pattern):
  - Calculate into a variable first, then `printf` that variable; no expressions inside `printf`.
  - Braces always, even around one statement, exactly as the topic's syntax box shows.
  - `int main()` and `return 0;`. Strings are read with `gets(name);` (textbook); no `fgets`/`strcspn`/scansets.
  - Short variable names, the same ones in every program (`n`, `i`, `sum`, `fact`, `max`, `r` ...). Simplest correct logic.
  - Textbook types only: `int`, `float`, `double`, `char`, `long` (`%ld`). No `long long`, `size_t`/`%zu`, `f` suffixes.
  - Every statement topic has a syntax box before its programs, and the programs follow it exactly.
- **Pipeline:** one file per program, `_tools/c/NAME.c`, with a `/*@ ... @*/` header (title, `input:` or one `run:`
  per separate run, `share:`/`variant:` for a second code with the same algorithm, and a `flow:` description).
  `python _tools/c5.py [names]` runs gcc, then writes the algorithm, the flowchart (precompiled PDF in
  `Figures/ch5/gen/charts/`), code and real output to `Figures/ch5/gen/`. In the chapter: `\cprogx{NAME}{title}{question}`.
  Algorithm and flowchart come from the same flow, so they agree; still read both against the code.
- Flow words: `in`, `out`, `set`, `next` (loop update), `proc`, `if`/`elif`/`else`, `while`, `do`...`while`, `forever`,
  `break`, `continue`; `//` splits a long condition into two lines. Styles: `style/c5chart.tex`.
- Syntax boxes: `\begin{csyntax}{title}{chart}` (general flowchart from `SYNTAX` in c5.py) or `csyntaxonly`.
- c5.py writes `\progbox` (program box): row 1 = question + [algorithm | flowchart] (chart at most 8.5 cm tall beside
  the steps; a wide chart goes under them), row 2 = [code | output]. `\progbox` measures the room left on the page and
  chooses: if a block does not fit, the chart goes under the steps and/or the output under the code (both can break),
  but only when the empty space saved is bigger than the height added. `\cprogflowx` (algorithm + flowchart only,
  before C) writes `\progflowbox`, an Example box with the same choice.
- A program goes after the topic it applies, and only when every idea in it has been taught.
- Keep code lines short (comments above the line, `_tools/c5_fixcomments.py`): narrow code lets two programs share a page.

## HTML (Chapter 4)

- Every browser output is a **real screenshot**: the example's HTML is in `html/` and `_tools/html_shots.py`
  renders it with headless Chrome into `Figures/ch4/html/`. Moving content (marquee) goes through `_tools/shot_live.mjs`
  (a real Chrome tab and real waiting time), because quick headless shots freeze animation.
- Every example is one Program box: `\htmlex[pair|stack]{stem}{title}{text}` (text = question/thinking, may be empty).
  pair: code up to 18 lines and 39 characters (longer lines wrap at half width), code and page side by side; when that
  does not fit the room left on the page it stacks instead (if the space saved is bigger than the height added).
  stack: code full width (the code box can break), the page centred under it at the same size as side by side
  (every shot is a 560-px window, so text size is the same in every example).
  Bangla cannot be typeset by pdfLaTeX: the Bangla line in a listing is a picture (`Figures/ch4/bangla_text.png`).

## Behaviour

1. Do the work; short replies; real page counts; never say "verified" without checking.
2. Move files, never delete them. Old material goes to `../Archive/`.
3. Commit and push (`origin` = MIJ-codes/ICT) after every major change.
4. Build: `powershell -ExecutionPolicy Bypass -File build_books.ps1` or `bash _tools/build.sh ChapterN_Name`.
   After a build, `python _tools/check_pages.py X.pdf` finds a table caption pushed alone onto a new page.
5. Never more than `\Needspace{6\baselineskip}`.
6. Chapter 6 (Database) is written only after Miad approves the new Chapters 4 and 5.

## Lessons (one line each, with the date)

- 2026-12-21: Old terminal and browser outputs were invented by Codex; regenerate them from real runs.
- 2026-12-21: A block taller than a page, or a breakable tcolorbox inside a minipage, makes pdfLaTeX loop forever
  (thousands of empty pages): c5.py caps chart height and estimates block height.
- 2026-12-21: A tcolorbox `title code` is not drawn on the first part of a broken box: draw headers with
  `overlay unbroken and first`.
- 2026-12-21: Measuring room on the page needs `\ictroom` (runs the page builder first); an Example box adds 82pt
  (space above, header tab, title line, padding) to its content.
- 2026-12-21: longtable put a caption alone on a new page when the rows fit but the caption did not: patched in
  `style/ict.tex` (split the page; `\tablastrule` forbids the break before the caption).
