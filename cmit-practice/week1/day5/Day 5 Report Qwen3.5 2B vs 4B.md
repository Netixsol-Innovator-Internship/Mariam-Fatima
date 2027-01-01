# Day 5 Report: Qwen3.5 2B vs 4B

Find which model works better as a business assistant for a small bakery-café in Pakistan. The business has a bakery, a café with reading seats, a garden and a flower shop.

## What was done

- Ran both models on 20 business questions in English, Roman Urdu and Urdu, plus 2 unrelated ones.
- Scored each answer 0 (poor), 1 (partly useful) or 2 (good), with AI help.

## Results

| Measure | 2B | 4B |
| --- | --- | --- |
| Total score out of 40 | 13 | 28 |
| English average out of 2 | 1.00 | 1.57 |
| Roman Urdu average out of 2 | 0.71 | 1.43 |
| Urdu average out of 2 | 0.17 | 1.17 |
| Average answer time (seconds) | 8.31 | 9.82 |
| Tokens per second | 15.01 | 13.66 |
| Peak GPU memory (GB) | 4.21 | 8.63 |

## Findings

- 4B scored higher on 14 questions, equal on 5 and lower on 1.
- 2B was weakest in Urdu. 4B still used some wrong Urdu words.

## Recommendation

Use Qwen3.5-4B if the extra memory is available. A person should check Urdu and food safety answers before customers see them. The scores should also be confirmed by a second reviewer.
