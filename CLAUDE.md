# ICT student notes: instructions for Claude

These are Miad's notes **for his HSC (Class 11–12) ICT students**, built on "Miad Notes Template v2"
(the untouched master copy is archived: `Archive/Miad Notes Template v2 (2026-12-21, master copy the notes started from)/`; nothing builds from it; its own CLAUDE.md was written for Miad's
university exam notes and does **not** apply here where it differs from this file).
Read this file first, then `PLAN.md`. The old notes are in `Archive/` (read only, never edit).

## Layout (the Physics layout; this folder is `Inter 1st Year/ICT/Notes/` since 2026-12-29)

- This folder is the git repo and the whole note project (it was `ICT/ICT/`).
  Claude is started from `d:\Tution`, so run every command below from this folder.
  At the top: `Book.tex`/`Book.pdf` (the finished book), CLAUDE.md, PLAN.md, README.md, build files, `style/` (shared).
- Each chapter: `Chapters/<ChNN name>/Notes/` = OUR note (ChapterN_....tex and .pdf; tracked in git);
  `Books/`, `Class Notes/`, `Questions/`, `SOURCES.md` beside it = other people's sources (gitignored, never pushed).
- A chapter is a subfile (`\documentclass[../../../Book.tex]{subfiles}`) and still builds alone in its folder:
  `bash _tools/build.sh ChapterN_Name` (latexmk -cd; the PDF stays beside the .tex). Every path in the notes,
  styles and tools is written from the top folder (`Figures/...`, `html/...`); style/ict.tex adds the top folder
  to the search path for a chapter built alone, and `\FigMid` has no `\subfix`.
- `Archive/` (old notes, tracked in git) stays inside this folder. `../Archive/` holds the unsaved drafts from the history backup.
- Planned next (waiting for Miad): each chapter's Figures/, html/ and its own tools into its `Notes/`; samples to `Misc/`.

## Where the sources are (filed 2026-12-25; the logs and PLAN still say `../Sources/...`)

Paths from this folder. The whole-book page numbers in the logs are those of the uncut books; a cut piece starts at page 1.
- Textbook (EV, author unknown; the logs call it ICT C4/C5/C6): `Chapters/<ChNN name>/Books/HSC - ICT - <ChNN name> - Textbook - Unknown - EV.pdf`
- Mahbubur Rahman (BV, 2025): `Chapters/<ChNN name>/Books/HSC - ICT - <ChNN name> - Textbook - Mahbubur Rahman - BV - 2025.pdf` (book page p = old whole-book index + 1)
- ICT C6 Slide (Md Ikbal Hossain, Adamjee Cantonment College): `Chapters/Ch06 Database Management System/Class Notes/HSC - ICT - Ch06 Database Management System - Lecture Slides - Md Ikbal Hossain - BV.pdf`
- 2026 test papers (Panjeree): questions in `../Not Chapter-wise/HSC - ICT - Test Papers (All Chapters) - Test Paper - Panjeree - BV - 2026.pdf`; solutions cut by chapter in `Chapters/<ChNN name>/Questions/`.
- Chapter folders: Ch04 Introduction to Web Design and HTML, Ch05 Programming Language, Ch06 Database Management System.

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
- **Headings are real headings** (Miad, 2026-12-23): a block with its own title ("Functions of a DBMS", "CQ10") is a
  `\subsection`/`\subsubsection`, never a `\noindent\textbf{..}` lead-in (bold is for important words, so it got lost).
  A short bold label belongs inside a bullet (`\item \textbf{Why:} ...`).
- **Lists stand 1em in from the text** (`style/ict.tex`, first level), so a number or bullet is not lost among paragraphs.
- `alertbox[Common mistakes:]` for real common mistakes only.
- **Boxes** (Miad approved the look, 2026-12-21; `style/ictboxes.tex`): new boxes belong to the template family, built on
  `style/miad-boxes.tex`, colours from `style/ictcolors.tex` (template colours with a new hue). No window bars, no
  `\htmlblocktitle` (swirly arrow) titles. Program box (amber, like Example), syntax box (slate, like Theorem),
  framed code / output / browser boxes with one slim slate header.
