# Accuracy rules

The author's first rule: **do not invent things that do not exist.** In practice that means:
- no spelling mistakes
- no wrong references and no source given to the wrong book
- no hallucination, misinformation, fake claims or inventions

These rules apply in every mode. They come before style.

## 1. Every claim has a checked source
- Every fact in a draft (doctrine, quote, verse, name, date, place, number, historical event, scientific finding) must
  appear in the chapter's `research.md` with its exact source.
- **Open the source before you cite it.** For library books, call `get_section` and read the text, then confirm that
  the claim is really there. Don't cite from a label, a summary, a search snippet or memory.
- **Cite the right source.** Book title, author, edition or year, and page or paragraph must all come from the record
  you opened (`get_book` gives the bibliographic data). If two books say the same thing, cite the one you actually read.
- **Re-read the section before finishing.** After drafting, re-open every cited section and confirm: right book, right
  page or paragraph, and the claim matches what the text says, not a stronger version of it.
- If a needed fact can't be found, **leave it out** and tell the user what is missing. Never fill a gap with something
  plausible.

## 2. Hindi, Prakrit and Sanskrit from the sources
The skill writes in English, but it reads Hindi sources and may quote Devanagari titles, terms or short verses.

- **Copy, don't retype.** Take Devanagari text from the source text (`get_section`, `search_text`), character for
  character. Never write a Devanagari word or verse from memory.
- **The library text can have errors.**
  - About 20 of the 58 books were OCR-scanned from print. 3 books have font-conversion problems: भेद में छिपा अभेद
    and जैन दर्शन : मनन और मीमांसा, parts 1 and 2.
  - To see which, run `sqlite3 library/catalog.sqlite "select file_name, ocr_status, has_font_artifacts from books"`.
  - If a word looks wrong (broken matras, odd characters, a misspelled common word), don't correct it silently. Note it
    in `verify.md` as "check against print edition".
- **Book titles and author names:** copy them exactly as `get_book` gives them. Use the same form every time.
- **Transliteration:** one form per term, from `book-series/drafts/glossary.md`. If a term isn't there yet, add it with its
  Devanagari source spelling.
