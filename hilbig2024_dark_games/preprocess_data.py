"""Write processed_data/exp1.csv to exp8.csv (one row per person) from the authors' OSF data (5vjws), generate the
records and check them against the source. Standard library only; reads only original_data/.

Each file is one study: one row per participant, GAME = 1 for the prosocial option and 0 for the other.
sex: 0 = female, 1 = male, 2 = other. country: ISO 3166-1 alpha-2 code of residence.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
GENDER = {'0': 'female', '1': 'male', '2': 'other'}


def read(name):
    with (HERE / 'original_data' / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def choice(spec, code):
    other = next(o for o in spec['options'] if o != spec['prosocial'])
    return {'1': spec['prosocial'], '0': other}[code]


def build(exp):
    spec = S.GAMES[exp]
    rows = []
    for line, src in enumerate(read(spec['source']), 1):
        assert src['dLang'] == 'de' and src['lang'] in ('0', '1', '2')
        row = {f: '' for f in S.FIELDS}
        row.update(participant_id=f"{S.PREFIX[exp]}_{line:04d}", session_status='complete', role=spec['role'],
                   game='1', stage='choice', response_order='0', question_id='GAME',
                   question=S.question_text(spec), response_set=' | '.join(spec['options']),
                   response=choice(spec, src['GAME']), age=src['age'] if src['age'].isdigit() else '',
                   gender=GENDER.get(src['sex'], ''), country_of_residence='' if src['country'] == 'NA' else
                   src['country'])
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
    summary = {}
    for exp, spec in S.GAMES.items():
        rows = build(exp)
        write(HERE / 'processed_data' / f'{exp}.csv', rows)
        summary[exp] = {'study': spec['study'], 'game': spec['name'], 'participants': len(rows),
                        'prosocial': sum(1 for r in rows if r['response'] == spec['prosocial'])}
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    for exp, spec in S.GAMES.items():
        source = read(spec['source'])
        mine = [r for r in records if r['participant_id'].startswith(S.PREFIX[exp] + '_')]
        assert len(mine) == len(source)
        for rec in mine:
            src = source[int(rec['participant_id'].split('_')[1]) - 1]
            assert S.shared.MARK.findall(rec['text']) == [S.second_person(choice(spec, src['GAME']))], rec['participant_id']
    print(json.dumps({'status': 'passed', 'experiments': summary, 'records': len(records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
