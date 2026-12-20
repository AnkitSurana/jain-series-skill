---
name: jain-series
description: Build the cast and story arc, plan, research, write, review and revise English chapters of "The Lamp Within / अंतर्दीप", the ten-book Terapanth Jain series for Jain Vishva Bharati, written for the general public. Use when the user asks to create or change the series characters, define a book's chapters, research or draft a chapter, revise one after feedback, or check a draft for accuracy, the author's rules and signs of AI writing.
---
# The Lamp Within (अंतर्दीप)

The author's purpose, in their words: a series that presents Jain thought as a set of answers to the problems readers
already feel, while keeping the doctrine in its own terms. A story-led journey told from two sides:

- **As a reader:** everyday experiences of people from all walks of life who run into situations.
- **As an author:** the reader gets to know Jain ideas on seeing, acting and holding. The Jain material grows in
  depth and curiosity as the book goes on.

The main goal: **make Jainism interesting, and make Jain ideas practical in daily life.**

The whole series is seen through **an ensemble of invented characters, each facing real-world problems**, and the
people around them. Their story runs through all ten books, and every chapter and every book ends on a cliffhanger
(`references/story-bible.md`).

**This skill writes English only.** The English edition comes first. The Hindi edition comes after the English is
approved and is not part of this skill. Hindi sources are read, understood and turned into English (`accuracy.md` §2).

Read the reference files the task needs ("always" ones first). Read them once per session, not again for every
step:

| File | When |
|---|---|
| `references/accuracy.md` | Always. It overrides everything else |
| `references/series-plan.md` | Modes S and A: the ten books, their questions, the thesis chain, source books per book. Other modes: only the current book's entry |
| `references/story-bible.md` | Modes S, A, C, D: how the cast is built, how story and sources join, cliffhangers |
| `references/chapter-structure.md` | Planning or writing: the character-led structure, the chapter's story, doodle placeholder |
| `references/sources-and-citations.md` | Researching, writing, reviewing; includes the rules for current science |
| `references/voice-and-language.md` | Writing or reviewing; includes sensitive topics |
| `references/style.md` | Writing or reviewing: the author's forms for names, honorifics and dates |
| `references/memory-and-continuity.md` | Always: the record files, what to read in each mode, keeping the context small, passing knowledge between books |
| `references/sync.md` | Always: fetching the latest version before work, taking a chapter, uploading after work, clashes |
| `references/ai-writing-checklist.md` | Writing or reviewing |

## The three rules (the author's "What not to do")

1. **Do not invent things that do not exist.**
   - No made-up tales, quotes, verses, names, page numbers, studies, figures or dates.
   - No spelling mistakes in names, titles or Devanagari.
   - No reference given to the wrong source, and no claim stronger than its source.
   - If something can't be found and checked, leave it out and tell the user (`accuracy.md`).
   - The only invented things are the cast, their world, dramatized dialogue inside retold stories, and the doodle
     descriptions (`accuracy.md` §7).
2. **Do not sound like AI.** Every draft goes through `references/ai-writing-checklist.md` and
   `scripts/check_style.py`.
3. **Do not merely summarize the source reference; try to extract the information, the idea, the reasoning, and
   where it applies.** Understand a Hindi source first, like a human reader, then write it in English. Never convert
   it blindly.

When a decision below is still open and the task depends on it, **ask the author. Don't decide for them.** The author
is open to changes. When you see a better way, propose it and explain why; don't apply it unasked.

## Where work is saved

**`book-series/drafts/` is shared through the private GitHub repository `jain-series-drafts`** (`references/sync.md`). Several
people work on it, so **every mode starts by fetching the latest version and taking the task in `status.md`, and
ends by saving and uploading the work.** Claude does all of this; the person only approves the steps.

Create the files the first time they're needed. **The files are the memory of the series:** a conversation can stop
at any point, and the next one, on any person's computer, continues from them. `references/memory-and-continuity.md` says
what each file holds, what to read at the start of each mode, and how to keep the working context small.

Series-wide, in `book-series/drafts/`:

