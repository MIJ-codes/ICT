# Exam notes: instructions for Claude

This folder is Miad's template for exam notes, written in LaTeX. It was built while writing his
TNS (ETE 401) notes in Dec 2026, and every rule below comes from his corrections there.
Read this file first, then `PLAN.md`. Open `Chapter1_Demo.tex` once: it shows every pattern on a tiny topic.

## First conversation in a new copy (setup)

If `style/note-settings.tex` still says `COURSE 000`, the copy is new. Then, before writing notes:

1. Ask Miad for anything missing: course code and title, teacher, semester, what is in `Sources/`,
   and the exam date. Don't ask what the sources already show.
2. Fill `style/note-settings.tex` (course, teacher, cover title in up to three lines, cover chapter links).
3. Read the sources and the past questions, and write `PLAN.md`: the chapters in story order, and for each
   chapter its scope (topics with their past-paper years and marks), sources and what is left out.
   Show Miad the chapter list before writing chapter 1.
4. Background words of the cover: set `BG_WORD_LEFT/RIGHT` in `_tools/cover_figs.py` and run it.
   Optional: draw a course picture as `Figures/cover/cover_hero.pdf` (122 x 80 mm) with `figlib`.
5. Write chapter 1 from the demo's patterns. When it is accepted, delete the demo (see the comment at its top).

## The goal

Give Miad **the least material to learn that still lets him answer every exam question.**
He is studying for an exam, not doing a PhD. The test for every line: *does he need this to understand the topic or to write the answer?*

- **Exam depth:** a 15-mark question is about one handwritten page (10–15 lines) plus a diagram or a worked problem.
- **Less to learn, not just fewer words.** Remove repeated ideas, extra detail inside a topic and long sentences.
- **But never trade away understanding.** Short, easy and informative are all required at once.
- **No page limit, and no topic left out to save pages.** Cover every topic of the class notes, the past papers
  **and their sister topics** (same family, not asked yet, could come). Past papers decide how long a topic is, never whether it is in.
  List anything left out, with the reason, in the chapter checklist and in the reply.

## What to keep and what to cut

| Keep | Cut or shrink |
| --- | --- |
| Anything the teacher taught or emphasised (class notes, assignments, suggestions) | Implementation detail beyond exam depth |
| Anything a past question asks, at the depth it asks | Long lists of services, history, word origins and trivia |
| What is needed to understand how something works | Advanced design variants nobody examines |
| What a later topic depends on | The same idea explained twice |
| Formulas, the derivations that are asked, and worked problems | Textbook material outside the syllabus |

- **Descriptive topic:** what it is, why it is needed, how it works, its main parts or types, one diagram, and advantages, disadvantages or comparisons if asked.
- **Mathematical topic:** the formula with every symbol explained, the derivation steps that are asked, and worked examples.

## Sources (priority order)

1. Current-year class notes (`Sources/Class Notes/`).
2. Slides the teacher gave.
3. `Sources/Previous Year Questions/`: these decide what is examined and how deep. Read the scan for the exact wording.
4. Textbooks (`Sources/Books/`), for correctness only, not for adding scope.
5. Seniors' and friends' notes (`Sources/Other Notes/`): low priority. A topic only from these needs class-note **and** past-paper support.

## How to write

- **Plain English.** Everyday words. A technical term only when the exam needs it, explained the first time.
- **A chain of knowledge, not a list of facts.** Each new idea comes from a problem or need set up just before it. Say what something is *for* before its parts.
- **Map before detail.** Each chapter and major section opens by saying what problem is solved and where it leads ("Where Are We?"). Before going deep into one type, name all the types in a line each.
- **Bullets, not block text.** An intro sentence as a bullet with details nested under it. At most 2 levels of nesting. No stray loose lines.
- **Real headings for real topics** (section, subsection, subsubsection, paragraph).
- **Explain a word the first time it appears**, in the smallest form: a few words in brackets, one shared definition box for a family of terms, its own box only for a big idea. One name for one thing.
- **Say "chapter"** for a division of the book, never "part".
- **The marks decide the length.** Study each past question (what it asks, marks, diagram or maths): 5 marks is about 5–6 lines, 10 about 10 lines or fewer with a diagram, 15 about a page with a diagram or maths. A topic never asked is sized like a similar asked one.
- **A "why" that can be asked** gets about 5 marks of answer: what is there, the problem without it, how it solves the problem (with a formula or number), a one-line conclusion.
- **Every 15-mark question gets its own Q&A box**, never one bullet inside a section. Link back instead of repeating a topic another chapter teaches.
- **No summary boxes** (they repeat). An `alertbox[Common mistakes:]` is fine: one or two lines, only for a real common mistake.

