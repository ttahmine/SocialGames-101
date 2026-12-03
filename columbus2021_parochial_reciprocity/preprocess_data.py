"""Write processed_data/exp1.csv from the authors' OSF data (f74be, Study 1), generate the records and check them
against the source. Standard library only; reads only original_data/.

Data Clean.csv has one row per part-2 attempt, joined to the person's part-1 answers. Kept: participants who said
Democrat (AFFILIATION = 1), finished part 2 and answered all twelve SVO items and both allocations. A few
PROLIFIC_PIDs (recoded numbers) appear more than once (restarts); the first complete attempt in file order is kept
(the time stamps were removed from the copy here).
SVO_<DEM|REP>_<k>_1: position 1-9 of the chosen allocation. DECISION_IMP_1..3 / DECISION_NOTIMP_1..3: tokens to the
green, orange and purple pool. BELIEFS_OTHER_1..3 / BELIEFS_OWN_1..3: believed average allocations.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
SVO = [f'SVO_{g}_{i}' for g in ('DEM', 'REP') for i in range(1, 7)]
SLIDERS = ['BELIEFS_OTHER', 'BELIEFS_OWN', 'DECISION_IMP', 'DECISION_NOTIMP']


def read():
    with (HERE / 'original_data' / 'Data Clean.csv').open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def complete(src):
    needed = [f'{t}_1' for t in SVO] + [f'{t}_{k}' for t in SLIDERS for k in (1, 2, 3)]
    return src['AFFILIATION'] == '1' and src['FinishedGame'] == '1' and all(src[c] != 'NA' for c in needed)


def pools(src, tag):
    return '; '.join(f'account_{k}={src[f"{tag}_{k}"]}' for k in (1, 2, 3))


def kept():
    first = {}
    for line, src in enumerate(read(), 1):
        if complete(src):
            pid = src['PROLIFIC_PID']
            first.setdefault(pid, (line, src))
    return sorted(first.values(), key=lambda pair: pair[0])


def build():
    rows = []
    for line, src in kept():
        person = {'participant_id': f'PR_{line:04d}', 'session_status': 'complete', 'political_party': 'Democrat'}
        order = 0
        for k, tag in enumerate(SVO, 1):
            options = S.SVO_OPTIONS[tag]
            row = {f: '' for f in S.FIELDS}
            row.update(person, role='allocator', game='1', stage='svo', round=str(k), response_order=str(order),
                       partner_type='Democrat' if 'DEM' in tag else 'Republican', question_id=tag,
                       question=S.SVO_QUESTION[tag.split('_')[1]], response_set=' | '.join(options),
                       response=options[int(src[f'{tag}_1']) - 1])
            rows.append(row)
            order += 1
        for tag in ('BELIEFS_OTHER', 'BELIEFS_OWN'):
            row = {f: '' for f in S.FIELDS}
            row.update(person, stage='belief_other' if tag.endswith('OTHER') else 'belief_own', question_id=tag,
                       question=S.DECISION[tag], response_set='0 to 100 tokens per pool, sum 100',
                       response=pools(src, tag))
            rows.append(row)
        for k, tag in enumerate(('DECISION_IMP', 'DECISION_NOTIMP'), 1):
            row = {f: '' for f in S.FIELDS}
            row.update(person, role='group member', game='2', stage='allocation', round=str(k),
                       response_order=str(order), partner_type='Republican', question_id=tag,
                       question=S.DECISION[tag], response_set='0 to 100 tokens per pool, sum 100',
                       response=pools(src, tag))
            rows.append(row)
            order += 1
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
    for rec in records:
        src = source[int(rec['participant_id'].split('_')[1]) - 1]
        expected = [S.SVO_OPTIONS[t][int(src[f'{t}_1']) - 1] for t in SVO]
        # The two beliefs (marked guesses, other group first), then the two allocations.
        expected += [src[f'{t}_{k}'] for t in ('BELIEFS_OTHER', 'BELIEFS_OWN', 'DECISION_IMP', 'DECISION_NOTIMP')
                     for k in (1, 2, 3)]
        assert [m.get('guess', False) for m in rec['event_meta']] == [False] * 12 + [True] * 6 + [False] * 6
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
    print(json.dumps({'status': 'passed', 'participants': len(records),
                      'decisions': sum(1 for r in rows if r['response_order']),
                      'marked_responses': sum(len(r['event_meta']) for r in records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