- **One program box for every language** (HTML, C, later SQL): the amber Program box holds framed parts, each
  with the same slim amber header (part colours `partcolor*` in style/ictcolors.tex: amber so they never look like
  the slate Syntax box; light fills only, the C output is light too, not a black terminal, to save ink), the header exactly as wide as its body (`style/ictgrid.tex`): Algorithm, Flowchart,
  code, Output (terminal for C, browser window for HTML). Two parts side by side have the same width; parts in
  one row get the same height. The Example box is not used for code.
- **Example box = the Physics one** (Miad, 2026-12-25): brick red, title on its own line under the band (the
  template header; the ICT header with the title in the band is archived in `Archive/ICT style v2 (2026-12-24, ...)/`).
  A question inside it: `\ExQ{..}`, then `Solution` (Step 1, 2 ...) or `SolutionText`, `\Answer{..}` (macros at the
  end of `style/additions.tex`, copied from the Physics book). Program, code, output, syntax, SQL and table boxes stay ICT.
- **No key or "how to read" box at a chapter's start** (Miad, 2026-12-25: they looked out of place; the keys
  added that day were removed from Ch4-6, their macros too). No info box about the note itself either.
  An info box elsewhere gets a title (`infobox[Key facts: ...]`).
- **No empty space** (Miad, 2026-12-25): `python _tools/space_check.py X.pdf` lists blank page feet (rendered pixels);
  `--html` lists stacked browser outputs whose content fills under half the width.
- **Alert box across a page break:** every part has its shield, centred at the tip of its ribbon's arrow
  (`alertbox` redefined in style/ictboxes.tex; the template draws it only on the first part, near the top).
- **Box headers:** the title is in the header line (Program, Syntax), not a line in the body;
  the Program number is centred in its tablet. Example and Q&A: the template header, as in Physics (above).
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
- c5.py writes `\cprogbox` (style/ictgrid.tex): rows [Algorithm | Flowchart] and [C code | Output]; with one
  half-width code and a tall flowchart, two columns [Algorithm, C code | Flowchart, Output] when that saves 1.5 cm.
  A wide flowchart (scale under 0.75 at half width) or a code line over 41 characters goes full width (a
  full-width code can run on to the next page). `\cprogbox` measures the room on the page first: the question and
  the first block must fit, or the box starts on the next page (`\ictneed`, which takes a heading along); a code
  row that would not fit goes full width when 2.5 cm or more is left. A first block that misses the room by a little
  gets its flowchart scaled down to fit (not below 88%). When [Algorithm | Flowchart] still does not fit
  and 3 cm or more is left (two half-width parts), the text parts go first and split at the page end:
  [Algorithm | C code] side by side, cut between steps and between lines, each piece framed, "(continued)"
  on the next page; then [Flowchart | Output] whole (`\ictsplitprog`). Flowcharts and outputs never split.
  The same for the boxes that used to jump whole (Miad, 2026-12-25: up to 14 cm empty): a full-width code gets
  [Algorithm | C code] with the code as wide as its longest line needs (`\cprogcodech`, written by c5.py) and the
  algorithm the rest (at least 5.5 cm), then [Flowchart | Output]; a full-width flowchart gets the algorithm alone,
  full width, split at the page end, then the flowchart and the code. Only where the box would otherwise move.
  `\cprogflowx` (before C) writes `\cflowbox`,
  an Example box with the same first block.
- Syntax boxes centre the code in its half (the widest line is measured) and the chart in the other half.
- Flowchart labels: a Yes/No beside a diamond tip keeps `LABW` (0.95 cm) clear of the line beside it.
- Code lines at most 41 characters (half a program box): comments above the line, short `printf` messages.
  Only hello.c, sum2.c (line-by-line teaching comments), sizes.c (quoted by a textbook-mistake box),
  vowel.c, tri_area3.c and alphabet.c (output) stay full width.
