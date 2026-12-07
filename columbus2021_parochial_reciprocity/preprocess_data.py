"""Write processed_data/exp1.csv from the authors' OSF data (f74be, Study 1), generate the records and check them
against the source. Standard library only; reads only original_data/.

Data Clean.csv has one row per part-2 attempt, joined to the person's part-1 answers. Kept: participants who said
Democrat (AFFILIATION = 1), finished part 2 and answered all twelve SVO items and both allocations. A few
PROLIFIC_PIDs (recoded numbers) appear more than once (restarts); the first complete attempt in file order is kept
(the time stamps were removed from the copy here).
SVO_<DEM|REP>_<k>_1: position 1-9 of the chosen allocation. DECISION_IMP_1..3 / DECISION_NOTIMP_1..3: tokens to the
green, orange and purple pool. BELIEFS_OTHER_1..3 / BELIEFS_OWN_1..3: believed average allocations.
display_order.csv (made by make_display_order.py from the file Simon Columbus sent): for each row of Data Clean.csv,
the order Qualtrics showed the two SVO blocks (FL_9_DO), the items in each (SVO_DEM_DO, SVO_REP_DO), the two beliefs
(BELIEFS_DO) and the two allocations (IPD-MD_DO). The records follow this order.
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


def orders():
    with (HERE / 'original_data' / 'display_order.csv').open(encoding='utf-8', newline='') as stream:
        return {int(r['row']): r for r in csv.DictReader(stream)}


def shown(order):
    """The SVO items, beliefs and allocations in the order this person saw them."""
    svo = [tag for block in order['FL_9_DO'].split('|') for tag in order[f'{block}_DO'].split('|')[1:]]
    return svo, order['BELIEFS_DO'].split('|'), order['IPD-MD_DO'].split('|')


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
    seen = orders()
    for line, src in kept():
        person = {'participant_id': f'PR_{line:04d}', 'session_status': 'complete', 'political_party': 'Democrat'}
        svo, beliefs, decisions = shown(seen[line])
        assert sorted(svo) == sorted(SVO) and len(beliefs) == len(decisions) == 2, line
        order = 0
        for k, tag in enumerate(svo):
            options = S.SVO_OPTIONS[tag]
            row = {f: '' for f in S.FIELDS}
            row.update(person, role='allocator', game='1', stage='svo', round=str(k % 6 + 1), response_order=str(order),
                       partner_type='Democrat' if 'DEM' in tag else 'Republican', question_id=tag,
                       question=S.SVO_QUESTION[tag.split('_')[1]], response_set=' | '.join(options),
                       response=options[int(src[f'{tag}_1']) - 1])
            rows.append(row)
            order += 1
        for tag in beliefs:
            row = {f: '' for f in S.FIELDS}
            row.update(person, stage='belief_other' if tag.endswith('OTHER') else 'belief_own', question_id=tag,
                       question=S.DECISION[tag], response_set='0 to 100 tokens per pool, sum 100',
                       response=pools(src, tag))
            rows.append(row)
        for tag in decisions:
            row = {f: '' for f in S.FIELDS}
            row.update(person, role='group member', game='2', stage='allocation',
                       round='1' if tag == 'DECISION_IMP' else '2',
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
    source, seen = read(), orders()
    for rec in records:
        line = int(rec['participant_id'].split('_')[1])
        src = source[line - 1]
        svo, beliefs, decisions = shown(seen[line])
        expected = [S.SVO_OPTIONS[t][int(src[f'{t}_1']) - 1] for t in svo]
        # The two beliefs (marked guesses), then the two allocations, each in the order shown.
        expected += [src[f'{t}_{k}'] for t in beliefs + decisions for k in (1, 2, 3)]
        assert [m.get('guess', False) for m in rec['event_meta']] == [False] * 12 + [True] * 6 + [False] * 6
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
    print(json.dumps({'status': 'passed', 'participants': len(records),
                      'decisions': sum(1 for r in rows if r['response_order']),
                      'marked_responses': sum(len(r['event_meta']) for r in records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
