"""Write processed_data/exp1.csv from the authors' OSF data (5d642, Study 2), generate the records and check them
against the source. Standard library only; reads only original_data/.

One row per participant who started; kept: FinishedGame = 1 and none of the authors' exclusion flags
(failed_attention, failed_time, failed_sd). DECISION_1..3: tokens to the green, orange and purple pool.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent


def read():
    with (HERE / 'original_data' / 'Data Study 2 Clean.csv').open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def kept(src):
    return src['FinishedGame'] == '1' and all(src[f] == '0' for f in ('failed_attention', 'failed_time', 'failed_sd'))


def build():
    rows = []
    for line, src in enumerate(read(), 1):
        if not kept(src):
            continue
        row = {f: '' for f in S.FIELDS}
        row.update(participant_id=f'OH_{line:03d}', session_status='complete', role='group member', game='1',
                   stage='allocation', response_order='0', question_id='DECISION', question=S.DECISION,
                   response_set='0 to 100 tokens per pool, sum 100',
                   response='; '.join(f'account_{k}={src[f"DECISION_{k}"]}' for k in (1, 2, 3)))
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
    for rec in records:
        src = source[int(rec['participant_id'].split('_')[1]) - 1]
        assert S.shared.MARK.findall(rec['text']) == [src[f'DECISION_{k}'] for k in (1, 2, 3)]
    print(json.dumps({'status': 'passed', 'participants': len(records), 'left_out': len(source) - len(records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
