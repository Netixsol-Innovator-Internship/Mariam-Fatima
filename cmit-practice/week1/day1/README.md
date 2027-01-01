# cmit-practice

Day 1: cleaning the Kaggle "Customer Support on Twitter" data.

## Run the tests

    pip install -r requirements.txt
    python -m pytest -v

## Files

- `clean.py`, `test_clean.py`: cleaning script and tests
- `day1.ipynb`: full run on Google Colab (setup, GPU check, audit, cleaning)
- `clean.csv`: small cleaned sample of whole conversations
- `date_bug_evidence.txt`: tests failing and passing (Task 6)
- `day1.md`, `recovery-log.md`: notes
- `screenshots/`: setup check and Colab GPU

## Known limits

- Any 10-digit number can be masked as `[PHONE]`, including order numbers.
- Names and street addresses are not masked.

Data source: https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter
