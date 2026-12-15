# One Spreadsheet Formula That Saves an Hour

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Yalo-z/spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Yalo-z/spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

A tiny program for the make.fun bounty of the same name. Running `python3 main.py` writes one reusable Sheets/Excel formula -- with a tiny example table, a when-to-use line and an error checklist, 1000 characters or fewer -- to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), after checking it is within the limit. The formula cleans a pasted list in a single spill: trim, lowercase, drop blanks, dedupe, sort.

## Why this formula

Messy lists arrive from sign-up forms, CRM exports, and copy-pasted
emails, and cleaning one by hand eats the hour this entry gives
back. Each function earns its place in the chain. TRIM removes the
stray spaces people type around addresses. LOWER folds case so the
same person typed two ways collides into one row. FILTER drops the
blank rows every pasted list carries. UNIQUE keeps the first copy
only, and SORT leaves a list a human can scan. Because the result
spills from a single cell, new rows clean themselves with no
helper columns to maintain and no macro to trust.

MIT licensed; see `LICENSE`.
