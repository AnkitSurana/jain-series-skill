# Chapter structure

**Decided by the author:**
- An ensemble of invented characters runs through the whole series (`story-bible.md`).
- Every chapter and every book ends on a cliffhanger.
- **Structure: Option 1, character-led, for now.** The author may change it later; options 2 and 3 are kept for
  reference.
- **The discussion is the heart of every chapter** (author's decision): the philosophical reasoning, the teaching
  and its "why", not the story. The story and the characters' scene serve the discussion (see "Balance" below).
- **Each chapter's main story comes from the Jain reference books** in the library: a documented true story or a
  Jain tale. That priority always holds. Other kinds of story (fables, motivational and biographical stories, Zen
  stories, historical events) are used **extremely rarely, and only in the later books** of the series (see "Other
  stories" below).
- **The Notes go at the end of the book** (author's decision), in the style of books such as *The Power of Habit* and
  *Think Like a Monk*: the sources, and a detailed explanation of each term at its first appearance in the book. They
  are written chapter by chapter in a separate file and gathered at the back of the book (see "Notes" below).
- **The number of chapters in a book depends on the topic.** Plan as many chapters as the book's question needs. No
  fixed count.
- The doodle is a placeholder only.

Book layout, including whether step names appear in the printed book, is out of scope for now. Drafts use one plain
`##` heading per step for editing.

## Structure options

**Option 1. Character-led (in use):**
1. Teaser
2. The characters: the scene where their real-world problems come to a head; the chapter's question arises
3. The story (a true story or Jain tale from the reference books), entering their world
4. Discussion: tradition, scholars, science, and back to the characters' life
5. Where the analogy breaks
6. Back to the story: the story and the characters, seen anew
7. Doodle placeholder, placed inside the text at the exact point it illustrates (not a section of its own)
8. A practice, tried by a character and offered to the reader
9. Three questions
10. Cliffhanger
11. Notes (written in the chapter's `notes.md`; they appear at the end of the book, not after the chapter)

There is **no glossary at the end of a chapter** (author's decision): a list of one-line meanings reads like a
dictionary. Every term is explained in full in the Notes instead.

**Option 2. The author's notebook:**
1. Teaser
2. Story or case study
3. Discussion
4. Where the analogy breaks
5. Back to the story
6. Doodle
7. Transition (now a cliffhanger)

**Option 3. The proposal's five steps:**
1. A story
2. The teaching
3. Your life
4. A practice
5. Three questions

## The steps

### Chapter title
The author's notes say care starts "right from the title". Propose three title options per chapter in `plan.md`. A
title should:
- be short and concrete;
- arise from the characters' moment or the story's image;
- avoid jargon;
- be plain text, in sentence case (suggested).

### Teaser
A short opening that shows what lies ahead and makes the reader want to go on (author's notes). Suggested, not yet
confirmed: it raises the question without giving the answer away. After the first chapter, it may pick up the previous
cliffhanger.

### The characters
Their real-world problems, in a scene. Follow `story-bible.md` and `book-series/drafts/character-ledger.md`: the same names,
ages, places and facts. Check every character in the scene against the ledger. Resolve or advance the previous
chapter's cliffhanger early.

### The story (author's decision)
Each chapter carries one **main story**, of one of the two kinds below, and it comes from the **reference books**
(the books in the project's library). Record the choice and source in `plan.md`. Check `ledger.md` so a story isn't
repeated across the series. Other kinds of stories can be added besides the main one ("Other stories" below), but
they never replace it.

**Where to look, in order (author's decision).** Stop at the first that fits the chapter well:
1. **The chapter's own reference books:** a true story or a tale told in the source books for this chapter (the main
   sources in `series-plan.md` and the sections found for the chapter in the library).
2. **Elsewhere in the library:** जैन कथा-कोष, the Acharyas' other books, and the story collections once they are added
   (flag Acharya Mahapragya's story books when one would help).

Search properly before moving on (`find_labels`, `search_books`, `search_text`, `similar_passages`). If the story comes
from step 2, say in `plan.md` why no story from the chapter's own reference books fit. If no suitable story is found
in the library at all, don't take one from elsewhere: tell the author, and suggest which unprocessed book might hold
one.

| Kind | Where it comes from | Rules |
|---|---|---|
| **Documented true story** | Recorded events: the lives of Bhagavan Mahavira and the other Tirthankaras as the tradition records them; the Acharyas, from Acharya Bhikshu to Acharya Shri Mahashraman ji; monks, nuns and lay followers named in the sources; the Anuvrat and Preksha movements | Must be told in a source you have opened. No composite or "typical" story presented as true. Living private people only if the source is published and public, with nothing private added |
| **Jain tale** | Story collections such as जैन कथा-कोष (in the library), Acharya Mahapragya's story books (महाप्रज्ञ की कथाएं, in `sources/Dheeraj/`, not yet processed: flag when one is needed), and tales told in the Acharyas' books | Present it as a tale or parable from the tradition, not as history. Retell it faithfully from the source |

For every kind:
- Give the exact source in `research.md`.
- Dates in CE / BCE; names in the forms of `style.md`.
- Where versions of a Jain story differ, follow the Terapanth version, or the latest explanation if they don't
  contradict (`accuracy.md` §4). Record the others in `verify.md`.

### Other stories (author's decision: extremely rare, later books only)
**The Jain reference books always come first.** A story of another kind may be added only when all of these hold:
- it is in one of the **later books** of the series. Until the author says from which book, none are used in
  Books 1–4 (the Awaken circle) (open decision 10 in SKILL.md);
- no story from the Jain reference books makes the same point, after a proper search;
- it sharpens the discussion; it is never there for color;
- it is **extremely minimal**: a few lines, at most one in a chapter, and in only a few chapters of a book.

The kinds allowed under these conditions:
- **fables** and parables;
- **motivational and biographical stories** of real people;
- **Zen stories**;
- **historical events**.

Rules:
- **Real and sourced, like everything else.** Take each one from a published source you have opened (a recognized
  collection, a biography, a history), cite it in the Notes, and tell it as the source tells it. No invented
  anecdotes, no "a famous story says" without a source, and no quotes put into a real person's mouth.
- **Name what it is.** A Zen story is introduced as a Zen story, a fable as a fable, never as Jain teaching. Where
  its point differs from the Jain teaching, say so in "Where the analogy breaks".
- **Retell in your own words.** Modern translations and biographies may be under copyright; quote at most a
  sentence (`sources-and-citations.md`, "Copyright").
- **Keep them to a few lines,** so the teaching stays at the center. They count toward the chapter's word budget.
- Plan each one in the table of contents with its source and the reason no Jain story could make the point, so the
  author can approve or drop it. Check `ledger.md` so none is repeated.

### How a story enters the characters' world
Choose per chapter and record in `plan.md`:

| Way | How |
|---|---|
| **Told** | A character, or a fictional monk or nun, tells it to another (a Muni to male characters, a Sadhvi or Samani to female characters: `story-bible.md`) |
| **Found** | A character reads it in a real book, or hears it told by a fictional monk or nun, following the same rule on who talks to whom (never put the telling into a real person's mouth) |
| **Visited** | For a true story: a character is at the real place where it happened, and the story comes alive there |
| **Mirrored** | The narrator sets the story beside the characters' moment, and the reader sees the echo |

Whatever the way:
- Make it strong, dramatic, engaging, mesmerizing and persuasive. The drama comes from pacing and description (light,
  sound, setting).
- Events, names, places and dates may not be added. Dialogue may be dramatized within the limits in `accuracy.md`
  §7: faithful to the source, and no new teachings in the mouths of real persons.

### Balance: the discussion is the center (author's decision)
The chapter exists for its discussion: the philosophical side, the reasoning behind the teaching, and how it applies.
The characters' scene and the story open the door to it and come back at the end, but they don't carry the chapter.

When budgeting a chapter, use this as a guide, and adjust it to the topic:

| Part | Share of the chapter |
|---|---|
| Teaser and the characters' scene | about 15% |
| The main story | about 10% |
| **Discussion and "Where the analogy breaks"** | **about 50%** |
| Back to the story, doodle placeholder, practice, three questions, cliffhanger | about 25% |

The **Notes** are budgeted on top of the chapter's share, but within the book's 75,000-word total: plan their length
per chapter in `plan.md`.

In the discussion, go deep rather than wide:
- give the tradition's own reasoning step by step (how the Acharya argues, not just what he concludes);
- raise the objections a thoughtful reader would raise, and answer them from the sources;
- use the reasoning modes from `voice-and-language.md` (logical, psychological, etymological, historical, at times
  metaphorical) where they fit the topic;
- keep returning to the question the chapter set out to answer.

A chapter that tells its story well but leaves the discussion thin isn't finished.

### Discussion
Four lenses. Mark each in the prose, so the reader always knows whose claim it is. Characters may voice questions and
doubts; the answers stay sourced.

- **a. Tradition (the teaching).**
  - What the tradition says, in plain words, with its source. Where Terapanth has its own reading, follow it
    (`accuracy.md` §4).
  - Short Prakrit or Sanskrit lines only when copied exactly from the source, translated as `accuracy.md` §2
    describes.
  - Where other Jain traditions differ, one line says so.
- **b. Scholars, philosophy, psychology, other religions.**
  - Named scholars.
  - Where philosophy or psychology meets the idea and where it parts from it.
  - Other religions described fairly, from their own sources.
- **c. Science.**
  - Well-supported current research tied to the idea or the practice (`sources-and-citations.md`, "Science").
  - It illustrates; it never proves.
  - If there is none, leave the lens out, with no "not proven" note.
- **d. Back to life.** The idea at work in the characters' situation and in the reader's own: work, family, screens,
  study, money, friendship.

### Where the analogy breaks
Every comparison in the discussion has limits. Say plainly where the modern parallel (a psychological idea, another
religion, the everyday example, a scientific image) stops matching the Jain teaching, and why the difference matters.
It is about where a comparison stops fitting, never about whether science supports the teaching (`accuracy.md` §5).

### Back to the story
Return to the story and to the characters, and look at both again with what the reader now knows.

### Doodle placeholder (required in every chapter)
Don't draw or generate images. Write a clear description the author can draw from later.

**Where it goes (author's decision):** inside the text, between two paragraphs, at the exact point the doodle
illustrates: for example, right after the story's last line, or right after the passage that states the idea it
shows. **Never under its own section heading**, and never just below the chapter title or at the end of the chapter.
Mark it with a bold label line so it stands out:

```
**[Doodle placeholder: to be drawn by the author]**

::: doodle
Idea: <the one idea from this chapter the doodle should carry, in one sentence>
What the reader should feel: <the reaction it should get: a smile, a pause, recognition…>
Scene: <the setting, the people or objects, what is happening>
Composition: <what is in the center, what is around it, foreground and background>
The key detail: <the one visual detail that makes the idea land>
Expressions: <faces and body language of the people shown>
Text in the doodle: <one caption or speech bubble, at most one short line, or "none">
Size and placement: <half page or full page; "here, right after …" naming the passage it follows>
:::
```

Every line must be filled in, and everything in it must come from the chapter itself (its scene, story or teaching).
A chapter isn't finished without this block.

### A practice
One small thing to try this week, tried first by a character. It must be:
- concrete: what, when, for how long;
- safe for any reader, including young ones;
- taken from a named practice (Preksha, samayik, anupreksha, a vow) with its source;
- shaped by well-supported science where it exists.

Never suggest it in place of medical care.

### Three questions
To check understanding and to reflect (proposal). Suggested mix: one about understanding, one that applies the idea,
and one open question.

### Cliffhanger
Ends every chapter (`story-bible.md`, "Cliffhangers"). The last chapter of a book ends on the book's cliffhanger.
Then write the chapter summary and update the character ledger (`memory-and-continuity.md`).

### Terms and spellings
No glossary is printed at the end of a chapter; terms are explained in the Notes. Keep the internal record of
spellings in `book-series/drafts/glossary.md`: one line per term, with the plain form used in the text, the diacritic
form and the Devanagari copied from the source. It is a working list for consistency, not part of the book.

### Notes (author's decision: at the end of the book)
The book has a **Notes** section **at the end**, in the style of books such as *The Power of Habit* and *Think Like a
Monk*: notes grouped by chapter, after the last chapter. Nothing of it appears inside or after a chapter. The text
stays clean: no numbers, brackets or citations in the running prose.

**How it is written:** while writing each chapter, put its notes in a separate file, `chNN/notes.md`, not in the
chapter draft. When the book is closed, gather all the chapters' notes into the book's `notes.md`, in chapter order,
under a heading for each chapter. That file is the end-of-book Notes section.

**The form of each note (author's decision, from *The Power of Habit*'s Notes pages).** Each note starts with a
**lead-in**: the opening words of the sentence it belongs to, copied exactly from the chapter, **in bold**. Then,
on the same line, the source, and then any explanation in full sentences. In the printed book a page number will
stand before the lead-in; in the drafts there is none (layout is out of scope for now).

- The lead-in is a phrase of about 4 to 10 words, never a single word. For a term, use the opening words of the
  sentence where the term first appears, then name the term in italics with a colon: `**lead-in** *term*: …`.
- Copy the lead-in exactly as it stands in the chapter, so a reader can find the place.
- One note per place. If a sentence needs both a source and a term explanation, put them in the same note.
- Under each chapter heading, start with a short paragraph listing the short names used for the sources.

(An example of the form, from Book 1, Chapter 1.)

```
## Chapter 1. The door

**The word "Jain" comes from jina** *Pravesh Path*, paras. 29, 32. *jina*: Acharya Mahapragya gives two
meanings. The first is "one whose knowing goes beyond the senses" (para. 29); the second, "one who has conquered
attachment and aversion" (para. 32). …

**Madduka's answer was careful** *Pravesh Path*, paras. 104–128. The dialogue keeps the source's questions and
answers. …
```

Within a chapter, notes are in the order their lead-ins appear.

**Two kinds of note:**
1. **Source notes.** Every quotation, fact, story, study and figure gets one: the full source in the forms of
   `sources-and-citations.md` ("Citing in the draft"), plus anything the reader may want to know about it (a
   variant version, an edition, a translation note).
2. **Term notes.** The **first time a Jain or Indic term appears in a book** (for example *jina*, *arhat*,
   *arihant*, *jinendra*, *tirthankara*, *siddha*, *kevalgyan*, *karma*, *samayik*), the Notes give a **detailed
   explanation**, built from the sources:
   - what the word means, and where it comes from (the root and etymology, as the sources give them);
   - how the tradition uses it, and what it does and doesn't mean;
   - how it relates to nearby terms and spelling forms (for example *arhat*, *arihant* and *arahanta*; *jina* and
     *jinendra*), and which form this series uses;
   - where the series goes deeper into it ("Book 5 returns to this");
   - its sources, cited like any other note.

   In the text, the term gets only a short plain explanation the first time, so the reader isn't held up; the
   detail waits in the Notes at the end of the book. This covers "Bhagavan" as well. Later chapters of the same book use the term without a new note. Each book starts
   afresh, because each book must be readable on its own; a later book may give a shorter note that points back.

Record in `ledger.md` which terms got a full note in which book and chapter, so none is missed or repeated within a
book. Every term note follows `accuracy.md`: nothing in it may go beyond what the sources say.
