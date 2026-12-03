"""Verify the source file, write processed_data/exp1.csv (Study 2: 422 participants from Germany and Serbia), one
row per recorded response, generate the records and check them against the source.
Standard library only; reads only original_data/ in this study folder.

ORDER ASSUMED: the eight dictator games are numbered in the order of the partner groups 1-8 (see
generate_prompts.py).
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SHA256 = {'Prosociality_Study_2.csv': '1087a34b35536809b71bc2aa32ef89937b1e4574eefa88b1c495b8f6a9894284'}
COUNTRY = {'1': 'Germany', '0': 'Serbia'}           # codebook: German 1 = German, 0 = Serbian
GENDER = {'1': 'male', '2': 'female', '3': 'non-binary'}
OPINION = {'1': 'pro', '2': 'contra'}               # opinion_weap / opinion_sanc: 1 support, 2 oppose


def build_rows(source):
    by_participant = {}
    for record in source:
        by_participant.setdefault(int(record['participant']), []).append(record)
    rows = []
    for number, records in sorted(by_participant.items()):
        assert [r['group'] for r in records] == [str(g) for g in S.GROUPS], number
        first = records[0]
        country = COUNTRY[first['German']]
        lang = S.LANGUAGE[country]
        assert all(r[k] == first[k] for r in records for k in ('German', 'opinion_weap', 'opinion_sanc', 'age'))
        person = {'participant_id': f'PW2_{number:03d}', 'participant_type': f'type_1={country}',
                  'session_status': 'complete', 'role': 'A', 'age': first['age'], 'gender': GENDER[first['gender']]}
        question, options = S.NATIONALITY[lang]
        events = [dict(stage='nationality', question_id='nationality', question=question,
                       response_set=' | '.join(options.values()), response=options[country])]
        question, issues = S.OPINION[lang]
        for issue, column in (('weapons', 'opinion_weap'), ('sanctions', 'opinion_sanc')):
            events.append(dict(stage='opinion', question_id=column, question=question,
                               response_set=' | '.join(issues[issue].values()),
                               response=issues[issue][OPINION[first[column]]]))
        for order, r in enumerate(records):
            group = int(r['group'])
            nation, issue, position = S.GROUPS[group]
            transfer = int(r['transfer'])
            assert 0 <= transfer <= 100 and transfer % 10 == 0, (number, group)
            # The share_* columns must agree with the participant's own answers.
            assert r['share_nation'] == str(int(nation == country))
            own = OPINION[first['opinion_weap' if issue == 'weapons' else 'opinion_sanc']]
            assert r['share_position'] == str(int(position == own)), (number, group)
            events.append(dict(game=str(group), stage='dictator', response_order=str(order),
                               partner_type=f'type_1={nation}; type_2={issue}_{position}',
                               question_id=f'group_{group}', question=S.TRANSFER_QUESTION[lang],
                               response_set='0-100 Taler in steps of 10 (slider)', response=str(transfer)))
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
    with (ORIGINAL / 'Prosociality_Study_2.csv').open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    rows = build_rows(source)
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    with (out / 'exp1.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=S.FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    records = S.generate()
    print(f'Verified the source file; wrote {len(rows)} rows and {len(records)} records.')
    print(json.dumps(validate(source), indent=2))


def validate(source):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    assert len(records) == len({r['participant'] for r in source}) == 422
    transfers = {(int(r['participant']), int(r['group'])): r['transfer'] for r in source}
    languages = {}
    for rec in records:
        number = int(rec['participant_id'].split('_')[1])
        assert S.shared.MARK.findall(rec['text']) == [transfers[(number, g)] for g in S.GROUPS]
        lang = rec['metadata']['language']
        languages[lang] = languages.get(lang, 0) + 1
        assert S.INSTRUCTIONS[lang][0] in rec['text']
    return {'status': 'passed', 'participants': len(records), 'languages': languages,
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True, 'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
