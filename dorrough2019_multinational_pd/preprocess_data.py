"""Verify the source files, write processed_data/exp1.csv (USA), exp2.csv (Australia) and exp3.csv (Austria), one
row per recorded response, generate the records and check them against the sources.
Standard library only; reads only original_data/ in this study folder.

ORDER ASSUMED: the decision with a randomly chosen person first, then the six countries in the order of each
print version (see generate_prompts.py).
"""
import csv
import hashlib
import json
import re
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SHA256 = {'subsample1_clean.csv': 'f61e69089514b8b471673db0aa7488b65f7a0ebe110e6c559becf8cd7d18d0f0',
          'subsample2_clean.csv': '2fcbc26a235bd9babe401178b939428fdb12ccd29ed46ee840f1295494de075a',
          'questionnaires/australia.txt': 'cf89f1a6b46edba49c6f431dec49fbb519536bca9fdd2b0a79bbd7c53f1f78d4',
          'questionnaires/austria.txt': '16b659c46b9905bec998faae49e888006d6ddb5076ff834a54ca8d8b5f956fc9',
          'questionnaires/usa.txt': '075358ebdddc6184c79a510e9baa983100629a2509b612458a0594e1110039a2'}
GENDER = {'1': 'male', '2': 'female'}   # Gender_revision.do: male = 1 if sex == 1; the surveys list male first
COUNTRIES = {'exp1.csv': 'USA', 'exp2.csv': 'Australia', 'exp3.csv': 'Austria'}
PREFIX = {'USA': 'MPUS', 'Australia': 'MPAU', 'Austria': 'MPAT'}


def read(name):
    with (ORIGINAL / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def build_rows(country):
    s = S.SURVEYS[country]
    screens, order = S.partner_screens(country)
    code_of = {name: code for code, name in S.CODES.items()}
    by_participant = {}
    for record in read(s['data']):
        if record['givefrom'] == str(s['code']):
            by_participant.setdefault(int(record['participant']), {})[S.CODES[int(record['giveto'])]] = record
    rows = []
    for number, decisions in sorted(by_participant.items()):
        assert sorted(decisions) == sorted(order), (country, number)
        first = next(iter(decisions.values()))
        person = {'participant_id': f'{PREFIX[country]}_{number:04d}', 'participant_type': f'type_1={country}',
                  'session_status': 'complete', 'role': 'A', 'age': first['age'], 'gender': GENDER[first['sex']]}
        events = []
        for position, partner in enumerate(order):
            r = decisions[partner]
            transfer, belief = int(r['transfer']), int(r['expectation'])
            assert transfer in range(0, 101, 10) and belief in range(0, 101, 10)
            _, question, expectation = screens[partner]
            game = str(code_of[partner])
            events.append(dict(game=game, stage='transfer', response_order=str(position),
                               partner_type=f'type_1={partner}', question_id=f'transfer{game}', question=question,
                               response_set=f"0-100 {s['unit']} in steps of 10", response=str(transfer)))
            events.append(dict(game=game, stage='expectation', partner_type=f'type_1={partner}',
                               question_id=f'expectation{game}', question=expectation,
                               response_set=f"0-100 {s['unit']} in steps of 10", response=str(belief)))
        for event in events:
            row = {f: '' for f in S.FIELDS}
            row.update(person)
            row.update(event)
            assert list(row) == S.FIELDS
            rows.append(row)
    return rows


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    for name, digest in SHA256.items():
        assert hashlib.sha256((ORIGINAL / name).read_bytes()).hexdigest() == digest, name
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    total = 0
    for filename, country in COUNTRIES.items():
        rows = build_rows(country)
        with (out / filename).open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=S.FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        total += len(rows)
    records = S.generate()
    print(f'Verified the source files; wrote {total} rows and {len(records)} records.')
    print(json.dumps(validate(), indent=2))


def validate():
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    result = {'status': 'passed'}
    rows_by_pid = {}
    for filename in COUNTRIES:
        with (HERE / 'processed_data' / filename).open(encoding='utf-8', newline='') as stream:
            for row in csv.DictReader(stream):
                rows_by_pid.setdefault(row['participant_id'], []).append(row)
    for filename, country in COUNTRIES.items():
        mine = [r for r in records if r['experiment'] == S.EXPERIMENTS[filename]]
        assert len(mine) == 200, (country, len(mine))
        for rec in mine:
            # Seven transfers, each followed by the expected transfer from the same partner (a marked guess).
            assert [m.get('guess', False) for m in rec['event_meta']] == [False, True] * 7
            rows = rows_by_pid[rec['participant_id']]
            expected = []
            for m in rec['event_meta'][::2]:
                for stage in ('transfer', 'expectation'):
                    (row,) = [r for r in rows if r['stage'] == stage and r['game'] == str(m['game'])]
                    expected.append(row['response'])
            assert re.findall(r'<<([^<>]*)>>', rec['text']) == expected
            assert rec['metadata']['language'] == S.SURVEYS[country]['language']
            assert all(p in rec['text'] for p in S.instructions(country))
        result[country] = {'participants': len(mine), 'language': S.SURVEYS[country]['language']}
    result.update(archive_reproduces_byte_identical=True, jsonl_sha256=hashlib.sha256(payload).hexdigest())
    return result


if __name__ == '__main__':
    preprocess()
