"""Write processed_data/exp1.csv from the authors' final data (OSF h7p5t), generate the records and check them.
Standard library only; reads only original_data/.

condition 1 = randomized response (left out: the answer does not reveal the decision), 2 = direct question,
hypothetical, 3 = direct question, incentivized. trust_dq: 1 = keep (distrust), 2 = pass on (trust).
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'original_data' / 'data_trust-game_DQ_RRT_final.csv'
CONDITION = {'2': 'hypothetical', '3': 'incentivized'}
CHOICE = {'1': 'behalten', '2': 'weitergeben'}
GENDER = {'f': 'female', 'm': 'male'}


def read():
    with SOURCE.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def build():
    rows, rrt = [], 0
    for line, src in enumerate(read(), 1):
        if src['condition'] == '1':
            rrt += 1
            continue
        assert src['consent'] == '1' and src['trust_dq'] in CHOICE
        assert src['Response'] == {'1': '0', '2': '1'}[src['trust_dq']]
        row = {f: '' for f in S.FIELDS}
        row.update(participant_id=f'TA_{line:04d}', session_status='complete', treatment=CONDITION[src['condition']],
                   role='trustor', game='1', stage='trust', response_order='0', question_id='trust_dq',
                   question=S.QUESTION, response_set='behalten | weitergeben', response=CHOICE[src['trust_dq']],
                   age=src['age'], gender=GENDER[src['sex.f']],
                   education='' if src['education.f'] == 'NA' else src['education.f'])
        rows.append(row)
    return rows, rrt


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
    rows, rrt = build()
    write(HERE / 'processed_data' / 'exp1.csv', rows)
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    source = read()
    for rec in records:
        src = source[int(rec['participant_id'].split('_')[1]) - 1]
        assert S.shared.MARK.findall(rec['text']) == [CHOICE[src['trust_dq']]]
    counts = {}
    for r in rows:
        counts[r['treatment']] = counts.get(r['treatment'], 0) + 1
    print(json.dumps({'status': 'passed', 'records': len(records), 'per_condition': counts,
                      'left_out_randomized_response': rrt, 'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
