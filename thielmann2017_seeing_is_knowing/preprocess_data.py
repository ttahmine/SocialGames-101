"""Write processed_data/exp1.csv and exp2.csv from the authors' OSF data (m35b8), generate the records and check them
against the source. Standard library only; reads only original_data/.

The data files have one row per informant, so a participant appears once per informant; the game columns repeat. The
first row of each participant is used. dg = dictator allocation (Study 1: whole euros of 10; Study 2: euros of 5,00
with a decimal comma). Study 2: order 1 = dictator game first, 2 = quiz first; quiz = reported number solved.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
SPEC = {'exp1': ('data_study1.csv', 'SK1', S.S1_QUESTION, '0 to 10 €'),
        'exp2': ('data_study2.csv', 'SK2', S.S2_QUESTION, '0,00 to 5,00 €')}


def read(name):
    with (HERE / 'original_data' / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def amount(value, exp):
    if exp == 'exp1':
        assert value.isdigit() and int(value) <= 10, value
        return value
    euros = float(value.replace(',', '.'))
    assert 0 <= euros <= 5 and euros * 2 == round(euros * 2), value
    return f'{euros:.2f}'.replace('.', ',')


def build(exp):
    source, prefix, question, options = SPEC[exp]
    rows, seen = [], {}
    for line, src in enumerate(read(source), 1):
        if src['id'] in seen:
            first = seen[src['id']]
            assert all(first[c] == src[c] for c in ('dg', 'order', 'quiz') if c in src)
            continue
        seen[src['id']] = src
        treatment = '' if exp == 'exp1' else {'1': 'dictator_first', '2': 'quiz_first'}[src['order']]
        person = {'participant_id': f'{prefix}_{line:03d}', 'session_status': 'complete', 'treatment': treatment}
        row = {f: '' for f in S.FIELDS}
        row.update(person, role='dictator', game='1', stage='dictator', response_order='0', question_id='dg',
                   question=question, response_set=options, response=amount(src['dg'], exp))
        quiz = None
        if exp == 'exp2':
            assert src['quiz'].isdigit() and int(src['quiz']) <= 15
            quiz = {f: '' for f in S.FIELDS}
            quiz.update(person, stage='quiz', question_id='quiz', question=S.QUIZ_QUESTION,
                        response_set='0 to 15', response=src['quiz'])
        rows += [quiz, row] if treatment == 'quiz_first' else [row] + ([quiz] if quiz else [])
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
    summary = {}
    for exp in SPEC:
        rows = build(exp)
        write(HERE / 'processed_data' / f'{exp}.csv', rows)
        summary[exp] = {'participants': len({r['participant_id'] for r in rows}),
                        'decisions': sum(1 for r in rows if r['response_order'])}
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    for exp, (source, prefix, _, _) in SPEC.items():
        data = read(source)
        mine = [r for r in records if r['participant_id'].startswith(prefix + '_')]
        assert len(mine) == summary[exp]['participants']
        for rec in mine:
            src = data[int(rec['participant_id'].split('_')[1]) - 1]
            assert S.shared.MARK.findall(rec['text']) == [amount(src['dg'], exp)], rec['participant_id']
    print(json.dumps({'status': 'passed', 'experiments': summary, 'records': len(records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
