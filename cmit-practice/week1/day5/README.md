# Day 5: Qwen3.5-2B vs Qwen3.5-4B for my bakery-café

## How to run
1. Open `day5_model_comparison.ipynb` in Google Colab.
2. Choose Runtime, Change runtime type, T4 GPU.
3. Choose Runtime, Restart session and run all. The questions are inside the notebook.

A new run can give different answers and timings. The scores belong to the saved run.

## Final result
| Metric | Qwen3.5-2B | Qwen3.5-4B |
| --- | --- | --- |
| Quality: total score (out of 40) | 13 | 28 |
| Quality: average English (out of 2) | 1.00 | 1.57 |
| Quality: average Roman Urdu (out of 2) | 0.71 | 1.43 |
| Quality: average Urdu (out of 2) | 0.17 | 1.17 |
| Speed: average answer time (s) | 8.31 | 9.82 |
| Speed: tokens per second | 15.01 | 13.66 |
| Memory: peak GPU memory, all GPUs (GB) | 4.21 | 8.63 |
| Answers saved | 20 | 20 |

I choose Qwen3.5-4B if the extra GPU memory is available. A person should check Urdu and food safety answers. I scored all 40 answers, wrote the reasons and chose the model myself.

Settings: temperature 0.3, top-p 0.9, max 590 new tokens, repetition penalty 1.05, seed 42, word limit 150, float16.

## Files
- `day5_model_comparison.ipynb`: notebook with 40 saved answers
- `day5_score_sheet.xlsx`: my scores, reasons and totals
- `comparison_table.csv`: comparison table
- `Day_5_Report_Qwen3_5_2B_vs_4B.md`: one-page report and recommendation
- `Bakery_cafe_Qwen3_5_2B_vs_4B.pptx`: presentation
- `feedback_from_interns.md`: feedback I received
- `day5.md`: where I used AI
