# Recovery log

## Entry 1: dates masked as phone numbers
- **Problem:** the first version of the notebook changed `ordered on 2017-10-31` to `ordered on [PHONE]`.
- **Cause:** the phone pattern accepted any long run of digits and hyphens.
- **How it was found:** AI-assisted code review, then reproduced with a one-line example.
- **Fix:** only mask matches with 10 or more digits.
- **Check:** `test_dates_are_not_masked_as_phones`.
- **Next time:** test what a rule must NOT change, as well as what it must change.

## Entry 2: date and time masked as a phone number
- **Problem:** `ordered 2017-10-31 22:10` became `ordered [PHONE]:10`.
- **Cause:** the date plus the hour made 10 digits.
- **How it was found:** AI-assisted code review.
- **Fix:** digits inside a date are no longer counted.
- **Check:** `test_date_followed_by_time_is_kept`.
- **Next time:** test dates with and without times.
