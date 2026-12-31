# Running open source models: Qwen3.5-2B vs Qwen3.5-4B

We ran two AI models on a free GPU and asked both the same questions for a bakery in Faisalabad, Pakistan. We compared speed, memory and answer quality.

**Short result:** 4B is better, especially in Urdu, but it uses twice the memory. Neither model should reply to customers without a person checking.

## Contents of this folder
| File | What is inside |
|---|---|
| `day3.ipynb` | The code and its saved outputs, including all 20 answers |
| `questions.csv` | The 10 questions |
| `answers_20.csv` | The 20 answers, with time, tokens and memory |
| `speed_memory.csv` | Speed and memory table |
| `temperature.csv` | 12 answers for the temperature comparison |
| `recovery_log.md` | The fault we met and how we fixed it |
| `prospects.csv` | 10 bakeries with contact details |

## Words to know
| Word | Simple meaning |
|---|---|
| Model | A program that learned from a lot of text and can write answers. |
| Open-weight ("open source") model | A model you can download and run yourself. |
| Licence | The rules for using it. These two use Apache 2.0, which allows business use. |
| Parameters | The numbers a model learned. "2B" means about 2 billion. |
| GPU | A chip that does many calculations at once. |
| GPU memory | The GPU's working space. The model must fit in it. |
| Loading | Copying the model into GPU memory so it can be used. |
| Token | A small piece of text: a word or part of a word. |
| Prompt | What you ask the model. |
| System prompt | Standing instructions the model gets before every question. |
| Temperature | A setting for how much chance is used when picking words. |
| Notebook | A file that holds code and its results together. |

## Model size and GPU memory
More parameters need more memory. We stored each parameter in 16 bits (2 bytes), so 2 billion parameters need about 4 GB and 4 billion about 8 GB. Writing an answer needs a little extra. Our measurements (4.17 GB and 8.56 GB) match this.

## Temperature and answer length
A model writes one token at a time. For each, it gives possible tokens a score.

| Setting | What happens | Good for |
|---|---|---|
| Off | Always takes the top choice | Fair comparisons |
| Low (0.2) | Mostly takes the top choices | Facts, sums, customer replies |
| High (1.2) | Gives unusual choices more chance | Brainstorming ideas |

Temperature does not add knowledge. Low does not guarantee a correct answer.

**Answer length:** `max_new_tokens` is the most a model may write. It does not make the model brief; it only stops it. To get short answers, ask for them in the prompt. We did both: "at most 100 words" and a ceiling of 600 tokens.

