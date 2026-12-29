# CMIT Day 2 Report: How an LLM Reads Text

## What I investigated

Today I learned that an LLM does not read text exactly like a human. It first breaks text into tokens. A token can be a complete word, part of a word, punctuation, or a space. I compared English, Roman Urdu, and Urdu using GPT-2 and DistilGPT-2 tokenizers.

## My prediction and result

Before running the code, I predicted that Urdu would use the most tokens because the model tokenizer is more familiar with English and Latin-script text. The results supported my prediction:

| Language | Average tokens |
|---|---:|
| English | 7.00 |
| Roman Urdu | 13.70 |
| Urdu | 46.55 |

The same counts were produced by both GPT-2 and DistilGPT-2 in this experiment. English was the most compact, Roman Urdu used more tokens, and Urdu used the most. Urdu used about 6.65 times more tokens than English in this small sample.

## What I learned from the sentence counts

I counted ten normal sentences and ten bakery-business sentences in all three forms. For the normal sample, the averages were 6.70 tokens for English, 13.80 for Roman Urdu, and 43.80 for Urdu. For the business examples, the averages were 7.30, 13.60, and 49.30 respectively. The complete results are saved in `my_token_counts.csv`.

I also learned that spelling affects token cost. For example, `shukriya`, `shukria`, and `shukriyah` used 4, 3, and 4 tokens. The spellings `address`, `adres`, and `addresss` used 1, 2, and 2 tokens. This means inconsistent customer spelling can increase the number of tokens an application processes. The full table is in `spelling_comparison.csv`.

## Next-token prediction

For the prompt `The bakery is`, the five most likely next tokens were `located`, `a`, `open`, `also`, and `owned`. For `Please deliver the order`, they were `in`, `to`, `within`, `by`, and `as`. For `A customer asks for`, they were `a`, `the`, `an`, `his`, and `more`.

These are probabilities, not guaranteed answers. I also learned that a predicted token may be only part of a word. The detailed probabilities are in `next_word_predictions.csv`.

## Daily token estimate

For a shop receiving 200 messages per day, I used the measured business-message average of 23.4 input tokens and assumed that each answer uses 80 tokens. The estimated usage is:

- Input messages: **4,680 tokens per day**
- Input messages plus replies: **20,680 tokens per day**

This is only an estimate because real usage also includes system instructions, conversation history, and different reply lengths. The calculation is saved in `daily_token_calculation.csv`.

## My conclusion

The experiment showed me that language and spelling can have a large effect on token usage. Urdu used the most tokens in this test, while English used the fewest. I also learned that token counts depend on the specific tokenizer, so I must name the model whenever I report token measurements. Before using these estimates for a real business, I would test more messages and measure actual response lengths.
