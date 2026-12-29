# Recovery log

## Entry 1: dates masked as phone numbers
- **Problem:** the first version of the notebook changed `ordered on 2017-10-31` to `ordered on [PHONE]`.
- **Cause:** the phone pattern accepted any long run of digits and hyphens.
- **How it was found:** AI-assisted code review, then reproduced with a one-line example.
- **Fix:** only mask matches with 10 or more digits.
- **Check:** `test_dates_are_not_masked_as_phones`.
- **Next time:** test what a rule must NOT change, as well as what it must change.