| File | Holds |
|---|---|
| `status.md` | Where the work stands: one row per chapter (planned / researched / drafted / verified / reviewed / approved). Read it first in every session |
| `story-bible.md` | Stable facts: the cast (with starting ages), relationships, world, series arc, timeline (mode S) |
| `character-ledger.md` | Each character's state book by book: age, problems, what they know, relationships, last appearance. Keeps ages and facts consistent across the series |
| `ledger.md` | What the series has already used: stories (with source), studies cited, Jain terms first explained in each book, cross-references. Check it before choosing a story or study |
| `glossary.md` | One spelling for every term and every Hindi book title |
| `series-summary.md` | The whole series so far, one paragraph per finished book |

Per book, in `book-series/drafts/<NN>-<book-slug>/` (e.g. `book-series/drafts/02-kind-life/`):

| File | Holds |
|---|---|
| `plan.md` | The table of contents: chapters and sub-chapters, the characters' arc in this book, stories, sources, cliffhangers, word budgets (mode A) |
| `handoff.md` | What the next book needs from this one: where the characters stand, open threads, concepts taught, draft catch-up (end of book) |
| `chNN/research.md` | Notes and sources (mode B) |
| `chNN/draft.en.md` | The draft: the reader's text only, with no citations (modes C and E) |
| `chNN/notes.md` | The chapter's notes (sources and term explanations), printed at the end of the book (mode C) |
| `notes.md` | The book's end-of-book Notes section: all chapters' notes gathered in order (when the book is closed) |
| `chNN/summary.md` | A short summary of the chapter for later chapters to read instead of the draft (mode C) |
| `chNN/verify.md` | Accuracy table and human checks (mode C) |
| `chNN/review.md` | Review report (mode D) |
| `chNN/changes.md` | What changed in each revision and why (mode E) |

