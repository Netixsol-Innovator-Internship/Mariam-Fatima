"""Clean the Customer Support on Twitter data (twcs.csv)."""
import html
import re
import pandas as pd

COLUMNS = ['tweet_id', 'author_id', 'inbound', 'created_at', 'text',
           'response_tweet_id', 'in_response_to_tweet_id']
DATE_FORMAT = '%a %b %d %H:%M:%S %z %Y'   # Tue Oct 31 22:10:47 +0000 2017

EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
URL = re.compile(r'(?:https?://|www\.)\S+')
MENTION = re.compile(r'(?<!\w)@\d+')                     # anonymised customer handles
NUMBER = re.compile(r'(?<![\w@])\+?\(?\d[\d ().-]{7,}\d(?!\w)')
ISO_DAY = re.compile(r'\d{4}-\d{2}-\d{2}')


def _mask_number(match):
    # Digits inside a date do not count, so "2017-10-31 22:10" stays.
    digits = sum(c.isdigit() for c in ISO_DAY.sub('', match.group()))
    if digits < 10:            # dates, prices, short references stay
        return match.group()
    return '[PHONE]' if digits <= 12 or match.group().startswith('+') else '[NUMBER]'


def _mask_contacts(value):
    value = html.unescape(value)          # &amp; -> &
    value = EMAIL.sub('[EMAIL]', value)
    value = URL.sub('[URL]', value)       # my own rule (Task 7)
    return MENTION.sub('@user', value)


def clean_text(value):
    value = NUMBER.sub(_mask_number, _mask_contacts(value))
    return ' '.join(value.split())        # collapse spaces and line breaks


def has_phone(value):
    """True if clean_text would put [PHONE] in this message."""
    return any(_mask_number(m) == '[PHONE]'
               for m in NUMBER.finditer(_mask_contacts(value)))


def parse_dates(series):
    return pd.to_datetime(series, format=DATE_FORMAT, errors='coerce', utc=True)


def pseudonymise_authors(authors):
    """Replace numeric customer IDs with C1, C2...; company names stay."""
    is_customer = authors.str.fullmatch(r'\d+').fillna(False).astype(bool)
    labels = {a: f'C{n}' for n, a in enumerate(authors[is_customer].unique(), 1)}
    return authors.mask(is_customer, authors.map(labels))


def clean(frame):
    """Return (clean_frame, report). Expects every column read as text."""
    missing = [c for c in COLUMNS if c not in frame.columns]
    if missing:
        raise ValueError(f'Missing columns: {missing}')
    df = frame[COLUMNS].copy()
    for col in COLUMNS:
        df[col] = df[col].astype('string').str.strip()
    report = {'rows_in': len(df)}

    def keep(mask, name):
        nonlocal df
        report[name] = int((~mask).sum())
        df = df[mask].copy()

    keep(df['tweet_id'].fillna('') != '', 'removed_missing_id')

    # Same ID: identical text is a duplicate, different text is a conflict.
    # The first row is kept in both cases.
    df['text'] = df['text'].fillna('')
    repeated = df['tweet_id'].duplicated()
    first_text = df[~repeated].set_index('tweet_id')['text']
    conflict = repeated & (df['text'] != df['tweet_id'].map(first_text))
    keep(~(repeated & ~conflict), 'removed_duplicate_id')
    keep(~conflict[df.index], 'removed_conflicting_id')

    df['text'] = df['text'].map(clean_text)
    keep(df['text'] != '', 'removed_blank_text')

    dates = parse_dates(df['created_at'])
    df['created_at'] = dates.dt.strftime('%Y-%m-%dT%H:%M:%SZ')
    keep(dates.notna(), 'removed_bad_date')

    df['inbound'] = df['inbound'].str.lower().map({'true': True, 'false': False})
    keep(df['inbound'].notna(), 'removed_bad_inbound')

    df['author_id'] = pseudonymise_authors(df['author_id'])

    report['rows_out'] = len(df)
    return df.reset_index(drop=True), report


def conversation_ids(df):
    """Give tweets that are linked by replies the same conversation ID."""
    parent = {t: t for t in df['tweet_id']}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for tweet, reply_to, responses in zip(df['tweet_id'],
                                          df['in_response_to_tweet_id'].fillna(''),
                                          df['response_tweet_id'].fillna('')):
        for other in [reply_to, *responses.split(',')]:
            if other in parent:
                parent[find(other)] = find(tweet)
    return pd.Series([find(t) for t in df['tweet_id']], index=df.index)


def sample_conversations(df, max_rows=2000, seed=42):
    """Pick random whole conversations, up to max_rows rows."""
    conversation = conversation_ids(df)
    sizes = conversation.value_counts(sort=False).sample(frac=1, random_state=seed)
    chosen = sizes[sizes.cumsum() <= max_rows].index
    return df[conversation.isin(chosen)]


def count_faults(raw):
    """Count each fault in the raw data. Returns a table."""
    text = raw['text'].fillna('')
    has = lambda pattern: int(text.str.contains(pattern, regex=True).sum())
    ids = raw['tweet_id'].fillna('').str.strip()
    rows = pd.DataFrame({'id': ids, 'text': text.str.strip()})[ids != '']
    repeated = rows['id'].duplicated()
    first_text = rows[~repeated].set_index('id')['text']
    conflict = repeated & (rows['text'] != rows['id'].map(first_text))
    readable = parse_dates(raw['created_at']).notna()

    return pd.DataFrame([
        ('Missing tweet ID', int((ids == '').sum()), 'remove row'),
        ('Duplicate tweet ID, same text', int((repeated & ~conflict).sum()), 'keep first'),
        ('Duplicate tweet ID, different text', int(conflict.sum()), 'keep first, report'),
        ('Blank text', int((text.str.strip() == '').sum()), 'remove row'),
        ('Unreadable date', int((~readable).sum()), 'remove row'),
        ('Date not in ISO format', int(readable.sum()), 'convert to ISO UTC'),
        ('Line breaks or repeated spaces', has(r'\n|\s{2,}'), 'collapse to one space'),
        ('HTML codes such as &amp;', has(r'&(?:amp|lt|gt|quot|#\d+);'), 'decode'),
        ('Email addresses', has(EMAIL.pattern), 'mask [EMAIL]'),
        ('Phone-like numbers', int(text.map(has_phone).sum()), 'mask [PHONE]'),
        ('Links', has(URL.pattern), 'mask [URL]'),
        ('Numeric user mentions', has(MENTION.pattern), 'replace with @user'),
        ('Numeric customer author IDs',
         int(raw['author_id'].fillna('').str.strip().str.fullmatch(r'\d+').sum()),
         'replace with C1, C2...'),
        ('No reply ID (normal for some tweets)',
         int(raw['in_response_to_tweet_id'].isna().sum()), 'keep'),
    ], columns=['Fault', 'Rows', 'Treatment'])


def load(path):
    # dtype=str stops pandas turning reply IDs into decimals such as 3.0
    return pd.read_csv(path, dtype=str)
