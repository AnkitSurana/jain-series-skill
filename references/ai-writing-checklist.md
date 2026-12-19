# AI-writing checklist

Based on Wikipedia's "Signs of AI writing" (read 2026-12-19), cut down to what applies to a book. The Wikipedia page
calls these observations, not rules, and warns that removing surface signs alone doesn't fix weak writing. So this list
has two parts:

1. **Patterns**, which `scripts/check_style.py` finds (exact lists in `checklist/patterns.tsv`).
2. **Judgment checks**, which a script can't catch. Read for them yourself.

Levels (open decision 9 in SKILL.md): **never** = remove every one; **ration** = allowed up to a limit, only where it
earns its place. Punchlines from the author's language notes may use a rationed form (one "not X but Y" per chapter) when it is
a real "aha" line.

## 1. Patterns (script)
- **Overused AI vocabulary** (never): delve, tapestry, testament, pivotal, underscore, showcase, boasts, bolster,
  garner, intricate, interplay, meticulous, vibrant, foster, leverage, multifaceted, align with, resonate with,
  valuable insights, deep dive. Rationed: landscape, crucial, enhance, profound.
- **Promotional language** (never): nestled, in the heart of, groundbreaking, renowned, transformative, rich heritage,
  embark, unlock, unleash, "in today's fast-paced world".
- **Avoiding plain "is"** (never): serves as, stands as, functions as.
- **Inflated significance** (never): plays a crucial/pivotal/vital role, is a testament/reminder, indelible mark,
  deeply rooted, setting the stage.
- **Superficial "-ing" tails** (never): "…, highlighting / reflecting / ensuring / fostering / contributing to…".
- **Vague attribution** (never): experts say, studies show, scholars believe, many believe. Name the person or the
  study.
- **Formulaic endings** (never): in conclusion, in summary, overall, despite these challenges.
- **Negative parallelism** (ration): "not just X but Y" once per chapter; "rather than" twice.
- **Em dashes** (ration): at most 3 per 1000 words. Use commas, colons or periods.
- **Chat residue and hedges** (never): "I hope this helps", "here is a revised…", "is there anything else",
  "it's important to note", "not widely documented", "based on available information". (Dialogue such as "would you
  like…" is fine inside a story.)
- **Placeholders and tracking links** (never): [insert…], TODO, XX, utm_source=. The `::: doodle` block is the one
  allowed placeholder.
- **The author's style decisions** (`style.md`):
  - never: a shortened name ("Mahavira", "Mahapragya", "Mahashraman"), Mahaprajna, Vikram Samvat / AD / BC dates,
    British spellings (colour, centre, travelled, realise, judgement…);
  - check: other names written without their title (Acharya Bhikshu, Acharya Tulsi, Bhagavan Rishabhdev).
- **Voice option D** (check): "we Jains", or the author speaking as "I". Fine inside a character's speech; not in the
  narrator's or author's voice.

Besides **never** and **ration**, the script has a third level, **check**: shown for a human look, never counted as a
failure.

## 2. Judgment checks (read the draft)
- **Rule of three.** Lists of three adjectives or three short phrases that make thin analysis look complete. Keep a
  triple only when there really are three things (the three jewels are three; "calm, clear and kind" probably isn't).
- **Generic instead of specific.** AI drifts to the likeliest phrasing: "a great teacher" instead of what the teacher
  actually did. Prefer the concrete fact, name, number, place or gesture.
- **Elegant variation.** Calling the same thing by changing names (the monk / the ascetic / the renunciant / the holy
  man) to avoid repetition. Pick one name and keep it.
- **Every paragraph the same shape.** Vary sentence and paragraph length. Short sentences are allowed. So are long
  ones that carry an argument.
- **Restating at the end of every section.** Don't summarize what was just said. End on the next question, an image or
  the punchline.
- **Fake balance.** "Some say X, others say Y" without a source on either side.
- **Too much formatting.** No bold in running prose, no bullet lists in the story or discussion, no emoji, headings in
  sentence case.
- **Invented detail.** Every name, date, quote, verse and statistic must be in `research.md`. If you can't point to
  it, remove it (rule 1, `accuracy.md`).
- **Summary instead of extraction.** If a passage follows the source's order and could be the source's own summary,
  rewrite it around the idea and its use in life (rule 3).
- **Citations.** Every citation must lead to the exact page, verse or article. No home-page links. Never an ISBN, DOI or
  page number you didn't see yourself.

## Signs of human writing worth keeping (Wikipedia, section 11)
Plain verbs (wrote, not authored; used, not utilized; died, not passed away). A clear "is" or "has". A definite
statement where the source allows one ("the only", "the first"). An honest qualifier where it's needed ("perhaps",
"often").