- Every Prakrit or Sanskrit line goes into `verify.md` to be checked against the latest JVB edition.
- **Understand first, then write in English (author's instruction).** Read a Hindi source the way a careful human
  reader would. Don't convert it line by line.
  1. Read the whole section, plus what comes before and after, until you can say in your own words what the author
     argues, why, with what example, and with what limits.
  2. Note the terms the author uses in a special sense, and how the author defines them.
  3. Then write the idea in natural English for today's reader: extract the information, the idea, the reasoning
     and where it applies (rule 3).
  4. Check it back against the Hindi. The English must say neither more nor less than the source, and keep the
     author's emphasis.
- **Translating quotations.**
  - Translate a Prakrit or Sanskrit line from the Hindi rendering the JVB source gives, not directly from the original.
  - A direct quotation from a Hindi book is translated faithfully: no added meaning, no smoothing away of a hard
    point.
  - Keep the Devanagari original next to the translation in `research.md`.
  - List each translation in `verify.md` ("our translation, from the Hindi of <book>, <unit> <n>").
  - Don't use another sect's or a website's translation as the authority for a verse.

## 3. Scriptures quoted inside other books, and editions
- **Units of citation.** Each library book is cited in the unit the connector gives: पृष्ठ (page) for 28 books,
  अनुच्छेद (paragraph) for 23, पंक्ति (line) for 7. Paragraph and line numbers are not printed page numbers. Cite
  them as they are ("para. <n>", "line <n>") and list them in `verify.md` as "find the printed page".
- **Agam verses.** As far as the catalog shows, the library holds no Agam text itself. Agam verses in it are quoted
  inside an Acharya's book. Cite what you actually read, in the form "<Agam> <chapter.verse>, as quoted in <author>,
  *<title>*, <unit> <n>". Never cite the Agam directly as if you had opened it. Every such verse goes to `verify.md` for checking against the JVB Agam
  edition.
- **Editions.** Many library copies are older than the latest JVB editions (some are from 1977 or 1991). Give the year
  of the copy you read. In `verify.md`, mark page numbers "to be updated to the latest edition".
- **The same book in two editions** (e.g. जैन दर्शन के मूल सूत्र, 2000 and 2019): use the newer one and say which
  you read.

## 4. Terapanth positions
Some teachings have a distinctly Terapanth reading that differs from other Jain traditions and from everyday
meanings of the English words. Examples: how *daya* (compassion) and *dana* (giving) are understood, and image
worship. In such places:
- Follow what the Terapanth sources in the library actually say, and cite them.
- Don't let the everyday English meaning ("kindness", "charity") replace the doctrine.
- If the sources aren't clear, don't decide. Flag it in `verify.md` for the Saman or Samani reviewer and tell the user.
- **When sources differ (author's decision).** Two books, two editions, or two Acharyas may explain a point
  differently.
  - If the explanations differ but don't contradict each other (one is fuller, clearer or more up to date), use the
    **latest** one: the newest edition, or the most recent work. Note the older one in `research.md`.
  - If they truly contradict each other (one says X, the other says not-X), don't choose. Record both, with their
    sources, in `verify.md`, and ask the author.

## 5. Science-like claims inside the source books (author's decision)
Some source books explain practices in scientific terms of their time (for example, linking meditation centers to
glands, or claims about health effects). For each such claim, look for current research (`sources-and-citations.md`,
"Science"):
- **Well-supported by current studies:** include the claim and attach the studies.
- **Not supported, or no studies found:** the claim may still be included, as the teaching of its source. Attribute
  it ("Acharya Mahapragya explains that…"). Don't add any note that science doesn't support it or that it isn't
  proven, and don't attach weak or unrelated studies to prop it up.
- In both cases the claim stays accurate to its source (§1). Never state such a claim in the narrator's own voice as
  established fact, and never call it "scientific" unless studies are attached.

## 6. Science and scholarship
- Cite only a study or book you have opened: its page, abstract or publisher record. Confirm that the title, authors,
  year and journal match.
- Never give a DOI, ISBN, page number or URL you didn't see yourself. Check that a DOI opens the same paper.
- Report what the study found, at the strength it found it ("linked with", not "causes", unless it shows cause).
- Name the scholar and the work. No "scholars say".

## 7. Invented material: what is allowed
Allowed only here:
- the series cast, their lives and their world (`story-bible.md`), kept consistent with the character ledger;
- description in retelling a story (light, sound, setting), never new events;
- dramatized dialogue inside a retold story, within the limits below;
- the doodle description.

Never invented: tales attributed to the tradition, events in real lives, statistics, studies, quotations or dates.

**Dialogue in stories (author's decision): allowed.** When retelling a story (the main story, or a fable, biographical, Zen or historical story), you may
write dialogue the source doesn't record, to make the scene live. Limits:
- It must follow the source's events and meaning exactly. It may voice what the source describes; it may not add
  events, change outcomes, or add a new point.
- **For Bhagavan Mahavira, the Acharyas and any real monk or nun:** dramatized lines may only put into speech what
  the source says they taught or did. Never give them a teaching, opinion or saying the sources don't contain.
- Never present dramatized dialogue as a quotation. Quotation marks with a citation are only for words a source
  actually records.
- Outside retold stories, real persons get no invented words at all (`story-bible.md`).

## 8. Final accuracy pass (before a draft is shown as finished)
Fill in the table at the top of `verify.md`:

| # | Claim (short) | Source opened | Location | Matches? | Needs human check by |
|---|---|---|---|---|---|

- Every row must say **yes** under "Matches?". If it can't, take the claim out of the draft, or mark it clearly as
  unresolved and tell the user.
- Then list what people must still check: Prakrit or Sanskrit lines (JVB edition), doctrine (senior Saman or Samani),
  history and science (subject expert), and any OCR doubts (print edition).
