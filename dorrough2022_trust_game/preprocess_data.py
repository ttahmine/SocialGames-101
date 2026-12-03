"""Verify the source files, write processed_data/exp1.csv (the 198 trustors of Study 4, part 2), one row per
recorded response, generate the records and check them against the sources.
Standard library only; reads only original_data/ in this study folder.

ORDER ASSUMED: the ten transfers are numbered in the order Person B1-B10 (issue 1-10 in the clean file). The
survey showed the ten trustee pages in random order, which the shared data do not record.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SHA256 = {'Study4_clean.csv': '442739996ef8496f3aafaed4c88d1382a64f08908d70ce4910a6a9ce49575e79',
          'qualtrics/Survey_Part_2_Trustors.qsf': 'c2536d9dfc31113f6925befb17fa1fa8d002de8b0d048ad52eb5dc02e42e47f1'}
# Part 1 survey, question Gender: 1 weiblich, 2 männlich, 3 nicht-binär, 4 keine Angabe (the analysis script's
# "male = 1 if Gender == 1" disagrees with the survey; the survey's coding is used and the conflict is listed in
# the README).
GENDER = {'1': 'female', '2': 'male'}
# The rating items on each Person A-J page (Matrix question, statements 1-6), clean-file column names.
RATING_ITEMS = [('nice', 'ist liebenswürdig'), ('kind', 'ist freundlich'), ('selfish', 'ist egoistisch'),
                ('integer', 'besitzt ein hohes Maß an Integrität'), ('trust', 'Ich kann auf das Wort von {p} vertrauen'),
                ('honest', 'sind Ehrlichkeit und Wahrheit wichtig')]
RATING_SCALE = '1 (stimme überhaupt nicht zu) - 7 (stimme voll und ganz zu)'
PERSONS = 'ABCDEFGHIJ'
RATING_QIDS = ['QID4', 'QID37', 'QID39', 'QID41', 'QID43', 'QID45', 'QID47', 'QID50', 'QID52', 'QID54']


def statement(person, wording):
    name = f'Person {person}'
    return wording.format(p=name) if '{p}' in wording else f'{name} {wording}'


def verify_sources():
    for name, digest in SHA256.items():
        assert hashlib.sha256((ORIGINAL / name).read_bytes()).hexdigest() == digest, name
    questions, _ = S.survey()
    # The ten trustee blocks share one randomizer that shows all ten (the order is therefore not fixed).
    flow = json.dumps(S.survey()[1])
    assert '"Type": "BlockRandomizer", "FlowID": "FL_' in flow
    for k, (info, transfer, belief) in enumerate(S.TRUSTEE_QIDS, 1):
        assert questions[transfer]['DataExportTag'] == f'Trustor_Transfer_B{k}'
        assert questions[belief]['DataExportTag'] == f'Trustor_Back_B{k}'
        assert questions[info]['DataExportTag'] == f'Trustor_Info_B{k}'
        assert questions[transfer]['Validation']['Settings']['ValidNumber'] == {'Min': '0', 'Max': '3'}
    for person, qid in zip(PERSONS, RATING_QIDS):
        shown = [c['Display'] for c in questions[qid]['Choices'].values()]
        assert shown == [statement(person, w) for _, w in RATING_ITEMS], (qid, shown)


def build_rows(source):
    by_participant = {}
    for record in source:
        if record['trustor'] == '1':
            by_participant.setdefault(int(record['participant']), []).append(record)
    rows = []
    for number, records in sorted(by_participant.items()):
        records.sort(key=lambda r: int(r['issue']))
        assert [r['issue'] for r in records] == [str(i) for i in range(1, 11)], number
        first = records[0]
        person = {'participant_id': f'TG4_{number:03d}', 'session_status': 'complete', 'role': 'A',
                  'age': first['Age'], 'gender': GENDER[first['Gender']]}
        events = []
        for r in records:
            k = int(r['issue'])
            person_letter = PERSONS[k - 1]
            for column, wording in RATING_ITEMS:
                events.append(dict(stage='rating', question_id=f'Person{person_letter}_{column}',
                                   question=statement(person_letter, wording), response_set=RATING_SCALE,
                                   response=r[column]))
        for order, r in enumerate(records):
            k = int(r['issue'])
            transfer, belief = int(r['transfer']), int(r['belief'])
            assert 0 <= transfer <= 3 and 0 <= belief <= 3 * transfer, (number, k)
            partner = f"type_1={S.STANCE[r['trustee_stance']]}; type_2={r['trustee_caring']}"
            events.append(dict(game=str(k), stage='transfer', response_order=str(order), partner_type=partner,
                               question_id=f'Trustor_Transfer_B{k}', question=S.transfer_question(k),
                               response_set='whole Taler, 0-3', response=str(transfer)))
            events.append(dict(game=str(k), stage='expectation', partner_type=partner,
                               question_id=f'Trustor_Back_B{k}', question=S.belief_question(k),
                               response_set=f'whole Taler, 0-{3 * transfer}', response=str(belief)))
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
    verify_sources()
    with (ORIGINAL / 'Study4_clean.csv').open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    rows = build_rows(source)
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    with (out / 'exp1.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=S.FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    records = S.generate()
    print(f'Verified source files and survey text; wrote {len(rows)} rows and {len(records)} records.')
    print(json.dumps(validate(source), indent=2))


def validate(source):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    trustors = {r['participant'] for r in source if r['trustor'] == '1'}
    assert len(records) == len(trustors) == 198
    transfers = {(int(r['participant']), int(r['issue'])): r['transfer'] for r in source if r['trustor'] == '1'}
    beliefs = {(int(r['participant']), int(r['issue'])): r['belief'] for r in source if r['trustor'] == '1'}
    for rec in records:
        number = int(rec['participant_id'].split('_')[1])
        marked = [m for m in shared_marks(rec['text'])]
        # Each transfer is followed by the expected back-transfer from the same trustee (a marked guess).
        assert marked == [v for k in range(1, 11) for v in (transfers[(number, k)], str(int(beliefs[(number, k)])))], \
            rec['participant_id']
        assert [m.get('guess', False) for m in rec['event_meta']] == [False, True] * 10
        assert rec['metadata']['language'] == 'de'
        assert all(f'Person B{k} ' in rec['text'] for k in range(1, 11))
    return {'status': 'passed', 'participants': len(records),
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True,
            'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


def shared_marks(text):
    return S.shared.MARK.findall(text)


if __name__ == '__main__':
    preprocess()
