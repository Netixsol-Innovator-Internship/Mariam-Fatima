# Day 1: Setup and first clean dataset

## What I did
Set up Python, pandas and pytest, audited twcs.csv, cleaned it, and tested the cleaning script.

## Faults found
(Run the notebook. The day1.md it creates has the real counts in a table.)

- Dates are not in ISO format
- Line breaks and repeated spaces in messages
- HTML codes such as &amp;
- Emails, phone numbers, links and numeric user mentions in text
- Checked for: missing or duplicate IDs, blank text, unreadable dates
- Missing reply IDs are normal and are kept

## Date rule experiment
I swapped day and month in the date format. The tests failed. I restored the rule and they passed.
Evidence: date_bug_evidence.txt

## My own rule
Links are replaced with [URL], because a shared link can lead to personal screenshots or account pages.

## Privacy limits
Masking uses patterns. Names, street addresses and unusual formats can remain.
clean.csv is a random sample (seed 42) of the cleaned data.

## What I learned
- (write 2 or 3 points in your own words)