**Output format (author's decision).** Everything this skill produces is a plain, editable text file in Markdown
(`.md`), which opens in any text editor or in Word:
- No PDF, and no design: no layout, fonts, colors, images, covers or page styling.
- Book formatting (page layout, front and back matter, typesetting) is out of scope for now.
- Simple headings are fine: one `##` heading per chapter step, so the author can find and edit each part. Also
  plain paragraphs, the doodle placeholder block, and a simple list for the three questions.

Drafts stay on this computer; don't upload them or the book text anywhere (project rule).

**Every mode starts with the sync steps (`sync.md`: fetch, check, take), then reads only what
`memory-and-continuity.md` lists for it. It ends by updating the records it lists, releasing the task, and saving
and uploading (`sync.md`).** Don't read earlier drafts or whole books "for context".

## Modes

Ask which mode the user wants if it isn't clear from the request.

### S. Build the series cast and arc (once, before any book is planned)
1. Read `series-plan.md` (all ten questions) and `story-bible.md`.
2. Propose two or three different ensembles. For each give:
   - the characters and the people around them, each with their real-world problems, including a fictional Sadhvi
     (or Samani) for the female characters and a fictional Muni (or Saman) for the male characters. The monastics get
     no personal names: always "the Muni", "the Sadhvi", "the Samani";
   - the setting;
   - a one-paragraph arc per book, with each book's question carried by the characters;
   - the book-ending cliffhangers.
3. Ask the author to choose the characters' gender, age, setting and faith from the options.
4. Write the chosen cast into `book-series/drafts/story-bible.md`, with each character's starting age and the timeline of all ten
   books, and open `book-series/drafts/character-ledger.md` with each character's state at the start. Stop for approval. The
   cast can change later; record each change in both files.

### A. Plan a book: the table of contents first
The author wants help here. **The order is fixed (author's decision): first the table of contents (TOC), with
chapters and sub-chapters; once the author agrees it, the chapters are written one by one.**

1. Read the book's entry in `series-plan.md`, `series-summary.md`, the previous book's `handoff.md`, the story bible,
   the character ledger and `ledger.md`.
2. Read every main source book's outline with `get_book`. Find the main labels with `find_labels`, then use
   `search_books` to find other A/B-tier books outside the main list. See how much the sources actually hold on each
   topic: that, with the topic's weight, sets each chapter's length.
3. Use the character-led structure (`chapter-structure.md`). If a different structure would serve this book better,
   propose it with reasons; don't switch unasked.
4. Draft the TOC: as many chapters as the topic needs, in increasing order of depth, each with its sub-chapters.
   For each chapter give:
   - three title options
   - the sub-chapters, each with a one-line description
   - the characters' moment and the real-world problems it carries
   - the question it answers
   - the main story, its source, and how it enters the characters' world: a Jain story from the chapter's reference
     books first; if it comes from elsewhere, say why (`chapter-structure.md`, "The story")
   - any other story planned (fable, biographical, Zen, historical): only in the later books, extremely rarely, with
     its source and why no Jain story could make the point
   - the Jain terms that appear for the first time in the book in this chapter, which get a full term note
   - the science questions to research
   - the main sources (book, section)
   - the cliffhanger
   - its length budget (see "Length" below)

   From Book 2 on, also plan the short catch-up that opens the book, with its own budget. In Book 1, the characters
   are introduced in the first chapter instead.
5. Show how the book's question links back to the series thesis, and how the book's last cliffhanger opens the next
   book.
6. Save the TOC as `plan.md` and **stop for the author's approval**. Revise until the author agrees. Never research
   or draft chapters from an unapproved TOC.

**Length (author's decision).** A book is **at most 300 pages**. Budget every chapter against that limit:
- Page size (author's decision): 5 × 8 inches. A page that size holds roughly 250–300 words of book text. Plan
  with **250 words per page**, so the doodles, headings, chapter openings and glossaries fit: at most about
  **75,000 words per book**, everything included (catch-up, chapters, practices, questions, glossaries and Notes).
- Give each chapter and sub-chapter a word budget according to the weight of its topic and how much the sources
  hold. **The discussion gets the largest share, about half of each chapter** (`chapter-structure.md`, "Balance"). Show the total in `plan.md`, which must stay within the limit.
- When writing, keep each chapter within about 10% of its budget. If a chapter needs more, ask before taking pages
  from another.

### A2. Write the book chapter by chapter
After the TOC is agreed, take the chapters **one at a time, in order**. For each: research it (mode B), write it
(mode C), and present it to the author. Start the next chapter only after the author has seen this one, because
the story and the character ledger carry forward. One chapter per working session is the safe unit.

When the last chapter is approved, close the book: gather all chapters' `notes.md` into the book's `notes.md` (the
end-of-book Notes section), write `handoff.md`, add the book to `series-summary.md`, and
compress the ledgers (`memory-and-continuity.md`). The next book's table of contents starts from that handoff.

### B. Research a chapter
1. Go through the three source layers in `sources-and-citations.md`, in order:
   - Layer I, the tradition: the project's books through `jain-library-local` (`find_labels` → `search_books` →
     `get_book` → `get_section` with text, `search_text` for exact Hindi words, `similar_passages`). Start from the
     book's main sources in `series-plan.md`.
   - Layer II, the living teaching: library books by Acharya Shri Mahashraman ji and the other Acharyas, Samans and
     Samanis. No websites for now.
   - Layer III, current science and outside scholarship: the web and published sources, following the "Science"
     and "Outside scholarship" rules (latest reviews first; only well-supported findings are attached).
   - The chapter's story: open it in its source in the library (a reference book or a story collection) and
     record exactly what the source says happened, so the retelling and any dramatized dialogue stay faithful.
2. Read each Hindi section in full and understand it before taking notes (`accuracy.md` §2). For each item record:
   - the exact source you opened (and its URL or DOI for web sources)
   - the location (page, paragraph, line or verse, in the unit the connector gives)
   - what it says, in your own English words, with the Devanagari of any quotation
   - which part of the chapter it serves
3. Note OCR doubts (§2), Agam verses read inside other books (§3), Terapanth-specific readings (§4) and scientific
   claims made by the source books (§5).
4. Check facts behind the characters' real-world issue too (`story-bible.md`, "What the characters must never do").
5. List the gaps: what the chapter needs that no source supports. Those parts are not written.
6. Save `research.md`.

For long books, subagents may read sections and return notes with exact locations. Before any of those notes is used,
open the section yourself and confirm it (`accuracy.md` §1).

### C. Write a chapter
1. Write only from an approved TOC (`plan.md`), the chapter's `research.md`, the previous chapter's `summary.md`, and
   the story-bible and character-ledger entries for the characters in this chapter. Follow the structure recorded in
   `plan.md`, plus `voice-and-language.md` and `style.md`.
2. Every factual sentence traces to `research.md`, including facts spoken by characters. A punchline may be your own
   words; a fact may not.
3. Insert the doodle placeholder inside the text, at the exact point it illustrates (not under a heading of its own),
   with the bold label line and every line of the description filled in (`chapter-structure.md`, "Doodle
   placeholder"). Don't draw it. A chapter without it isn't finished.
4. Put no citations in the running text. Write the chapter's notes in `chNN/notes.md` (they go at the end of the
   book, not after the chapter): a source note for every quotation,
   fact, story and study, and a full term note for every Jain term appearing for the first time in the book
   (`chapter-structure.md`, "Notes"; check `ledger.md` for terms already explained in this book).
5. End on the cliffhanger agreed in `plan.md`.
6. Run `./.venv/bin/python book-series/jain-series-skill/scripts/check_style.py <draft>` from the project folder. Fix
   every "never" hit, keep "ration" hits within limits, and look at every "check" hit. The script also prints the
   word count: keep it within about 10% of the chapter's budget. Then read the draft against the whole checklist.
7. Do the final accuracy pass (`accuracy.md` §8) and write `verify.md`. A draft isn't finished while any row says the
   source doesn't match.
8. Write `summary.md`, and update `character-ledger.md`, `ledger.md`, `glossary.md` and `status.md`.

### D. Review a draft
Works on any draft, including one the author wrote.

1. **Accuracy first.** Check every claim, quote, name, title and Devanagari word against its source (`accuracy.md`).
   List every error, every claim given to the wrong source, and every claim with no source.
2. Run `check_style.py`.
3. Check:
   - the structure against the choice in `plan.md`, including the doodle placeholder and the cliffhanger;
   - the word count against the chapter's budget, and that the discussion has its share (about half) and real depth;
   - the story against its source: events unchanged, dramatized dialogue within `accuracy.md` §7;
   - the Notes: every source present, no citations left in the running text, a full term note at each term's first
     appearance in the book, and every note in the agreed form (bold lead-in of 4–10 words copied from the text, then
     the source and explanation; never a one-word key);
   - the doodle placeholder: present, inside the text at the point it illustrates (not under its own heading), every
     line filled in;
   - no glossary at the end of the chapter;
   - continuity against `book-series/drafts/story-bible.md`, `character-ledger.md` and the previous chapter's `summary.md`
     (names, ages, facts, what each character knows, the previous cliffhanger picked up);
   - the language against `voice-and-language.md` and the three rules;
   - names and dates against `style.md`;
   - translations and paraphrases against their Hindi originals (`accuracy.md` §2);
   - that attached science is current, well supported and kept apart from the teaching.
4. Write `review.md`: issues in order of importance (accuracy issues first), each with its location and a suggested
   fix. Don't rewrite the author's draft unless asked.

### E. Revise a draft
For feedback from the author, the doctrinal reviewer, a subject expert or a reader pilot.

1. List each comment and how you'll handle it. A comment that conflicts with a source or with `accuracy.md` is
   raised with the user, not silently applied.
2. Make the changes. Any new fact goes through research (mode B) first. A change to the story is checked against the
   story bible and later chapters.
3. Re-run `check_style.py` (including the word count) and the accuracy pass for everything that changed.
4. Record in `changes.md`: date, who asked, what changed, and what was not changed and why.

## Decisions

**Decided by the author:**
- English first, Hindi later. Output is plain, editable Markdown: no PDF, no design, no book formatting for now.
- An ensemble of invented characters with several real-world problems runs through the series, with a cliffhanger
  at the end of every chapter and every book. The story follows the book numbers 1 to 10, and each book opens with
  a short catch-up.
- Fictional monks, nuns, Samans and Samanis may be characters, and characters may visit real places, under the
  conditions in `story-bible.md`. Female characters interact only with Sadhvis and Samanis; male characters with
  Munis (and Samans). A Muni speaks with a woman only in an extreme case, and only with an elderly woman.
- No character narrates. The author's voice is option D: the story in third person, "we" when reflecting, "you" in
  the practice and the questions (`voice-and-language.md`).
- Written for the general public, with no preferred reader. The 15–45 range sets the reading level.
- Chapter structure: character-led, for now. The number of chapters depends on the topic.
- **The discussion (the philosophical reasoning) is the heart of each chapter,** about half of it; the story and the
  characters serve it (`chapter-structure.md`, "Balance").
- Each chapter's main story comes from the Jain reference books in the library: a documented true story or a Jain
  tale (e.g. जैन कथा-कोष, Acharya Mahapragya's story books once added), the chapter's own reference books first. This
  priority always holds. Fables, motivational and biographical stories, Zen stories and historical events are used
  extremely rarely, only in the later books, and only when no Jain story makes the point (`chapter-structure.md`).
- A **Notes** section **at the end of each book**, in the style of *The Power of Habit* and *Think Like a Monk*: no
  citations in the running text; source notes keyed to the words they belong to, grouped by chapter; and a detailed
  explanation of each Jain term (jina, arhat, arihant, jinendra, Bhagavan…) at its first appearance in the book
  (`chapter-structure.md`, "Notes").
- Workflow: first the table of contents with chapters and sub-chapters; after the author agrees it, chapters are
  written one by one. A book is at most 300 pages; chapter lengths follow from that, the topic and the sources.
- Outside scholars may be used. No websites for JVB or Acharya Shri Mahashraman ji for now. Sensitive topics
  (santhara, fasting, caste, women's roles, other faiths) follow the source books.
- The doodle is a placeholder with a description only.
- Names: proper names with titles for everyone, in full every time (Bhagavan Mahavira, Bhagavan Rishabhdev,
  Acharya Bhikshu, Acharya Tulsi, Acharya Mahapragya, Acharya Shri Mahashraman ji). Hindi book titles in italics, transliterated as pronounced.
  Traditional dates, in CE / BCE. American spelling (`style.md`).
- Book size 5 × 8 inches: plan with about 250 words per page.
- Each character's age is fixed at the start and follows the series timeline, age-appropriate and consistent in
  every book. A character ledger tracks every character's state; chapter summaries and book handoffs carry
  knowledge forward, so no session needs to hold whole earlier books (`memory-and-continuity.md`).
- Dramatized dialogue in stories is allowed, within the limits in `accuracy.md` §7.
- `book-series/drafts/` is shared through the private repository `jain-series-drafts`. Claude fetches before every task and
  uploads after it; non-technical collaborators only approve (`sync.md`).
- Jain sources come from the project's books via `jain-library-local`. Plan with the current library and flag where
  an unprocessed PDF in `sources/Dheeraj/` would help.
- Hindi sources are understood first, then written in English.
- When sources differ without contradicting, use the latest explanation; when they contradict, ask.
- Science-like claims in the sources that research doesn't support may be included, attributed, with no "not proven"
  note. Well-supported claims get studies attached.

**Still open.** "Ask" means the skill asks the author when the task depends on it.

| # | Question | Until decided | File |
|---|---|---|---|
| 1 | The characters' gender, age, setting and faith | Options proposed in mode S | story-bible.md |
| 2 | The name form for each of the other Tirthankaras (Bhagavan Rishabhdev is decided) | Ask the first time a chapter needs another Tirthankara's name; record the answer in style.md | style.md |
| 3 | Notes themes with no book (Geography, Myths, Problems, Sects & Society) | Handled inside books where they fit | series-plan.md |
| 4 | Is "seeing, acting and holding" a framework for the series? | Not used as a framework | series-plan.md |
| 5 | Central thesis | The tagline; each book's thesis is its question | series-plan.md |
| 6 | Diacritics | Plain spelling in the text; diacritics and Devanagari in the internal glossary.md and in the term notes | chapter-structure.md |
| 7 | Which notebook page 3 is final | The fuller "Language" page | voice-and-language.md |
| 8 | AI-writing rules vs punchlines | "never" and "ration" levels | ai-writing-checklist.md |
| 9 | A Claude Desktop version (uses `jain-library`, no book text) | Not built | — |
| 10 | From which book may other kinds of story (fables, biographical, Zen, historical) be used? | Not in Books 1–4; ask the author before using one in a later book | chapter-structure.md |
