# jain-series-skill

A Claude Code skill, `jain-series`, for writing **The Lamp Within / अंतर्दीप**: a ten-book series on Jain
thought in the Terapanth tradition, for Jain Vishva Bharati, written in English for the general public.

The skill guides Claude through the whole writing process:

| Mode | What it does |
|---|---|
| S | Build the series cast (an ensemble of invented characters) and their arc across the ten books |
| A | Plan a book: the table of contents, with chapters, sub-chapters and word budgets (300 pages at most) |
| A2 | Write the book chapter by chapter, after the table of contents is agreed |
| B | Research a chapter from the Jain library, outside scholarship and current science |
| C | Write a chapter, check its style and accuracy, and update the records |
| D | Review a draft |
| E | Revise a draft after feedback |

Start with `SKILL.md`. The rules are in `references/`:

- `accuracy.md`: no inventions, checked sources, Hindi understood before it is written in English
- `series-plan.md`: the ten books, their questions and source books
- `story-bible.md`: the cast, cliffhangers, fictional monastics and real places
- `chapter-structure.md`: the character-led chapter, the main story and other stories, the doodle placeholder, the
  Notes at the end of the book (sources and term explanations)
- `sources-and-citations.md`: the three source layers, science, outside scholars, citations
- `voice-and-language.md`: the author's voice (option D), the reader, sensitive topics
- `style.md`: names and titles, Hindi book titles, dates, American spelling
- `memory-and-continuity.md`: the record files that carry knowledge between chapters and books
- `sync.md`: fetching and uploading the shared drafts (`jain-series-drafts`) so several people can work together
- `ai-writing-checklist.md`: signs of AI writing to avoid

`scripts/check_style.py` checks a draft against `checklist/patterns.tsv` (AI-writing patterns, names, dates,
spelling, voice) and prints its word count. It needs only Python 3:

```
python3 book-series/jain-series-skill/scripts/check_style.py <draft.md>
```

## Where it lives

This repository sits at `book-series/jain-series-skill/` inside the project folder `07- Kaushal Muni Project/`,
next to the drafts (`book-series/drafts/`). Claude Code finds the skill through a link:
`.claude/skills/jain-series -> ../../book-series/jain-series-skill`. To set it up in a fresh copy of the project,
run from the project folder:

```
git clone https://github.com/AnkitSurana/jain-series-skill.git book-series/jain-series-skill
ln -s ../../book-series/jain-series-skill .claude/skills/jain-series
git clone https://github.com/AnkitSurana/jain-series-drafts.git book-series/drafts
```

The skill reads the Jain library through the `jain-library-local` connector (full text, this project only). The
series drafts are written to `book-series/drafts/` in the project folder, which is a copy of the private repository
`jain-series-drafts`. Claude fetches it before every task and uploads the work after it.

The book text in the library is the publishers' copyright and is not part of this repository.
