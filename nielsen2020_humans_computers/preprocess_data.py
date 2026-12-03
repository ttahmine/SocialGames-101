"""Write processed_data/exp1.csv to exp3.csv (one row per decision) from the authors' OSF data (hav5c), generate the
records and check them against the source. Standard library only; reads only original_data/.

Each file has one row per person who started; response_type marks who completed (Study 1: 468, Study 2: 313,
Study 3: 313). Only completed participants are kept. hum = the amount in the game with a real person, com = with a
computer; order = hum_first or com_first.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
GENDER = {'Female': 'female', 'Male': 'male'}


def read(name):
    with (HERE / 'original_data' / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def build(exp):
    spec = S.STUDIES[exp]
    rows, dropped = [], 0
    for line, src in enumerate(read(spec['source']), 1):
        if src['response_type'] != 'completed':
            dropped += 1
            continue
        assert src['order'] in ('hum_first', 'com_first')
        person = {'participant_id': f"{spec['prefix']}_{line:03d}", 'session_status': 'complete',
                  'treatment': src['order'], 'role': spec['role'],
                  'age': src['age'] if src['age'].isdigit() else '', 'gender': GENDER.get(src['gender'], '')}
        stages = ['human', 'computer'] if src['order'] == 'hum_first' else ['computer', 'human']
        for k, stage in enumerate(stages):
            column = 'hum' if stage == 'human' else 'com'
            value = src[column]
            assert value.isdigit() and int(value) <= spec['max'], (exp, line, value)
            row = {f: '' for f in S.FIELDS}
            row.update(person, game=str(k + 1), stage=stage, response_order=str(k), question_id=column,
                       question=spec['question'], response_set=f"0 to {spec['max']} MU", response=value)
            rows.append(row)
    return rows, dropped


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
    summary = {}
    for exp in S.STUDIES:
        rows, dropped = build(exp)
        write(HERE / 'processed_data' / f'{exp}.csv', rows)
        summary[exp] = {'participants': len(rows) // 2, 'decisions': len(rows), 'not_completed': dropped}
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    for exp, spec in S.STUDIES.items():
        source = read(spec['source'])
        mine = [r for r in records if r['participant_id'].startswith(spec['prefix'] + '_')]
        assert len(mine) == summary[exp]['participants']
        for rec in mine:
            src = source[int(rec['participant_id'].split('_')[1]) - 1]
            order = ['hum', 'com'] if src['order'] == 'hum_first' else ['com', 'hum']
            assert S.shared.MARK.findall(rec['text']) == [src[c] for c in order], rec['participant_id']
    print(json.dumps({'status': 'passed', 'experiments': summary, 'records': len(records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
