#!/usr/bin/env python3
"""Flag AI-writing patterns in a Lamp Within draft.

Usage: check_style.py <draft.md> [more drafts...]
Patterns live in ../checklist/patterns.tsv (editable). Exit code 1 if any "never" pattern is found or a "ration"
pattern goes over its limit. The script only catches patterns; the full checklist still needs a human-style read.
"""
import re
import sys
from pathlib import Path

PATTERNS = Path(__file__).resolve().parent.parent / "checklist" / "patterns.tsv"


def load_patterns():
    rows = []
    for n, line in enumerate(PATTERNS.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 5:
            sys.exit(f"patterns.tsv line {n}: expected 5 tab-separated columns")
        level, lang, limit, pattern, note = parts[:5]
        try:
            rx = re.compile(pattern, re.IGNORECASE | re.MULTILINE)
        except re.error as e:
            sys.exit(f"patterns.tsv line {n}: bad regex: {e}")
        rows.append((level, lang, limit, rx, note))
    return rows


def allowed(limit, words):
    if limit.endswith("/1000w"):
        return int(limit.split("/")[0]) * max(words, 1) / 1000
    return int(limit)


def check(path, rows):
    text = Path(path).read_text(encoding="utf-8")
    # Drop spaces around line breaks (Markdown indentation) so a name split across two lines still matches.
    # Line breaks themselves are kept, so line numbers stay right.
    text = re.sub(r"[ \t]*\n[ \t]*", "\n", text)
    words = len(text.split())
    line_starts = [0] + [m.end() for m in re.finditer("\n", text)]

    def line_of(pos):
        lo, hi = 0, len(line_starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if line_starts[mid] <= pos:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    problems = 0
    print(f"== {path} ({words} words)")
    for level, lang, limit, rx, note in rows:
        hits = list(rx.finditer(text))
        if not hits:
            continue
        if level == "check":
            where = ", ".join(f"L{line_of(h.end() - 1)} «{' '.join(h.group(0).split())}»" for h in hits[:8])
            print(f"  [CHECK] {note}: {where}")
            continue
        cap = allowed(limit, words) if level == "ration" else 0
        over = len(hits) > cap
        if level == "never" or over:
            problems += 1
            tag = "NEVER" if level == "never" else f"OVER ({len(hits)} > {cap:g})"
        else:
            tag = f"ok ({len(hits)} of {cap:g})"
        where = ", ".join(f"L{line_of(h.end() - 1)} «{' '.join(h.group(0).split())}»" for h in hits[:8])
        more = f" …+{len(hits) - 8}" if len(hits) > 8 else ""
        print(f"  [{tag}] {note}: {where}{more}")
    if problems == 0:
        print("  no pattern problems (still read it against ai-writing-checklist.md)")
    return problems


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    rows = load_patterns()
    total = sum(check(p, rows) for p in sys.argv[1:])
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
