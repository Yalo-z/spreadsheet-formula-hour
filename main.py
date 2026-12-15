#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour: write the entry text.

The formula cleans a pasted list in one spill: TRIM strips stray
spaces, LOWER folds case so Ana@ and ana@ collide, FILTER drops the
blanks, UNIQUE dedupes, SORT orders the result. Sheets and Excel 365
both run it as written.
"""

import os
from pathlib import Path

ENTRY = """FORMULA (paste in B2, Sheets or Excel 365):
=SORT(UNIQUE(FILTER(LOWER(TRIM(A2:A500)),TRIM(A2:A500)<>"")))

EXAMPLE - messy sign-up emails in A, result spills from B2:
A: " Ana@Mail.com " | ana@mail.com | (blank) | BOB@mail.com | bob@mail.com
B: ana@mail.com, bob@mail.com (one per row, sorted, no dupes/blanks)

USE IT WHEN: a pasted list (emails, names, SKUs) needs cleaning before you mail, count or join it - no Find/Replace, no helper columns, updates itself.

CHECKLIST:
- All-blank range returns #CALC!/#N/A: add one real row first.
- Widen A2:A500 if your list grows past row 500.
- It lowercases everything: skip LOWER(...) for case-sensitive codes.
- Numbers stored as text stay text; wrap with VALUE if you need sums.
- Older Excel without dynamic arrays shows #NAME? - use Sheets/365."""
LIMIT = 1000


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT or ENTRY != ENTRY.strip():
        raise ValueError("entry must be trimmed text within the limit")
    for part in ("FORMULA", "EXAMPLE", "USE IT WHEN", "CHECKLIST"):
        if part not in ENTRY:
            raise ValueError(f"entry is missing its {part} section")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
