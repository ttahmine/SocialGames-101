"""Write processed_data/exp6.csv (ACP_DFG_16, one row per recorded answer) from the de-identified extract, generate
the records and check them against the source. Standard library only; reads only original_data/ in this study folder.

ACP_DFG_16 has a fixed decision order. The project's other five studies were left out because their random order was
not recorded: see generate_prompts.py.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
# Non-game answers kept beside the text: source-codebook role -> stage.
OTHER_ROLES = {'perceived_trust': 'perceived_trust', 'manipulation_check': 'closeness', 'expectation': 'expectation',
               'questionnaire': 'questionnaire'}
OWN_SENDING = 'own_sending'   # "How much would you send ... if you were Participant A?" (a rating, after the game)
EDUCATION_OK = {'Some high school', 'High school degree', 'Some college', "Bachelor's degree", "Master's degree", 'PhD'}


def one_line(text):
    return ' '.join(str(text).replace('[QID449-ChoiceTextEntryValue]', S.INITIALS)
                    .replace('[QID397-ChoiceTextEntryValue]', S.INITIALS)
                    .replace('[QID398-ChoiceTextEntryValue]', S.INITIALS).split())


def source_roles(study):
    with (ORIGINAL / 'source_codebook.csv').open(encoding='utf-8', newline='') as stream:
        return [r for r in csv.DictReader(stream) if r['study'] == study]


def treatment(study, src):
    return {'1': 'close', '2': 'distant'}[src['close']]


def response(src, column, stage):
    """The recorded answer."""
    return src[column].strip()


def person_rows(study, src, labels, roles):
    spec = S.STUDIES[study]
    t = treatment(study, src)
    person = {'participant_id': f"{spec['prefix']}_{int(src['source_row']):03d}",
              'session_status': 'complete' if src['Finished'] == 'True' else 'incomplete',
              'duration': src['Duration__in_seconds_'], 'treatment': t, 'role': 'B',
              'age': src['Age'], 'gender': src['Gender'].lower(), 'education': src['Edu']}
    assert person['education'] in EDUCATION_OK | {''}, person['education']
    events, order = [], 0
    for _, column, stage, question in S.slots(study, t):
        events.append(dict(game='1', stage=stage, response_order=str(order), question_id=column,
                           question=question, response_set='typed amount', response=response(src, column, stage)))
        order += 1
    for r in roles:
        column = r['column']
        stage = OWN_SENDING if column.startswith('Q44_') else OTHER_ROLES.get(r['role'])
        if not stage or column == 'filter_$' or not src.get(column):
            continue
        label = labels[column]
        options = ' | '.join(one_line(v) for v in (label.get('values') or {}).values())
        events.append(dict(stage=stage, question_id=column, question=one_line(label['label']),
                           response_set=options, response=one_line(src[column])))
    rows = []
    for event in events:
        row = {f: '' for f in S.FIELDS}
        row.update(person)
        row.update(event)
        assert list(row) == S.FIELDS
        rows.append(row)
    return rows


def build(study):
    with (ORIGINAL / f'{study}_source.csv').open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    labels = json.loads((ORIGINAL / f'{study}_question_labels.json').read_text(encoding='utf-8'))
    roles = source_roles(study)
    rows, left_out = [], []
    for src in source:
        t = treatment(study, src) if src.get('close') else None
        decided = t is not None and any(response(src, s[1], s[2]) for s in S.slots(study, t)
                                        if s[2] == 'return')
        if not decided:
            left_out.append(int(src['source_row']))
            continue
        rows += person_rows(study, src, labels, roles)
    return source, rows, left_out


def write(path, rows):
    """Columns empty in every row of this experiment are left out."""
    fields = [f for f in S.FIELDS if any(r[f] for r in rows)]
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    summary = {}
    for study, spec in S.STUDIES.items():
        source, rows, left_out = build(study)
        write(out / spec['exp'], rows)
        summary[study] = {'source_rows': len(source), 'participants': len({r['participant_id'] for r in rows}),
                          'left_out_without_return_decision': len(left_out),
                          'game_decisions': sum(1 for r in rows if r['stage'] == 'return' and r['response'])}
    S.generate()
    print(json.dumps(validate(summary), indent=2))


def validate(summary):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    for study, spec in S.STUDIES.items():
        with (ORIGINAL / f'{study}_source.csv').open(encoding='utf-8', newline='') as stream:
            by_row = {int(r['source_row']): r for r in csv.DictReader(stream)}
        mine = [r for r in records if r['experiment'] == spec['experiment']]
        assert len(mine) == summary[study]['participants']
        for rec in mine:
            src = by_row[int(rec['participant_id'].split('_')[1])]
            t = treatment(study, src)
            expected = [response(src, s[1], s[2]) for s in S.slots(study, t) if response(src, s[1], s[2])]
            assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
            assert '{' not in rec['text'] and '<img' not in rec['text']
    return {'status': 'passed', 'studies': summary, 'records': len(records),
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True, 'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