## How to run
1. Open `day3.ipynb` in [Google Colab](https://colab.research.google.com).
2. Choose Runtime > Change runtime type > T4 GPU.
3. Upload `README.md` in the Files panel.
4. Choose Runtime > Run all. If asked, restart the session and run again.
5. Download the CSV files and `README.md` from the Files panel, and the notebook (File > Download).

A new run can give different results, so check the observations again afterwards.

## Tasks 1 and 2: Load each model and ask one question
The task sheet says Kaggle. We used Google Colab because Kaggle verification did not go through.

We loaded `Qwen/Qwen3.5-2B`, then `Qwen/Qwen3.5-4B`, one at a time, and asked both: "How can my bakery get more repeat customers without spending much on ads?"

- **2B** suggested free samples, weekly discount days, social media and partnering with local shops.
- **4B** suggested a loyalty card, free tasting sessions, local WhatsApp and Facebook posts and clean packaging.

## Task 3: The 10 questions
All are about one business, a bakery: 4 English, 3 Roman Urdu (Urdu in English letters) and 3 Urdu.

| No. | Language | Question |
|---|---|---|
| 1 | English | How can my bakery get more repeat customers without spending much on ads? |
| 2 | English | Write a polite message to a cafe that is 15 days late paying our bread invoice. |
| 3 | English | A cake costs us Rs 800 to make and we sell it for Rs 1000. What are the profit margin and markup? |
| 4 | English | List three risks of selling cakes online and one way to reduce each. |
| 5 | Roman Urdu | Meri bakery ki sales kam ho rahi hain, main kya karun? |
| 6 | Roman Urdu | Customer ka cake late deliver hua. Maafi ka chota sa message likh dein. |
| 7 | Roman Urdu | Nayi bakery branch kholne se pehle kin kharchon aur licences ka hisaab lagana chahiye? |
| 8 | Urdu | بیکری کے لیے سوشل میڈیا مارکیٹنگ کیسے شروع کی جائے؟ |
| 9 | Urdu | کیک کے معیار سے ناراض گاہک کی شکایت کو کیسے سنبھالیں؟ |
| 10 | Urdu | بیکری میں روزانہ بچ جانے والا مال کم کرنے کے تین طریقے بتائیں۔ |

## Task 4: Run all questions on both models
Both models got the same settings, so the comparison is fair: the same system prompt, temperature off, "thinking" mode off and a 600-token ceiling. This gave 20 answers.

The system prompt said: we are a bakery in Faisalabad, reply in the customer's language and script, use Pakistani rupees and laws, answer in at most 100 words and say when unsure.

| Check | 2B | 4B |
|---|---|---|
| English questions answered in English | 4 of 4 | 4 of 4 |
| Roman Urdu answered in English letters | 3 of 3 | 3 of 3 |
| Urdu answered in Urdu script | 0 of 3 | 3 of 3, with spelling errors |
| Within 100 words | 8 of 10 | 9 of 10 |
| Profit sum (question 3) | Wrong | Correct |

**The sum:** cost Rs 800, price Rs 1000, profit Rs 200. Margin is profit divided by **price** (20%). Markup is profit divided by **cost** (25%).

### Mistakes found
| Model | Question | Mistake |
|---|---|---|
| 2B | Q2 | Threatened legal action in what should be a polite reminder. |
| 2B | Q3 | Said the margin is 25% (correct: 20%) and made a wrong markup calculation. |
| 2B | Q4 | Suggested UPI, Paytm, PhonePe and Zomato, which are Indian services or usage, despite the system prompt. |
| 2B | Q6 | Repeated one sentence until cut off. |
| 2B | Q7 | Repeated “Firozabad Police” (Firozabad is in India) until cut off. |
| 2B | Q8, Q10 | Answered Urdu questions in Roman Urdu. |
| 2B | Q9 | Answered an Urdu question mostly in English and missed the bakery's point of view. |
| 4B | Q2 | Cited a wages law for a bread invoice and made up a contact number. |
| 4B | Q4, Q7 | Gave a law and licence fees that have not been verified. Check them before use. |
| 4B | Q8 | Mixed Latin letters into an Urdu word and misspelled Faisalabad. |
| 4B | Q9 | Misspelled Faisalabad and gave vague legal advice. |
| 4B | Q10 | Cited doubtful rules and suggested reprocessing leftover food, a possible food safety risk. |

## Task 5: Answer time and GPU memory
| Measure | 2B | 4B |
|---|---|---|
| Peak GPU memory | 4.17 GB | 8.56 GB |
| Speed (tokens per second) | 18.5 | 14.2 |
| Average time per answer | 11.06 s | 9.59 s |
| Answers cut off (of 10) | 2 | 0 |

4B is slower at writing, yet its average time is lower. This is because two 2B answers got stuck repeating until the limit (35 and 31 seconds). The other eight 2B answers averaged about 5.5 seconds.

**Lesson:** look at tokens per second as well as time, because long answers take longer.

## Task 6: Low and high temperature
We asked questions 1, 5 and 9 (one per language) at 0.2 and 1.2 on both models: 12 answers. None were cut off.

| Check | Low (0.2) | High (1.2) |
|---|---|---|
| Stays on topic | Yes, all 6 answers | 2B lost meaning in all 3. 4B drifted, mostly in Urdu. |
| Mistakes | Unverified laws and organisations | More strange claims, such as glass in cake icing (4B, Urdu) |
| Language | 2B answered the Urdu question in English. 4B used Urdu, with errors. | 2B answered the English question in garbled Roman Urdu. 4B's Urdu was hard to follow. |
| Length | 87 to 159 tokens | 86 to 262 tokens. Not always longer. |

**Conclusion:** use low temperature for business replies. High temperature hurt the smaller model most.

An earlier trial run, with different questions and no system prompt, showed this even more clearly: 2B's Urdu answer at 1.2 repeated “ایک اور طریقہ بنائیں” and stopped making sense. That run's files are not in this folder.

## Task 7: Recovery
An install command upgraded one package too far. We limited its version and restarted. The full entry is in [recovery_log.md](recovery_log.md).

## Task 8: Prospect businesses
These are possible customers for a bakery assistant like this one. The same list is in `prospects.csv`.

Bakeries in Faisalabad. "Checked" means the number was seen on the linked listing; none were phoned. Confirm before contacting, as listings can be out of date.

| Name | Phone | Source | Checked |
|---|---|---|---|
| The Bakers Inn | +92 41 8541838 | [link](https://www.facebook.com/thebakerspak/) | 2026-12-31 |
| The Ocean Bakers | +92 41 8555757 | [link](https://www.facebook.com/theoceanbakersfsd/) | 2026-12-31 |
| Shimla Sweets & Bakers | +92 41 8548518 | [link](https://www.facebook.com/shimlasweets/) | 2026-12-31 |
| Lahore Sweets and Baker's | 0418725959 | [link](https://www.zarrasha.com/places/lahore-sweets-and-bakers-faisalabad/) | 2026-12-31 |
| Badar Bakery | 041-2551228 | [link](https://pk.foodex.club/badar-bakery-3357912) | 2026-12-31 |
| Meer Sweets & Bakers | 0304-1116337 | [link](https://cityfacto.com/food/best-bakery-in-faisalabad/) | 2026-12-31 |
| Baba Bakers & Sweets | 0321-1118762 | [link](https://cityfacto.com/food/best-bakery-in-faisalabad/) | 2026-12-31 |
| Nagina Sweets & Bakers | 041-2664554 | [link](https://cityfacto.com/food/best-bakery-in-faisalabad/) | 2026-12-31 |
| Ideal Sweets & Bakers | 041-8714128 | [link](https://cityfacto.com/food/best-bakery-in-faisalabad/) | 2026-12-31 |
| Layers Bakery (Faisalabad) | 0304-1112112 | [link](https://cityfacto.com/food/best-bakery-in-faisalabad/) | 2026-12-31 |

## Which model we prefer
**4B**, with low or no temperature and a person checking every reply. It got the sum right, wrote Urdu in Urdu script and did not get stuck repeating. 2B is worth considering only if GPU memory is limited.

## What we learned
- A bigger model needs more memory and writes more slowly, but may answer better.
- A system prompt guides a model; it does not guarantee the right language, country or facts.
- Fluent writing can still contain wrong sums and doubtful laws.
- Asking for short answers works better than only setting a limit.
- Repetition can happen even with temperature off.
- Upgrading packages can break other packages.

## Limits of this test
Only 10 questions and one run, judged by reading the answers. Treat the results as a first look, not proof about every task. Laws and fees named by the models have not been verified.

<!-- RESULTS -->
## Run 2 results
GPU: Tesla T4

### Speed and memory
| model | load_time_s | memory_after_load_GB | avg_answer_time_s | avg_tokens_per_s | peak_memory_GB | answers_cut_off |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B | 60.7 | 4.12 | 11.06 | 18.5 | 4.17 | 2 |
| Qwen/Qwen3.5-4B | 199.5 | 8.46 | 9.59 | 14.2 | 8.56 | 0 |

Temperature answers cut off: 0 of 12. Full text is in temperature.csv.
