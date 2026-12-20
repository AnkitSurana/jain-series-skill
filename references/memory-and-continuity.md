# Memory and continuity: how knowledge carries across chapters and books

The series is ten books, each up to 75,000 words. No single conversation can hold all of it, and it doesn't need to.
**The files in `book-series/drafts/` are the memory.** A conversation can end at any point and a new one picks up from the files.
So every fact that later work needs must be written down in the right file, in a short form, as soon as it is
settled.

## The record files

Series-wide, in `book-series/drafts/`:

| File | Holds | Keep it |
|---|---|---|
| `status.md` | One row per book (cast agreed, TOC agreed, book closed) and one row per chapter (planned / researched / drafted / verified / reviewed / approved), with dates. The author's approvals are recorded here. The first file to read in any session | One line per book and per chapter |
| `story-bible.md` | The cast (fixed facts), relationships, the world, the series arc, the timeline | Stable facts only; no chapter-by-chapter detail |
| `character-ledger.md` | Each character's state, book by book and chapter by chapter (see below). One section per book; write only in the current book's section | One short block per character per book |
| `ledger.md` | What the series has already used: stories of every kind (with source), studies cited, Jain terms that got a full note in each book (and in which chapter), cross-references between books. One section per book; write only in the current book's section | One line per item |
| `glossary.md` | One spelling for every term: plain form, diacritic form, Devanagari from the source, one-line meaning; also each Hindi book title's English spelling | One line per term |
| `series-summary.md` | The whole series so far in one page: one paragraph per finished book | Under about 1,000 words in total |

Per book, in `book-series/drafts/<NN>-<book-slug>/`:

| File | Holds | Keep it |
|---|---|---|
| `plan.md` | The agreed table of contents | As agreed |
| `chNN/summary.md` | What happened in the chapter and what it taught, written after the chapter is drafted (see below) | About 150–250 words |
| `handoff.md` | What the next book needs from this one, written when the book is finished (see below) | About 1–2 pages |
| `chNN/notes.md`, `notes.md` | The chapter's notes; the book's end-of-book Notes section, gathered when the book is closed | Within the book's word budget |
| `chNN/research.md`, `draft.en.md`, `verify.md`, `review.md`, `changes.md` | The full working files | As long as needed, but read only when needed |

## The character ledger: `book-series/drafts/character-ledger.md`

One section per character. It holds everything that changes over time, so ages, facts and relationships stay
consistent across all ten books.

**Ages.** Each character's age is fixed in the story bible at the start of the series, along with the timeline
(the year each book takes place and how much time it covers). A character's age in any chapter follows from those two
facts and nothing else. It never jumps, never goes backwards, and is the same in every mention. Record each
character's age at the start of each book, and note any birthday or time jump inside a book.

For each character, per book (and per chapter where something changes), record:
- age, and where they live, study or work;
- the state of each of their problems (started, worse, turning, resolved);
- what they know and don't know yet: teachings learned, secrets, events they witnessed;
- relationships that changed;
- practices they have tried and how it went;
- the chapter where they last appeared, and the open thread they are carrying.

When a new character, even a minor one, gets a name, add them with their age and one line of who they are. Before
writing any scene, check every character in it against the ledger.

## The chapter summary: `chNN/summary.md`
Written at the end of mode C, and updated after any revision. It covers:
- the story events in a few lines, and the cliffhanger;
- the teaching covered, in one or two lines, with the main sources;
- the main story (true story or Jain tale, with its reference book), any other stories used, and the practice;
- the terms that got a full note in this chapter;
- any new fact about a character (also put into the character ledger).

Later chapters read these summaries, **not the earlier drafts**.

## The book handoff: `handoff.md`
Written when a book's last chapter is approved. This is how knowledge passes from one book to the next. It covers:
- where each character stands at the end of the book (also in the character ledger);
- the book's cliffhanger, and which open threads the next book must pick up;
- what the book taught: the concepts covered and how deeply, so the next book builds on them without repeating them;
- the stories and studies used (also in `ledger.md`);
- new glossary terms;
- the text of the catch-up the next book should open with, in draft.

Then add the book's paragraph to `series-summary.md`.

## What to read at the start of each mode (keep the context small)
Read only these, in this order, and nothing more unless the task needs it:

| Mode | Read |
|---|---|
| Any | First the sync steps (`sync.md`): fetch the latest version, check and take the task. Then `status.md`, to see where the work stands |
| S (cast) | `series-plan.md`, the story-bible guide, the existing `story-bible.md` and `character-ledger.md` if any |
| A (table of contents) | The book's entry in `series-plan.md`; `series-summary.md`; the previous book's `handoff.md`; `story-bible.md`; `character-ledger.md`; `ledger.md` |
| B (research) | The chapter's entry in `plan.md`; `ledger.md` (to avoid repeats); then the sources |
| C (write) | The chapter's entry in `plan.md`; its `research.md`; the previous chapter's `summary.md`; the ledger entries for the characters in this chapter; the glossary lines it needs |
| D (review) | The draft; its `research.md` and `verify.md`; the previous chapter's `summary.md`; the ledger entries for its characters |
| E (revise) | The draft, the comments, and the summaries of later chapters the change could affect |

Don't read whole earlier drafts, whole books or the whole library "for context". Look things up when needed.

## Keeping the context small while working
- **One chapter per working session** is the safe unit. Finish it, update the records, and the next chapter can start
  fresh from the files.
- **Write things down as soon as they're settled**, not at the end. If a session stops halfway, the files must show
  what was done (`status.md`) and what is half-done.
- **Read sources in pieces.** Open one section at a time with `get_section`, take notes in `research.md`, and move
  on. Don't hold several books' text at once.
- **Use subagents for heavy reading.** A subagent can go through a long source book and return short notes with exact
  locations. Before any of those notes is used, open the section yourself and confirm it (`accuracy.md` §1).
- **Keep the record files short.** When a book is finished, compress its detail: the character ledger keeps one
  block per character for that book, `ledger.md` keeps one line per item, and the continuity detail moves into the
  book's `handoff.md`. The story bible holds stable facts only.
- **Resume, don't restart.** In a new session, fetch the latest version (`sync.md`), read `status.md`, then the
  table above for the current mode, and continue from there.

## After every mode, update the records
| After | Update |
|---|---|
| S | `story-bible.md`, `character-ledger.md` (starting ages and timeline), `status.md` |
| A | `plan.md`, `status.md` |
| B | `research.md`, `status.md` |
| C | `draft.en.md`, `notes.md`, `verify.md`, `summary.md`, `character-ledger.md`, `ledger.md`, `glossary.md`, `status.md` |
| D | `review.md`, `status.md` |
| E | `draft.en.md`, `changes.md`, `summary.md`, and the ledgers if facts changed, `status.md` |
| End of a book | the book's `notes.md` (gathered from the chapters), `handoff.md`, `series-summary.md`, and compress the ledgers |

Then release the task in `status.md`, and save and upload (`sync.md`).
