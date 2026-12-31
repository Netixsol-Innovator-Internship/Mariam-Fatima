# Qwen3.5 comparison

<!-- RESULTS -->
## Measured results
GPU: Tesla T4

### Speed and memory
| model | load_time_s | memory_after_load_GB | avg_answer_time_s | avg_tokens_per_s | peak_memory_GB | answers_cut_off |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B | 61.3 | 4.12 | 20.37 | 18.6 | 4.16 | 9 |
| Qwen/Qwen3.5-4B | 109.1 | 8.46 | 25.41 | 14.0 | 8.53 | 8 |

### Temperature comparison (first 150 characters of each answer)
| model | id | level | tokens | answer |
|---|---|---|---|---|
| Qwen/Qwen3.5-2B | 1 | low | 400 | Building a loyal customer base for a small bakery without heavy advertising budgets relies on **exceptional experience, community integration, and str |
| Qwen/Qwen3.5-2B | 1 | high | 400 | Building a sustainable small bakery without heavy advertising budgets is all about **high emotional engagement** and **frictionless value**. In the ba |
| Qwen/Qwen3.5-2B | 5 | low | 400 | Kiryana (kirana) dukaan mein sales kam hone ka matlab hai ki aapki dukaan mein **demand (paise ki zarurat)** kam ho rahi hai ya **supply (paise ki kam |
| Qwen/Qwen3.5-2B | 5 | high | 400 | Kishank, aapki kirana apani sales par kamai ka shukriya. Lekin sales kam hona ek common problem hai jo roz ki tarah kaam karta hai. Isay solve karein  |
| Qwen/Qwen3.5-2B | 9 | low | 400 | ناراض گاہک کی شکایت کو سنبھالنے کا بہترین طریقہ **سردی، دباؤ اور وقت کی کمی** سے بچاؤ ہوتا ہے۔ بہترین رویہ "صبر" اور "شفقت" پر مبنی ہوتا ہے۔ درج ذیل م |
| Qwen/Qwen3.5-2B | 9 | high | 400 | ناراض گاہک کی شکایت کو پورا سنبھالنے اور اعتماد کو قوت دینے کے لیے پکڑائی ہونے والے چار طریقوں کو اپنانا بہترین عمل ہے۔ یہ طریقوں کو آپشنل طور پر استع |
| Qwen/Qwen3.5-4B | 1 | low | 400 | Building a loyal customer base for a small bakery without a large advertising budget relies on **relationship marketing** and **operational excellence |
| Qwen/Qwen3.5-4B | 1 | high | 400 | Building a loyal customer base without a big marketing budget relies entirely on **relationship building** and **frictionless experiences**. For a sma |
| Qwen/Qwen3.5-4B | 5 | low | 400 | Kirana dukaan ki sales kam hone ka karan aksar market competition, customer habits, ya product variety mein hota hai. Is situation ko theek karne ke l |
| Qwen/Qwen3.5-4B | 5 | high | 400 | Kiryana (daily needs) store ka sales kam hona ek common masla hai, lekin yeh hal ki j sakta hai agar aap thode strategical taur par sochein. Zyadatar  |
| Qwen/Qwen3.5-4B | 9 | low | 400 | ناراض گاہک کی شکایت کو سنبھالنا کسی بھی کاروبار یا ادارے کے لیے ایک چیلنج ہے، لیکن اگر اسے درست طریقے سے ہاتھ میں لیا جائے تو یہ گاہک کی وفاداری کو بڑ |
| Qwen/Qwen3.5-4B | 9 | high | 400 | ناراض گاہک کی شکایت کو سنبھالنے کا بہترین طریقہ صرف اس بات کا نہیں ہے کہ گاہک کو سکون حاصل کیا جائے، بلکہ یہ اچھا عمل ہے جو برانڈ کی قیادت کرے اور دوس |
