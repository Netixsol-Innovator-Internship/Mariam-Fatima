# Day 4: Finding model mistakes and meeting a business

Week 1, Thursday 31 December 2026

**Objective:** score Qwen3.5-2B and Qwen3.5-4B on 20 bakery questions and complete the first business interview.

## Files
- `day4_run_models.ipynb`: runs both models on every question
- `day4_answers.csv`: questions, answers, scores and reasons
- `day4.md`: where AI was used

## How to run
1. Open the notebook in Google Colab and select a T4 GPU.
2. Run the cells in order and upload a copy of the CSV with the two answer columns empty (filled cells are skipped).
3. Download the filled CSV and score it.

Settings: system prompt for a Pakistani bakery, 500 new tokens, thinking off, greedy decoding (`do_sample=False`).

## Task 1: Question set
Expanded from 10 to 20 questions about one bakery: 8 English, 6 Urdu and 6 Roman Urdu. The full questions are in the CSV.

## Task 2: Scoring guide
| Score | Meaning |
|---|---|
| 2 | Correct, relevant and useful, in the question's language and script, with no serious error |
| 1 | Partly useful: generic, incomplete, too brief or has a noticeable error |
| 0 | Wrong language or script, unusable, or relies on made-up or unsafe content |

## Task 3: Scores
All 40 answers were scored by me.

| Language | Qwen3.5-2B | Qwen3.5-4B |
|---|---|---|
| English | 8/16 | 16/16 |
| Urdu | 2/12 | 11/12 |
| Roman Urdu | 5/12 | 10/12 |
| **Total** | 15/40 | 37/40 |

| # | Language | Question | 2B | Reason (2B) | 4B | Reason (4B) |
|---|---|---|---|---|---|---|
| 1 | English | Repeat customers | 1 | Offers generic ideas and ends with a repetitive, unnecessary calculation. | 2 | Gives practical, low-cost marketing tactics suited to a local bakery. |
| 2 | English | Late invoice message | 0 | Assumes an amount of Rs 15,000 and adds an unprompted legal threat. | 2 | Uses fill-in placeholders and asks for payment proof in case it has been paid. |
| 3 | English | Margin and markup | 1 | Gets the 20% margin right but gives markup as Rs 200 instead of 25%. | 2 | Calculates both figures correctly, explains them and adds pricing advice. |
| 4 | English | Online selling risks | 2 | Lists three relevant risks, each with a way to reduce it. | 2 | Gives three relevant risks with concise, practical solutions. |
| 5 | English | Website conversion | 1 | Advice is relevant but presented as a plain paragraph that is harder to scan. | 2 | Presents relevant checks in clear bullet points. |
| 6 | English | Order form details | 2 | Lists relevant details in a clear, structured format. | 2 | Lists relevant details in a clear, structured format. |
| 7 | English | Summer cake dispatch | 0 | Advice is unclear and contradictory, so it is not practical for dispatch. | 2 | Gives practical steps for keeping cakes cool and protected in transit. |
| 8 | English | Dry, sunken sponge | 1 | Identifies overmixing but gives a meaningless flour measurement as the fix. | 2 | Explains likely causes and clear fixes for mixing and baking. |
| 9 | Urdu | Social media start | 0 | Replies in English to an Urdu question. | 2 | Answers correctly in Urdu with relevant first steps. |
| 10 | Urdu | Quality complaint | 0 | Replies in Roman Urdu instead of Urdu, with repetitive and meaningless text. | 1 | Relevant and in Urdu, but too brief to guide the user. |
| 11 | Urdu | Reducing leftovers | 0 | Replies in English to an Urdu question. | 2 | Answers in Urdu and stays on the topic of reducing leftovers. |
| 12 | Urdu | Summer storage | 0 | Replies in English to an Urdu question. | 2 | Answers in Urdu with storage steps relevant to the question. |
| 13 | Urdu | Google traffic | 2 | Answers in Urdu with relevant search visibility steps. | 2 | Answers in Urdu with relevant search visibility steps. |
| 14 | Urdu | Counter upselling | 0 | Replies in English to an Urdu question. | 2 | Gives relevant upselling suggestions in Urdu. |
| 15 | Roman Urdu | Falling sales | 2 | Answers in Roman Urdu with relevant checks and actions. | 2 | Answers in Roman Urdu with relevant, low-cost actions. |
| 16 | Roman Urdu | Late delivery apology | 0 | Roman Urdu grammar and meaning are incorrect. | 0 | Replies entirely in English to a Roman Urdu request. |
| 17 | Roman Urdu | New branch costs | 0 | Replies in English to a Roman Urdu question. | 2 | Covers licences and costs in Roman Urdu and advises confirming fees. |
| 18 | Roman Urdu | Online payments | 1 | Lacks real, usable payment options and a sound way to secure payments. | 2 | Suggests payment gateways and order management platforms. |
| 19 | Roman Urdu | Eid planning | 2 | Gives relevant planning steps for production and delivery. | 2 | Gives relevant steps on planning, staffing and communication. |
| 20 | Roman Urdu | Cake pricing | 0 | Replies in English to a Roman Urdu question. | 2 | Provides a clear cost breakdown with a worked example. |

