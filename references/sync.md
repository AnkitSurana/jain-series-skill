# Sharing the work: syncing `book-series/drafts/` with GitHub

Several people work on the series, and most of them are not technical. **Claude does all the git work.** The person
only approves the steps when Claude Code asks. Explain each step to them in plain words ("I'm fetching the latest
version", "I'm uploading your chapter"), never in git terms.

## The setup
- `book-series/drafts/` in the project folder is a copy of the private GitHub repository
  **https://github.com/AnkitSurana/jain-series-drafts** (branch `main`). It holds only Markdown files: no library
  files, no database, no PDFs.
- **If `book-series/drafts/` doesn't exist:** fetch it with
  `git clone https://github.com/AnkitSurana/jain-series-drafts.git book-series/drafts` from the project folder.
- **If `book-series/drafts/` exists but isn't linked to that repository** (`git -C book-series/drafts remote -v` doesn't show it): stop and
  tell the person. Don't overwrite anything.
- **Who is working:** check `git -C book-series/drafts config user.name`. If it's empty, ask the person for their name and email
  once, and set them for this repository only (`git -C book-series/drafts config user.name "…"`, `user.email "…"`). Use that name
  in `status.md` and in the save messages.
- **Always the person's name, never "Claude".** Every "Who" or "in progress by" entry in `status.md`, and the name in
  every save message, is the person Claude is working for, as `git -C book-series/drafts config user.name` gives it. Claude
  is the tool, not the collaborator: other people need to know whom to ask.
- **Access:** each person needs to be invited to the GitHub repository by its owner, and signed in to GitHub on their
  computer once (`SETUP.md`). If fetching or uploading fails because of access, explain that in plain words and
  stop; don't try to work around it.

## At the start of every mode (before reading anything else)
1. **Fetch the latest version:** `git -C book-series/drafts pull --rebase`.
   - If it fails because there's no internet, say so. Work can continue, but tell the person it will be uploaded
     later, and don't take a chapter that might already be taken.
   - If it reports a clash, follow "Clashes" below.
2. **Check `status.md`.** If the chapter (or for mode S, the series cast; for mode A, the book's table of contents)
   is marked **in progress** by someone else, stop and tell the person who has it. Don't touch its files.
   - If a claim is more than 7 days old, ask the series owner before taking it over.
3. **Take it:** mark it in `status.md` as *in progress by <name>, <date>*, then save and upload at once:
   `git -C book-series/drafts add status.md`, `git -C book-series/drafts commit -m "Take <what> (<name>)"`, `git -C book-series/drafts push`.
   If the upload is refused because someone else uploaded first, fetch again (step 1) and check again (step 2).

## While working
- Save files as you go. Commit locally at natural points, for example after the research notes are done:
  `git -C book-series/drafts add -A` and `git -C book-series/drafts commit -m "<what> (<name>)"`.
- Write only in the files that belong to the task, and only in the current book's section of the shared records
  (`character-ledger.md`, `ledger.md`), so two people working on different books never edit the same lines.
- Changes to `story-bible.md` or `glossary.md` that alter what is already there need the series owner's approval.
  Adding a new line is fine.

## At the end of every mode
1. Update the records (`memory-and-continuity.md`, "After every mode"), and in `status.md` set the new state and
   **release the claim** (clear "in progress by").
2. Save and upload:
   - `git -C book-series/drafts add -A`
   - `git -C book-series/drafts commit -m "<Book N, Chapter M>: <what was done> (<name>)"`, for example
     "Book 2, Chapter 3: draft written (Ronak)"
   - `git -C book-series/drafts pull --rebase`, then `git -C book-series/drafts push`
3. Tell the person in one line that the work is saved and uploaded. If the upload failed, say so, and say it will
   be retried next time.

If a session has to stop halfway, still save and upload what is done, and leave the claim in place with a note in
`status.md` ("half done: research finished, draft not started").

## Clashes
A clash happens when two people changed the same lines.
- **In `status.md`, `ledger.md`, `character-ledger.md` or `glossary.md`:** the lines usually add up. Keep both
  people's lines, remove the git markers, check the result makes sense, then continue
  (`git -C book-series/drafts add <file>`, `git -C book-series/drafts rebase --continue`).
- **In a draft, a table of contents, or `story-bible.md`:** don't choose. Undo the attempt
  (`git -C book-series/drafts rebase --abort`), tell the person in plain words which file clashed, and ask the series owner to
  decide.
- **Never** force an upload (`push --force`), delete someone else's work, or rewrite the history.

## What never goes into this repository
Library files, the database, PDFs, or long passages of book text. Short quotations with their sources in research
notes and drafts are fine. The repository is private; never make it public.
