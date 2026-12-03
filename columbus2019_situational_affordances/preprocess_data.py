"""Write processed_data/exp1.csv from the authors' OSF data (br8kf, Study 2), generate the records and check them
against the source. Standard library only; reads only original_data/.

data_study2.csv: one row per person who started. The version is the one Decision column that is filled:
Decision_1 stock/high conflict, _1_1 stock/low, _1_2 stock/unframed, _1_3 community/high, _1_4 community/low,
_1_5 community/unframed (Codebook Study 2.xlsx). Q7/Q8: lower and upper bound of the belief. Preferences_k (stock
market) or Preferences_k_1 (community): the transfer if the other person transfers k-1 €. Gender: 1 man, 2 woman,
3 other. Kept: people with the transfer, both belief bounds and all eleven conditional transfers.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
COLUMN = {'Decision_1': 'stock_high', 'Decision_1_1': 'stock_low', 'Decision_1_2': 'stock_unframed',
          'Decision_1_3': 'community_high', 'Decision_1_4': 'community_low', 'Decision_1_5': 'community_unframed'}
GENDER = {'1': 'male', '2': 'female', '3': 'other'}


def read():
    with (HERE / 'original_data' / 'data_study2.csv').open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def preference_columns(treatment):
    suffix = '' if treatment.startswith('stock') else '_1'
    return [f'Preferences_{k}{suffix}' for k in range(1, 12)]


def version(src):
    filled = [c for c in COLUMN if src[c] != 'NA']
    assert len(filled) <= 1
    return filled[0] if filled else None


def kept(src):
    column = version(src)
    return (column is not None and src['Q7'] != 'NA' and src['Q8'] != 'NA'
            and all(src[c] != 'NA' for c in preference_columns(COLUMN[column])))


def build():
    rows = []
    for line, src in enumerate(read(), 1):
        if not kept(src):
            continue
        column = version(src)
        treatment = COLUMN[column]
        person = {'participant_id': f'SA_{line:04d}', 'session_status': 'complete', 'treatment': treatment,
                  'age': src['Age'] if src['Age'].isdigit() else '', 'gender': GENDER.get(src['Gender'], '')}
        row = {f: '' for f in S.FIELDS}
        row.update(person, role='player', game='1', stage='transfer', response_order='0', question_id=column,
                   question=S.DECISION[treatment], response_set='0 to 10 €', response=src[column])
        rows.append(row)
        belief = {f: '' for f in S.FIELDS}
        belief.update(person, stage='belief', question_id='Q7_Q8', question=S.BELIEF, response_set='0 to 10 €',
                      response=f"bound_1={src['Q7']}; bound_2={src['Q8']}")
        rows.append(belief)
        for k, (label, column_k) in enumerate(zip(S.PREFERENCE_LABELS, preference_columns(treatment)), 1):
            row = {f: '' for f in S.FIELDS}
            row.update(person, role='player', game='2', stage='conditional', round=str(k), response_order=str(k),
                       question_id=column_k, question=label + ':', response_set='0 to 10 €', response=src[column_k])
            rows.append(row)
    return rows


def write(path, rows):
    fields = [f for f in S.FIELDS if any(r[f] for r in rows)]
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    (HERE / 'processed_data').mkdir(exist_ok=True)
    rows = build()
    write(HERE / 'processed_data' / 'exp1.csv', rows)
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    source = read()
    counts = {}
    for rec in records:
        src = source[int(rec['participant_id'].split('_')[1]) - 1]
        column = version(src)
        # The transfer, the belief interval (two marked guesses), then the eleven conditional transfers.
        expected = [src[column], src['Q7'], src['Q8']] + [src[c] for c in preference_columns(COLUMN[column])]
        assert [m.get('guess', False) for m in rec['event_meta']] == [False, True, True] + [False] * 11
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
        counts[COLUMN[column]] = counts.get(COLUMN[column], 0) + 1
    print(json.dumps({'status': 'passed', 'participants': len(records), 'per_version': counts,
                      'decisions': sum(1 for r in rows if r['response_order']),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