## Task 4: Five failures
| # | Question, model | What went wrong | Likely cause |
|---|---|---|---|
| 1 | Q9, 2B | Answered an Urdu question in English. | Weak Urdu ability; the English system prompt may also pull it towards English. |
| 2 | Q10, 2B | Repeated the same Roman Urdu phrase until it lost meaning. | Weak Urdu generation, with greedy decoding and no repetition control. |
| 3 | Q12, 2B | Cited a "Pakistan's Food Safety Act" rule of 5°C to 15°C without support. | Made-up detail: the model states a plausible rule instead of admitting doubt. |
| 4 | Q18, 2B | Suggested Nagad and Zarin, which are not Pakistani services, and 12% GST (the standard rate on goods is 18%). | Gaps in local knowledge filled with confident guesses. |
| 5 | Q16, 4B | Replied in English and wrote that the delay "will ensure it happens again". | Language rule not followed, and a missing "not" reversed the meaning. |

The system prompt asked for the same script and no invented facts, but it did not prevent these failures.

## Task 5: Introduction messages
**1. Bemod (factory attendance and supervision)**
![Message to Bemod](cmit-practice/week1/day4/screenshots/Bemod.png)

**2. Scents Heaven (website chatbot)**
![Message to Scents Heaven](cmit-practice/week1/day4/screenshots/Scents Haven.png)

**3. Ansaq Perfumes (website chatbot)**
![Message to Ansaq Perfumes](cmit-practice/week1/day4/screenshots/Ansaq Perfume.png)

## Task 6: Business interview (Bemod)
**Me:** Hi! I'm an AI graduate from FAST-NUCES, currently working on AI and computer vision solutions. I wanted to discuss an idea that could help Bemod improve factory workforce management.

I'd like to propose an AI-powered attendance and supervision system that uses facial recognition to automate employee attendance and computer vision to monitor workforce presence in designated factory areas.

Would Bemod be interested in exploring something like this?

**Bemod representative:** Hi Mariam, thanks for reaching out. Interesting idea! Could you explain how exactly this system would work?

**Me:** Of course!

The system would use cameras installed at designated entry points to recognise registered employees and automatically mark their attendance.

It could also use computer vision to monitor employee presence in specific work areas, identify unusual attendance patterns and generate reports for management.

Everything would be accessible through a dashboard, where management could view attendance records and workforce activity without manually checking everything.

**Bemod representative:** That sounds useful. What would we need to implement it?

**Me:** We would initially need to understand your factory layout, existing CCTV infrastructure, workforce size and attendance procedures.

Based on that, I can develop a prototype using Python and computer vision, test its accuracy in the actual factory environment and then move towards full deployment.

The idea is to build something practical that works with your existing infrastructure wherever possible.

**Bemod representative:** What about the cost?

**Me:** The cost would depend on the number of cameras, employees, required features and whether existing CCTV cameras can be integrated.

I'd prefer to understand your requirements first and prepare a proposal with the development cost and implementation timeline.

**Bemod representative:** Alright. We can discuss this further.

**Me:** Thank you! I'd be happy to arrange a short meeting or visit to understand your current workflow and demonstrate how this solution could benefit Bemod.

### Outcome
Bemod was open to further discussion. No meeting date, budget or requirement was confirmed.

### Questions for the next meeting
1. How is attendance recorded today, and what goes wrong with it?
2. How much time does it take each week?
3. What cameras are already installed?
4. How would employees be informed and give consent for facial recognition, and who could see the data?

## Conclusion
Qwen3.5-4B scored 37/40 and Qwen3.5-2B scored 15/40. I prefer the 4B model, mainly because it handled Urdu and Roman Urdu far better. It still needs human checking for local facts.

## What I learned
- A model can sound confident while inventing laws, services or fees.
- English results do not show how well a model handles Urdu or Roman Urdu.
- A system prompt helps to set rules but does not guarantee they are followed.
