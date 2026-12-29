# Day 2 — How an LLM Reads Text

## Main notebook

Open [day2.ipynb](./day2.ipynb) in Google Colab and run all cells from top to bottom.

## What the notebook does

1. States a measurable token-count hypothesis.
2. Counts English, Roman Urdu, and Urdu tokens for ten sample sentences.
3. Counts tokens for ten bakery-business sentences in all three forms.
4. Compares four words with three spellings each.
5. Repeats counts with GPT-2 and DistilGPT-2.
6. Shows five likely next tokens for three prompts.
7. Estimates daily usage for 200 messages.
8. Generates the one-page `day2.md` report.

## Files generated after running

- `my_token_counts.csv`
- `spelling_comparison.csv`
- `next_word_predictions.csv`
- `daily_token_calculation.csv`
- `day2.md`

Token counts depend on the selected tokenizer. A token can be a whole word or only a word fragment.