- A program goes after the topic it applies, and only when every idea in it has been taught.

## HTML (Chapter 4)

- Every browser output is **real and vector**: the example's HTML is in `html/` and `_tools/html_shots.py` opens it
  in one headless Chrome (`_tools/html_shots.mjs`, real waiting time, so a marquee is caught moving) and prints
  it to PDF (`Page.printToPDF`, screen media), cropped to the page's content, into `Figures/ch4/html/`, twice:
  `NAME.pdf` (700-px window, shown full width) and `NAME_half.pdf` (330-px window, shown half width), so page
  text is about body-text size in both. A page wider than the window gets a wider window. `NAME_splits.tex`
  lists the empty bands where a tall page may be cut. Old PNG shots: `Archive/ch4_html_png/`.
- Pictures used by the examples are **drawn SVG illustrations** in `html/assets/` (campus, logo, map, poster,
  bg tile, banner; no photos), so they stay sharp inside the vector output. `campas.svg` in 22_image is the
  deliberate wrong name (broken image). Old jpg/png assets: `Archive/html_assets_old/`.
- Every example is one Program box: `\htmlex[pair|stack]{stem}{title}{text}` (text = question/thinking, may be empty).
  pair: code lines up to 39 characters, [HTML code | browser] side by side, the same width and height; when that
  does not fit the room left on the page it stacks instead (if the space saved is bigger than the height added);
  a pair whose half shot had to widen past 360 px (a wide table) is stacked.
  stack: code full width (it can run on), the browser full width under it, the same width as the code. The
  browser runs on to the next page like the code: framed slices cut at the empty bands of `NAME_splits.tex`
  (`\partwebflow`, style/ictgrid.tex), so a tall page never jumps whole and leaves a page foot empty.
  flex (chosen by `\htmlex` before stacking, 2026-12-25): when the page content is narrow, [code | page] in one
  row: the code as wide as its longest line needs, the page cut at the right edge of its content and printed at the
  stacked scale (`NAME_flex.tex`: content width in thousandths, longest code line). Only where the row fits the room
  left, or where a stacked box would move to the next page anyway. A rigid row that does not fit takes the whole box
  to the next page (`\ictneedrow`), never only its header and question.
  Separate things one under another inside one page (two tables, three lists) are put side by side in the shot
  (`PACK` in `_tools/html_shots.py`, same scale, vector). Never for a page whose point is the order (headings,
  paragraphs, nested lists). Sample of all layouts: `Sample_Layout.tex`.
- HTML syntax boxes: `\begin{htmlsyntax}[code width, .5]{statement}{\item note ...} code \end{htmlsyntax}`
  (code | short notes; `a|b` in a syntax box means a or b) or `htmlsyntaxonly`. One before each tag's examples.
  Bangla cannot be typeset by pdfLaTeX: the Bangla line in a listing is a picture (`Figures/ch4/bangla_text.png`).

## SQL (Chapter 6)

- Every table and result is a **real SQLite run** (Python sqlite3 3.43): `_tools/sql/school.sql` is the running
  example (Student, Result, textbook rows); each example `_tools/sql/q_NAME.sql` starts from it, fresh
  (`-- @show: Table` = the command changes that table: Before and After grids). `python _tools/sql6.py [names]`
  writes everything to `Figures/ch6/gen/`. Styles: `style/ictsql.tex`. Sample: `Sample_Ch6_Boxes.tex`.
- Miad (2026-12-22): **everything breaks across pages, no blank space**; tables at full size; students must see
  every change inside the table. Before | After always side by side (one size smaller when needed, Miad chose it).
