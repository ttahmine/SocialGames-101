"""Write processed_data/exp1.csv and exp2.csv (one row per answer) from the authors' OSF data, generate the records
and check them against the source. Standard library only; reads only original_data/.

Study 1: 108 participants, points. Study 2: 117 panel participants, euros; the order of the trust and dictator game
was counterbalanced (order_games 1 = trust game first, 2 = dictator game first); both orders are kept, with the
wording of the Study 2 survey for each order.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
GENDER = {'female', 'male'}


def german(value, unit):
    """'1,5' -> '1,50' (euros, decimal comma as in the instructions); points stay whole numbers."""
    if unit == 'Punkte':
        assert value.isdigit() and int(value) % 5 == 0 and int(value) <= 30, value
        return value
    amount = float(value.replace(',', '.'))
    assert amount * 2 == round(amount * 2) and 0 <= amount <= 3, value
    return f'{amount:.2f}'.replace('.', ',')


def options(unit):
    return ('0 to 30 points in steps of 5' if unit == 'Punkte' else '0,00 to 3,00 euros in steps of 0,50')


def read(name):
    with (ORIGINAL / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def build(exp):
    spec = S.STUDIES[exp]
    unit = spec['unit']
    rows = []
    for line, src in enumerate(read(spec['source']), 1):
        first = exp != 'exp2' or src['order_games'] == '1'
        assert exp != 'exp2' or src['order_games'] in ('1', '2')
        assert src['consent'] == '2' and src['sex'] in GENDER
        person = {'participant_id': f"{spec['prefix']}_{line:03d}", 'session_status': 'complete',
                  'treatment': ('trust_first' if first else 'dictator_first') if exp == 'exp2' else '', 'role': 'trustor',
                  'age': src['age'], 'gender': src['sex'], 'education': src['education']}
        events = [
            dict(stage='should', question_id='should_trust', question=spec['items']['should_trust']),
            dict(stage='want', question_id='want_trust', question=spec['items']['want_trust']),
            dict(game='1' if first else '2', stage='send', response_order='0' if first else '1', question_id='do_trust',
                 question=spec['items']['do_trust']),
        ]
        if exp == 'exp2':
            dictator = dict(game='2' if first else '1', stage='dictator', response_order='1' if first else '0',
                            question_id='dictator_game', question=S.S2_DICTATOR_ITEM, role='dictator')
            events = events + [dictator] if first else [dictator] + events
        for event in events:
            column = event['question_id']
            row = {f: '' for f in S.FIELDS}
            row.update(person)
            row.update(event, response_set=options(unit) if column != 'dictator_game' else options('€'),
                       response=german(src[column], unit))
            assert list(row) == S.FIELDS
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
    for exp in S.STUDIES:
        rows = build(exp)
        write(HERE / 'processed_data' / f'{exp}.csv', rows)
        summary[exp] = {'participants': len({r['participant_id'] for r in rows}),
                        'game_responses': sum(1 for r in rows if r['response_order'] != '')}
    S.generate()
    print(json.dumps(validate(summary), indent=2))


def validate(summary):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    for exp, spec in S.STUDIES.items():
        source = read(spec['source'])
        mine = [r for r in records if r['participant_id'].startswith(spec['prefix'])]
        assert len(mine) == summary[exp]['participants']
        for rec in mine:
            src = source[int(rec['participant_id'].split('_')[1]) - 1]
            expected = [german(src['do_trust'], spec['unit'])]
            if exp == 'exp2':
                dg = german(src['dictator_game'], '€')
                expected = expected + [dg] if src['order_games'] == '1' else [dg] + expected
                assert rec['text'].startswith('Teil 1\n\nIn dieser Aufgabe geht es um eine Austauschsituation')
                assert '\n\nTeil 2\n\nIn dieser Aufgabe geht es erneut' in rec['text']
            assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
            for column in ('should_trust', 'want_trust'):
                assert f"Ihre Antwort: {S.unit_text(german(src[column], spec['unit']), spec['unit'])}." in rec['text']
    return {'status': 'passed', 'experiments': summary, 'records': len(records),
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True, 'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
