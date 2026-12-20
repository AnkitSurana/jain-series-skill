# Sources and citations

Read `accuracy.md` first; it overrides anything here.

## Three layers (proposal, page 9)

| Layer | What | Role | Where to find it |
|---|---|---|---|
| I. The texts of the tradition | The Agams and the works of the Acharyas, in the latest JVB editions | The authority for every teaching | `jain-library-local`, then checked against the latest JVB edition |
| II. The living teaching | Acharya Shri Mahashraman ji's works, Saman and Samani teaching, JVB Institute courses | How the teaching is lived today | Library books only, for now (author's decision: no websites) |
| III. The modern context | The latest scholarship and research on the mind, habits, health and ecology | Illustrates, never proves | Web: peer-reviewed journals, university and established publishers |

**Where the Jain sources come from (author's decision).** The tradition's sources are the books in this project,
read through `jain-library-local`:
- the 58 books indexed now;
- books added later with the add-books skill (for example Dheeraj's PDFs, once processed).

For each book of the series, the main source books are listed in `series-plan.md`. Chapter-level sources are found
through the connector's labels and filters (`find_labels`, `search_books`, `get_book`, `get_section`), starting from
those main books. If a chapter needs a book that is in the project only as an unprocessed PDF, tell the user, so it
can be added with the add-books skill. For Jain doctrine, don't go around the library to other websites or books.

The library is the finding tool. Each passage still gets checked against the newest JVB edition before release.

**Web tools:** use web search to find sources, then open and read the page itself (a web-fetch agent if there's no
direct fetch tool) before citing it. Never cite a search-result snippet.

**Layer II sources (author's decision):** no websites for JVB or Acharya Shri Mahashraman ji for now. Use the books
by Acharya Shri Mahashraman ji and the other Acharyas, Samans and Samanis in the library.

**Books in the project that are not in the library yet.** `sources/Dheeraj/` holds about 34 PDFs that haven't been processed
(Ronak is converting them; don't OCR or read them directly). Several matter for the series, for example:
- story collections: महाप्रज्ञ की कथाएं भाग 1–2, तुलसी पद्य साहित्य की बोधकथाएं;
- आगम के आलोक में;
- अणुव्रत के 11 नियम;
- नमस्कार महामंत्र: एक अनुशीलन;
- जीवन विज्ञान;
- the Tattvartha Sutra.

**Author's decision:** plan and write with the current library. Don't wait for these PDFs. When a chapter would
clearly benefit from one of them, flag it in `plan.md` or `research.md` and tell the user, so it can be processed and
added with the add-books skill.

**Outside scholarship (lens b), author's decision: allowed.** Books and papers by academic scholars of Jainism,
philosophers, psychologists and scholars of other religions may be used, from the web or published sources, under
the same rules as everything else:
- open and read the work before citing it;
- name the scholar and the work;
- report their view at its real strength;
- keep it apart from the tradition's teaching.

Outside scholarship never overrides the Terapanth sources on what the tradition teaches. Where they differ, give the
tradition's teaching as the teaching, and the scholar's view as the scholar's.

**Stories.** Each chapter's main story comes from the Jain reference books in the library, always. Stories of other
kinds (fables, motivational and biographical stories, Zen stories, historical events) are used extremely rarely, only
in the later books, and only when no Jain story makes the point; each from a published source you have opened and
cited in the Notes (`chapter-structure.md`, "Other stories").

**Library notes:**
- The four जैन विद्या भाग 1–4 books have text but no vectors yet, so `similar_passages` won't find them. Use
  `search_text` and `get_book` for them.

## Using the library (`jain-library-local`, includes the book text)
1. `find_labels("<topic in Hindi, transliteration or English>")` → label ids.
2. `search_books([ids])` → books by tier (A main subject, B major topic, C discussed). Start with A/B.
3. `get_book("<title>")` → bibliographic data and sections with summaries.
4. `get_section(id)` → the section's text and its labels with page/paragraph evidence.
5. `search_text("<exact Hindi word>")` for exact wording; `similar_passages(label=…)` for related sections.

The summaries and labels are the labelers' notes. Use them to find a passage, never as the source of a claim.

## Science: relate the practices to the latest research
The author wants the practices and ideas tied to current science, for a better approach. For each chapter:

1. **Search for recent work first.** Prefer the last 5–10 years and the newest systematic review or meta-analysis on
   the question. Use older work only when it is the classic, still-accepted study, and say so.
2. **Weigh the evidence**, from strongest to weakest:
   - systematic review or meta-analysis;
   - randomized controlled trial;
   - observational study;
   - small or single study, or a preprint.

   Record the level for each study in `research.md`. In the draft, describe a finding at the strength it was found
   ("linked with", not "causes").
3. **Attach only what is well supported.** Look for retractions, failed replications, or a newer review that
   disagrees. Attach a finding only if it still stands: a systematic review, a meta-analysis, or consistent
   randomized trials. If the evidence is weak or mixed, attach nothing. Don't write that the evidence is weak or that
   something "isn't proven" (author's decision; see `accuracy.md` §5).
4. **Tie it to the practice.** Where research bears on a practice in the chapter (breathing, attention, fasting,
   forgiveness, gratitude, restraint, diet, ecology), use it to shape the practice step: how long, how often, what to
   be careful about. Science informs how the practice is done. It doesn't change what the tradition teaches.
5. **Keep the line clear.**
   - Science illustrates; it never proves a teaching.
   - Never claim that science has "confirmed" karma, the soul or anything outside its method.
   - Don't point out where science doesn't support a teaching (author's decision). "Where the analogy breaks" is
     about the limits of a comparison, not about proof.
6. **Health:** describe findings, don't prescribe. Add a short safety note where a practice could affect health
   (long breath-holding, fasting).

## Other religions and philosophies (lens b)
- Describe another tradition from its own primary texts in a standard translation, or from a recognized scholar of
  that tradition. Never from a Jain book's summary of it alone.
- Name the text or scholar. Use the tradition's own terms correctly.
- Compare fairly. Show where it meets the Jain idea and where it differs, without ranking.

## Citing in the draft (author's decision: Notes, not inline)
- **No citations in the running text.** Every source goes in the **Notes at the end of the book**, keyed by the words
  it belongs to (`chapter-structure.md`, "Notes"), in the style of *The Power of Habit* and *Think Like a Monk*. While
  writing, they are kept in the chapter's `notes.md`.
- Write each source in these forms (templates, not real references):
  - a book you read: (<author>, *<title>*, <year of the copy>, <unit> <n>), where the unit is p. / para. / line, as
    the connector gives it
  - a verse read inside another book: (<Agam> <chapter.verse>, as quoted in <author>, *<title>*, <unit> <n>)
  - science: (<first author>, <year>, *<journal>*)
- The publisher may adjust the exact format at layout. Drafts are plain Markdown; no PDF.
- Full references go in the chapter's `research.md`. Include the URL or DOI you opened for web sources.
- No tracking links (utm_…), and no links to a site's home page instead of the page itself.

## Copyright
- **JVB books:** JVB is the publisher, so quoting them is fine for this series. Still, quote short passages and retell
  the rest.
- **Other books, articles and websites** (non-JVB scholars, science, other religions' texts in modern translation):
  quote at most a sentence or two, always with the source, and put the idea in your own words otherwise. Note every
  outside quotation in `verify.md` so the publisher can check permissions.
- Drafts and book text stay on this computer.