- `\dbtable{Student}`: a table, DB Browser look (grey row numbers, PK/FK tags, numbers right, text left), slate header.
- Relations: `\dbrelation{Student}{Result}`: the **real tables** side by side, each parent row and its child rows
  in one colour; the child rows are sorted in parent order so one line and one bracket join each parent to its
  rows and no lines cross (made from the foreign key). Miad rejected table cards and crossing lines.
  Each table of a relation sits in the same table box as `\dbtable` (slate strip "Table | name (one/many)", Miad
  2026-12-25: they had looked loose beside the boxed tables); one size smaller when the lines get under 1.6 cm.
- Two tables of one database shown together go side by side: `\dbtablepair[db]{A}{B}` (normal size, else one size
  smaller, else one under the other).
- Board CQs in a practice section: `\cqhead[note]{CQ10: patients}{hospital.db}`, a green `\paragraph` numbered 1, 2, 3
  in its section (Miad, 2026-12-25: no list items, no bold lead-ins).
- `\begin{sqlsyntax}[code width]{statement}{\item notes} code \end{sqlsyntax}` (or `sqlsyntaxonly`):
  the same syntax box as Ch4/Ch5; `@name@` = placeholder, `[ ]` = optional. Only general forms go in it.
- **Command box** (the amber Program box, the word "Command": the textbook's word for any SQL statement, DDL or DML):
  `\sqlex{q_NAME}{title}{question}`: [SQL | Result] in halves when code lines are under 40 characters and the grid
  fits half; else, when a short code and a wide table fit, the code as wide as it needs and the table the rest
  (`\sqlrowflex`: width flexes as heights do in a C box); else SQL, then Result, full width. A pair only where the
  page has room. A change: SQL, then [Before | After] side by side (normal size, else one size smaller,
  `\dbcompacttrue`; when the After is too wide for half but both fit the line, each gets the width it needs,
  Command 6.14); one under the other only if even that is too wide
  (new row green with +, changed cell bold on yellow, deleted row red with a cross).
  `\sqlsteps{b_NAME}{title}{question}`: one statement built step by step in ONE Command box (`-- @step: note`,
  then the whole statement, `[[...]]` = the new part, highlighted); every step has its own real Result.
  There is no separate build-up box (Miad: examples never go in a slate box).
- Breaking: full-width parts are not boxes but framed lines (`\flowpart`, `\flowline`): code breaks between lines,
  a grid between rows (never after the header or first row, nor before the last). Grids are built row by row
  (`\dbgrid`: measure columns, then one `\hbox` a row), not tabular. Side-by-side pairs cannot break, so the
  layout is planned before the box (`\sqly`, `\sqlspend`): a pair only where it fits. A box with under 3 cm left
  starts on the next page, its heading with it (`\sqlneed`).
- Databases: `school.sql` and `_tools/sql/db_NAME.sql` (= NAME.db); `\dbtable[NAME]{Table}`, `\dbrelation[NAME]{P}{C}`
  (a 1:1 link is labelled one/one). Example headers: `-- @setup: NAME`, `-- @db: x.db` (name shown for a new
  database), `-- @pre: SQL` (run first, not shown), `-- @show: T` (rows Before/After; a table the command makes
  is shown new), `-- @structure: T` (columns Before/After: the column name with its PK/FK tag as in a data grid, Type, NOT NULL, UNIQUE, References, DEFAULT), `-- @tables: yes`,
  `-- @indexes: yes`, `-- @error: yes` (must fail: SQLite's real message in a Message part), `-- @label: word`.
  Foreign keys are checked (`PRAGMA foreign_keys = ON`, as DB Browser). A lead sentence before a Command box
  goes into its question (a lone lead line is left at the page end when the box moves).

## Behaviour

1. Do the work; short replies; real page counts; never say "verified" without checking.
2. Move files, never delete them. Old material goes to `Archive/`.
3. Commit and push (`origin` = MIJ-codes/ICT) after every major change.
4. Build: `powershell -ExecutionPolicy Bypass -File build_books.ps1` or `bash _tools/build.sh ChapterN_Name`.
   After a build, `python _tools/check_pages.py X.pdf` (a chapter PDF is in its `Chapters/<ChNN>/Notes/`) finds a table caption pushed alone onto a new page.
5. Never more than `\Needspace{6\baselineskip}`.
6. Chapter 6 (Database): boxes approved 2026-12-22; chapter written 2026-12-23 (49 pages), waiting for Miad's
   review. `Ch6_Coverage.md` maps every textbook heading, Remember fact and board question to the notes.

## Cover

- ICT gets its own cover (Miad, 2026-12-25), not the Physics one, and not a Physics composition in other colours
  (version 1, sash/robe/moon, was rejected for that: `Archive/ICT covers v1 (2026-12-25, Physics compositions)/`).
  His taste stays (deep colour and gold, richness from light, one clear shape, crisp shapes on a light cover,
  the title and footer of the Physics covers); the picture comes from ICT itself.
- **The book's cover is 1, fibre light** (`\ictcoverfibre`, Miad 2026-12-25; he asked for "a bit more, not too much":
  light rays behind the spray, a gold bundle from the right joining the violet one, trails behind the pulses,
  glints on a few tips). Options 2 golden die and 3 network globe stay in `style/cover_ict.tex`, not built.
- **The verse is ICT's own**, not the Physics verse (Ta Ha 20:46): Al-Alaq 96:4-5, "Who taught by the pen, taught man
  that which he knew not." (Saheeh International), linked to the Ibn Kathir tafsir on quran.com (`\ictverse`). The
  Arabic is the Uthmani text from api.quran.com, never typed from memory; picture: `python _tools/cover_ict.py verse`
  (Chrome joins the letters; each ayah ends in a ring with its number).
- Art: `python _tools/cover_ict.py [verse fibre die globe]`; Book.tex loads `style/cover_physics.tex` (the Physics
  cover macros: fonts, footer) and `style/cover_ict.tex`. `Cover_Options.pdf` shows the chosen cover. The footer text
  is ivory: the foot of every cover is dark.
- The reference pictures and the Physics style snapshot are in `_reference/` (local only, gitignored: not ours to publish).

## Lessons (one line each, with the date)

- 2026-12-21: Old terminal and browser outputs were invented by Codex; regenerate them from real runs.
- 2026-12-21: A block taller than a page, or a breakable tcolorbox inside a minipage, makes pdfLaTeX loop forever
  (thousands of empty pages): c5.py caps chart height and estimates block height.
- 2026-12-21: A tcolorbox `title code` is not drawn on the first part of a broken box: draw headers with
  `overlay unbroken and first`.
- 2026-12-21: Measuring room on the page needs `\ictroom` (runs the page builder first); a Program box adds about
  63pt (space above, header, padding) to its content: estimates use 75pt, or a block that "fits by 1pt" jumps a page.
- 2026-12-21: A box ignores the depth of its last line: end a row of top-aligned minipages with `\par\kern0pt`.
  tcolorbox's space before a box removes a negative glue just above it: protect it with a penalty.
- 2026-12-21: Never pass scratch registers (`\dimen0`) or a macro named like a length (`\ictR`) into tcolorbox options.
- 2026-12-21: longtable put a caption alone on a new page when the rows fit but the caption did not: patched in
  `style/ict.tex` (split the page; `\tablastrule` forbids the break before the caption).
- 2026-12-21: `\dimen0=\dimen2\fi` then a new line starting `\ifdim`: TeX reads on for more digits and expands the
  `\ifdim` before the assignment. End a register number with `\relax` (it chose a layout taller than the page).
- 2026-12-21: glue right after a kern is no place to break: a row ending `\par\kern0pt` needs `\penalty0` before the
  next gap, or the block after it cannot move to the next page (it ran off the page).
- 2026-12-21: a header strip over a framed listing: listing `frame=lrb`, `\nointerlineskip`, strip rules outside its
  edge (as listings draws them); shades overlap the body by .3pt (fills that only touch show a hairline).
- 2026-12-22: never `\newlength` for a measuring register: after `\len=<value>` TeX looks on for `plus` and expands
  an `\ifdim` on the next line before storing the value (it tested the previous box's value; the HTML cut and
  several layout choices were decided wrongly). Use `\newdimen` (style/ictboxes.tex, ictgrid.tex, ict.tex).
- 2026-12-22: right after a heading the page builder still counts a page that is already full (no break allowed
  yet): the room comes out negative and a breakable box then breaks the page itself, after the heading. Make TeX
  end that page first with a 9999 penalty under extra height (`\sqlneed`), but never as a plain measuring
  penalty: on a page that is not full TeX takes the 9999 place itself (before the heading the page is underfull).
- 2026-12-22: listings `moredelim`/`literate` break inside tcolorbox `listing options`: put them in an
  `\lstdefinestyle`. TikZ coordinates cannot take `\dimexpr`: compute into a `\newdimen`, use `\the`.
- 2026-12-22: a breakable box whose first row does not fit moves whole: a split's first piece leaves 20pt to
  spare (a two-line title makes the header taller).
- 2026-12-23: `\setlist[itemize,1]{..}` REPLACES the template's list settings (black dots, no colour): use `\setlist*` to add.
- 2026-12-23: `\ictneed` had `\@M` in all three places, so it never acted: a heading stayed alone at a page foot. It now
  takes the heading along (penalty 9999) only right after a heading (`\ifictafterhead`, set by `\ictroom`); acting everywhere sent
  boxes that used to break across a page to the next page (Chapter 4 grew 2 pages of blank space).
- 2026-12-23: T1 fonts joined `--` into a dash and `<<` `>>` into guillemets inside `\texttt` (a-- printed a-, <!-- printed <!-):
  `\DisableLigatures{encoding = T1, family = tt*}` (microtype, style/ict.tex). Listings were never affected. Check code words in the PDF, not the source.
- 2026-12-25: `\begingroup\edef\x{\endgroup ...}` inside `\centerline{..}` closes the group inside the braces ("Missing }"): define first, then centre.
- 2026-12-25: `\ictneed` acts only right after a heading, so a box whose first block is a rigid row could leave its header and question alone at a page foot (Program 4.48): rows use `\ictneedrow`.
- 2026-12-25: the Ch5 note box had said typed input is yellow; `c5input` is blue. Check a colour word against the colour.
- 2026-12-25: stacked browser outputs turned beige: the slices of `\partwebflow` painted nothing behind Chrome's PDF, which is transparent, so the Program box showed through (a pair, in a white tcolorbox, was right). Each slice now paints white first. Check a new way of placing a shot against the old one.
- 2026-12-25: an SVG gradient with userSpaceOnUse inside a transformed group is measured in the group's coordinates: the page-wide gold came out brown on the chip. Give a moved shape its own gradient.
- 2026-12-25: a code strip was left alone at a page foot (alphabet.c): listings allows a break before its first line. Glued with a 10000 penalty and a breakpoint only as deep as the strip and two lines (`\ictstripneed`, `\cpcode`). A conditional break made of stretch glue instead (`\vskip 0pt plus 4\baselineskip\penalty-300...`) moved boxes all over the chapter (+2 pages): never put stretch into a box that is planned by measuring. `_tools/strand_check.py` now also finds a lone strip, and reads down to 98% of the page (the last body line ends at 96.7%).
- 2026-12-25 (Miad's Ch6 read): a term's full form at its first use (DBMS); a syntax box with no example gets one
  (GRANT/REVOKE: a table of what the user may do, MySQL only; transactions: a real SQLite run with a savepoint);
  a lead line before a new table gets a real heading, or it reads as part of the box above. Summary functions and
  GROUP BY are textbook content (p620-621), though no board CQ collected so far asks for them.
