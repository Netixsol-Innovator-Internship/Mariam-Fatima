# Day 5: Qwen3.5-2B vs Qwen3.5-4B for a bakery-café assistant

## What this task is
We tested two models as a business assistant for a small neighbourhood bakery-café in Pakistan.
The business sells bakery items, coffee and tea. It has reading seats, a garden and a flower shop.

Each model answered 20 questions (7 English, 7 Roman Urdu, 6 Urdu) and 2 off topic questions.
Answers were scored 0 (poor), 1 (partly useful) or 2 (good). Scoring was done with AI help.

## Results

| Measure | 2B | 4B |
|---|---|---|
| Total score out of 40 | 13 | 28 |
| Average answer time (s) | 8.31 | 9.82 |
| Tokens per second | 15.01 | 13.66 |
| Peak GPU memory (GB) | 4.21 | 8.63 |

4B gave better answers. It needs about twice the GPU memory.

## Files

| File | What is in it |
|---|---|
| run_config.json | Model names, settings, library versions and system prompt |
| checkpoint_2B.json, checkpoint_4B.json | Saved answers, tokens and time for each question |
| run_log.csv | Time, tokens, retries and language for each answer |
| day5_results.csv | Questions and answers from both models |
| day5_score_sheet_1.xlsx | Final scores, reasons and comparison totals |
| language_breakdown.csv | Speed and length by language |
| off_topic_test.csv | Replies to the 2 unrelated questions |
| comparison_table.csv | Summary made before scoring. Its quality rows still say pending |
| speed_memory.png | Chart of speed and memory |
| time_per_question.png | Chart of answer time for each question |

## How to run

The notebook or script that produced these results is not in this set of files.
Add it to the folder and write its name here: `[script name]`.

Setup used:
- GPU: Tesla T4
- transformers 5.18.0
- torch 2.14.1+cu130
- Data type float16
- Models: `Qwen/Qwen3.5-2B` and `Qwen/Qwen3.5-4B`

Steps:
1. Open a machine with a GPU. The 4B model used 8.63 GB of GPU memory.
2. Install the libraries: `pip install transformers==5.18.0 torch==2.14.1`
3. Run `[script name]` with the settings in `run_config.json`.
4. Open the score sheet and check the scores on the Comparison tab.

Main settings: temperature 0.3, top_p 0.9, max_new_tokens 590, repetition_penalty 1.05, seed 42, word limit 150.

## Things to know
- A person should check Urdu and food safety answers before customers see them.
- The scores should be confirmed by a second reviewer.
