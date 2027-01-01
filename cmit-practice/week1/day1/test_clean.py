import pandas as pd
import pytest
from clean import clean, clean_text, count_faults, parse_dates, sample_conversations

GOOD_DATE = 'Tue Oct 31 22:10:47 +0000 2017'


def frame(*changes):
    base = dict(tweet_id='1', author_id='115712', inbound='True', created_at=GOOD_DATE,
                text='hello', response_tweet_id=None, in_response_to_tweet_id='3')
    return pd.DataFrame([{**base, **c} for c in (changes or [{}])])


def test_date_day_and_month():
    result = parse_dates(pd.Series([GOOD_DATE]))[0]
    assert (result.year, result.month, result.day) == (2017, 10, 31)


def test_output_date_is_iso():
    assert clean(frame())[0].loc[0, 'created_at'] == '2017-10-31T22:10:47Z'


def test_duplicates_removed():
    out, report = clean(frame({}, {}))
    assert len(out) == 1 and report['removed_duplicate_id'] == 1


def test_blank_text_and_bad_date_removed():
    out, _ = clean(frame({'text': '   '}, {'tweet_id': '2', 'created_at': 'bad'}))
    assert out.empty


def test_bad_inbound_removed():
    assert clean(frame({'inbound': 'maybe'}))[0].empty


def test_reply_id_stays_whole():
    assert clean(frame())[0].loc[0, 'in_response_to_tweet_id'] == '3'


def test_email_and_phone_masked():
    assert clean_text('me@example.com or +1 (555) 123-4567') == '[EMAIL] or [PHONE]'


def test_dates_are_not_masked_as_phones():
    assert clean_text('ordered 2017-10-31') == 'ordered 2017-10-31'


def test_url_and_mention_masked():
    assert clean_text('@115712 see https://t.co/abc123 &amp;  wait') == '@user see [URL] & wait'


def test_missing_column_rejected():
    with pytest.raises(ValueError):
        clean(frame().drop(columns='text'))


def test_conflicting_id_counted_separately():
    out, report = clean(frame({}, {}, {'text': 'different'}))
    assert len(out) == 1
    assert report['removed_duplicate_id'] == 1
    assert report['removed_conflicting_id'] == 1


def test_customer_ids_replaced_company_names_kept():
    out, _ = clean(frame({}, {'tweet_id': '2', 'author_id': 'AppleSupport'},
                         {'tweet_id': '3'}, {'tweet_id': '4', 'author_id': '999'}))
    assert list(out['author_id']) == ['C1', 'AppleSupport', 'C1', 'C2']


def test_ten_digit_order_number_is_masked_known_limit():
    # Documents a limit: a pattern cannot tell an order number from a phone number.
    assert clean_text('order 1234567890') == 'order [PHONE]'


def test_date_followed_by_time_is_kept():
    assert clean_text('ordered 2017-10-31 22:10') == 'ordered 2017-10-31 22:10'


def test_sample_keeps_whole_conversations():
    rows = [{'tweet_id': str(i), 'in_response_to_tweet_id': str(i - 1) if i % 3 != 1 else None}
            for i in range(1, 31)]
    out, _ = clean(frame(*rows))
    sample = sample_conversations(out, max_rows=10)
    assert len(sample) == 9
    ids = set(sample['tweet_id'])
    assert set(sample['in_response_to_tweet_id'].dropna()) <= ids


def test_phone_count():
    table = count_faults(frame({'text': 'call 555-123-4567'}, {'tweet_id': '2'}))
    assert table.set_index('Fault').loc['Phone-like numbers', 'Rows'] == 1