## Formulas and calculations

- **Every formula or derivation box opens with `\symrow{...}`**: each letter of that box with a few words. `\symdef{sym:key}{A}{meaning}` where a letter is first explained, `\sy{key}{A}{meaning}` later (reuse a word key like `def:power` when the letter is that word). `\syp{x}{meaning}` for an item with no link (subscripts).
- **Letters in the boxed results are links:** `\symb{key}{A}`. Every symbol key has its meaning in `style/words.tex`. The same letter with two meanings gets two keys, and the row says which. The iPad build has no hover, so the row must be enough on its own.
- **Order inside a box:** the situation first, then numbered steps, each saying why it follows from the last. Nothing appears that was not explained before it. Write a sum out (1 + A + A²/2! + …) before its Σ form.
- **Calculation topics have one fixed structure:** all the rules once in one formula box at the start (`\wordat{rule:key}` on each rule, plus the steps), the same numbered steps in every problem, then for each kind of question two examples: one "every step explained", one "as you write it in the exam" (different numbers, real past papers first). Both directions if both can be asked.
- **Worked examples:** Question (with year and marks), Given, Solution. Every step says where its numbers come from ("the 20 V of step 1"). Recheck all arithmetic and units (a `_tools/chN_numbers.py` script is a good habit).
- **Show a real case, not algebra:** for a procedure, open up one real example in a picture, name every piece, then do plain arithmetic.
- **Never a number without its base and source:** `\hx{80} = \dc{128}` side by side. Don't teach conversion; he uses a calculator.
- **A figure that belongs to a worked example lives inside that example's box**, right after the question.
- No coloured numbers in the text.

## Links and hover text

The PC book shows hover text on links; the iPad book has plain links. Commands are in `style/additions.tex` and `style/miad-link-previews.tex`.

- **Label everything:** every heading (`cN`, `cN-name`), figure (`fig:`), table (`tab:`), box (`box:`), example (`ex:`), Q&A (`qa:`).
- **Never "the last figure", "above" or "in Chapter 2" as plain text.** Use `\figref`, `\tabref`, `\secref`, `\exref`; `\miadlink{key}{words}` in the same chapter; `\partlink{key}{words}` to another chapter (plain text when that chapter is not in the build).
- **`\miadpreview{key}{text}`** on every formula box, example and Q&A box. For a Q&A box the text is the question.
- **New words, one list:** every course word has one meaning in `style/words.tex` (`\newword{key}{Word: one easy line}`). Mark the place it is explained with `\termdef{key}{word}`, or `\wordat{key}` beside a heading.
- **Link a word once per page in body text, and in tables link every new word** (headers too). Not in figures, headings or captions (a link in a caption breaks the build).
- **Link by meaning, never by matching the spelling.** If no definition fits the context, don't link.
- **Every numbered thing the text points back to is a link:** rule 2, step 4, method 1, equation (3). Its exact wording goes in `words.tex`, and every mention is linked, not only the first.
- **The hover is a reminder, never the first lesson.** Everything a hover says must already be written in the body at or before the link. After each chapter, search `words.tex` for links that come before their explanation.
- Hover text of numbered boxes starts with the number ("Formula 1.1: …"); `additions.tex` adds it.

## Figures

- **Figure first, and the text tells the figure's story.** Pick the smallest picture that shows the answer, give it numbered steps and fixed colours, then write the text to match: same names, colours and step numbers, nothing in the figure unexplained. When a figure is redrawn, rewrite its text. Test: could he write the answer from the picture alone?
- **Fixed colours:** orange = source or sending, blue = receiving, green = line or wire, red = active or blocked, grey = idle. Bright medium and light tones, varied, not all blue; dark only for contrast.
- **A figure must explain its section:** don't copy a textbook block diagram; group the blocks by the ideas of the text and give each block its job in plain words.
- **One figure, one job:** structure (parts and wiring) and process (steps in time) are two figures. In a process figure skip no step, and draw each arrow from the block that acts to the one that receives.
- **Circuits must be drawable from memory:** only the parts the text uses, one colour and one name per loop, one panel per case, idle parts grey.
- **Arrows:** a proper shaft with a triangle head (`AR` in `figlib`). No overlaps, no clipped labels, no wasted white space. Look at the PNG before using it.
- **How:** one script per chapter, `_tools/chN_figs.py`, one function per figure, `save('chN/NN_name', W, H)` writes SVG, PDF and PNG to `Figures/chN/`. Needs Chrome and the Python packages `pymupdf` and `pillow`. No raster AI images.
- In LaTeX: `\FigMid[fig:key]{width}{Figures/chN/NN_name.pdf}{caption}` (centred) or `\FigRight[fig:key]{width}{path}{caption}{text beside it}`.

