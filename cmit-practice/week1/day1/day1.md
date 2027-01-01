# Day 1: Setup and first clean dataset

## What I did
Set up Python, pandas and pytest, audited twcs.csv, cleaned it, and tested the cleaning script.

## Faults found
Rows in raw file: 2,811,774

| Fault | Rows | Treatment |
|---|---:|---|
| Missing tweet ID | 0 | remove row |
| Duplicate tweet ID, same text | 0 | keep first |
| Duplicate tweet ID, different text | 0 | keep first, report |
| Blank text | 0 | remove row |
| Unreadable date | 0 | remove row |
| Date not in ISO format | 2,811,774 | convert to ISO UTC |
| Line breaks or repeated spaces | 312,623 | collapse to one space |
| HTML codes such as &amp; | 97,802 | decode |
| Email addresses | 5 | mask [EMAIL] |
| Phone-like numbers | 26,118 | mask [PHONE] |
| Links | 631,485 | mask [URL] |
| Numeric user mentions | 1,796,060 | replace with @user |
| Numeric customer author IDs | 1,537,843 | replace with C1, C2... |
| No reply ID (normal for some tweets) | 794,335 | keep |

## Duplicate IDs
Removed as duplicates (same text): 0
Removed as conflicts (different text): 0

## GPU
The GPU check was run on Google Colab (T4) because Kaggle identity verification was not approved.

## Date rule experiment
I swapped day and month in the date format. The tests failed. I restored the rule and they passed.
Evidence: date_bug_evidence.txt

## My own rule
Links are replaced with [URL], because a shared link can lead to personal screenshots or account pages.

## Privacy limits
- Masking uses patterns. Names, street addresses and unusual formats can remain.
- Any 10-digit number can become [PHONE], including order numbers.
- Customer IDs are replaced with C1, C2 and so on, but tweet IDs are kept, so a row can still be matched to the public dataset.

## Sample
clean.csv holds 2,000 rows of whole conversations (seed 42).
In the sample, 3 replies point to tweets that are not in the dataset.

## What I learned
- A rule needs tests for what it must not change: my phone rule first masked dates.
- Private data can sit in more than one place: I masked IDs in the text but left them in author_id.
- Work is only reviewable when the scripts, results and evidence are saved as files in the repository.