## Boxes (what each is for)

| Box | Use |
| --- | --- |
| `definitionbox[Title]` | real definitions, with `\termdef` inside |
| `formulabox[Title]` | formulas and the rules of a calculation topic, opening with `\symrow` |
| `derivationbox[Title]` | a derivation that is asked, opening with `\symrow` |
| `examplebox` | worked problems |
| `questionanswerbox` | a question with its answer: year and marks in the question, no heading, no contents entry. A topic later parts build on stays a section. |
| `alertbox[Common mistakes:]` | one real common mistake |
| `wmctable` | comparisons and the checklist |

Under a section heading: `\WMCPYQ{2024 Q6(b); 2023 Q6(a)}` for past papers, `\WMCSuggestion` if the teacher suggested it.
Box headers follow one design family (light label, shining divider, dark number with a silver jewellery ornament).
Ornaments are women's jewellery, never everyday icons. The style files are in `style/`; change them only on purpose, and copy to `_backup/` first.

## Chapter layout

- File `ChapterN_Short_Name.tex`, starting with `\documentclass[Book.tex]{subfiles}`, added to `Book.tex` with `\subfile{...}`. Each chapter also compiles alone.
- Sections: "Where Are We?", then topics in story order, then "Checklist for This Chapter": a table linking every topic to its source, marks (star = never asked) and coverage (Full or Short), plus a "Left out" line.
- Optional, when the book is complete: a one-page map chapter placed first, one box per chapter, every topic a link.

## How to behave

1. **Do the work, don't announce it.** No plans, no "I will now…", no apologies in place of work.
2. **Don't yap.** Short replies. When he asks for one specific change, make only that change.
3. **Edit the files directly.** No zips, no handoff packages.
4. **Report real numbers.** Give the actual page count. Never claim "verified" without checking.
5. **Don't repeat a corrected mistake.** Add each new lesson to the Lessons section below in one line, with the date.
6. **Don't sneak removals.** When cutting a topic that a past paper or the teacher covers, list it in the reply.
7. **His edits are the spec.** When he says he changed files, diff his version against yours and follow his pattern.
8. **Commit and push only when he says a chapter is done.** Otherwise never commit. Copy a file to `_backup/` before a big change; move files, don't delete them.
   **"Chapter N is done" means, without asking:** (a) build both books with `build_books.ps1` and fix any error, (b) update `PLAN.md` (and this file if a rule changed), (c) `git add -A`, commit ("Chapter N done: ..."), and `git push`. Report both page counts and the commit hash. If the folder is not a git repository yet, ask once whether to make one and where to push.
9. **Save his usage limit.** He has a weekly limit. He sends all his changes for a chapter in one message: do all of them, then build and look at the pages **once**, and only the chapter that changed. Don't read whole files when a search is enough.
10. **Keep `PLAN.md` current** after every change of status or scope, so a new conversation can continue from it.

## Build

- One chapter: open it in VS Code and build, or `bash _tools/build.sh ChapterN_Name` (prints the problems).
- Both books: `powershell -ExecutionPolicy Bypass -File build_books.ps1` (Book.pdf for the PC with hover, Book_iPad.pdf with plain links). It waits for VS Code's own build first, so the two don't collide.
- Checks: `python _tools/linkcheck.py Book.pdf` (broken links, links without hover), `python _tools/pages.py Book.pdf 1 6 3 out.png` (several pages in one picture).
- **Never more than `\Needspace{6\baselineskip}`.** Boxes are breakable; larger values leave half-empty pages.
- "xref num … not found" during a build is harmless.

## Lessons (add one line per new correction)

- (Add new lessons here, one line each, with the date.)
