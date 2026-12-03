"""Write processed_data/exp*.csv (one row per recorded answer) from the de-identified extracts of the five studies
with a trust game, generate the records and check them against the source. Standard library only; reads only
original_data/ in this study folder.

ORDER ASSUMED for the trust-game rounds (and the close/distant parts of self_recall): see generate_prompts.py.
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
OTHER_ROLES = {'recall': 'recall', 'manipulation_check': 'closeness', 'allocation_task': 'allocation_task',
               'questionnaire': 'questionnaire', 'background': 'questionnaire'}
EDUCATION_OK = {'Some high school', 'High school degree', 'Some college', "Bachelor's degree", "Master's degree", 'PhD'}
# Per study: (finished column, value meaning finished, duration, age, gender, education).
PERSON = {
    'trust_project_2_2': ('V10', '1', 'duration_in_seconds', 'Q23', 'Q21', 'Q19'),
    'trust_project_2_3': ('Finished', 'True', 'Duration__in_seconds', 'Q23', 'Q21', 'Q19'),
    'self_recall': ('Finished', 'True', 'Duration__in_seconds_', 'Age', 'Gender', 'Edu'),
    'trust_to6': ('Finished', 'True', 'Duration__in_seconds_', 'Q652', 'Q651', 'Q650'),
    'trust_to7': ('Finished', 'True', 'Duration__in_seconds_', 'Age', 'Gender', 'Edu'),
    'dw_1': ('Finished', 'True', 'Duration__in_seconds_', 'Age', 'Gender', 'Edu'),
}
# Not answers: the computed filter and the duration (listed as a question in one codebook), and the SVO example.
NOT_ANSWERS = {'filter_$', 'Duration__in_seconds'}


def one_line(text, stand_in=S.INITIALS):
    return ' '.join(S.PIPED.sub(stand_in, str(text).replace('\xa0', ' ')).split())


def treatment(study, src):
    """trust_project_2_2 and trust_to7: close or distant (between subjects, from the rounds answered); dw_1: which
    part came first; else none. None when it cannot be told (no trust-game answer)."""
    if study in ('trust_project_2_2', 'trust_to7'):
        parts = {'close' if block.startswith('TG_Close_') else 'distant'
                 for (block, _), column in S.trust_columns(study).items() if src[column]}
        assert len(parts) <= 1, parts
        return parts.pop() if parts else None
    if study == 'dw_1':
        return {'1': 'close first', '2': 'distant first'}.get(src['order'])
    return ''


def response(study, src, column, stage):
    """The recorded answer; an SVO item's clicked region (at most one is On) as 'you-other'."""
    if stage != 'svo':
        return src[column].strip()
    on = [k for k, c in enumerate(S.svo_columns(study, column), 1) if src[c] == 'On']
    if not on:
        return ''
    assert len(on) == 1, (column, on)
    you, other = S.SVO_ITEMS[column][on[0] - 1]
    return f'{you}-{other}'


def answered_slots(study, src, t):
    return [(s, response(study, src, s[1], s[2])) for s in S.slots(study, t)
            if response(study, src, s[1], s[2])]


def person_rows(study, src, t, roles):
    spec = S.STUDIES[study]
    finished, done, duration, age, gender, education = PERSON[study]
    person = {'participant_id': f"{spec['prefix']}_{int(src['source_row']):03d}",
              'session_status': 'complete' if src[finished] == done else 'incomplete',
              'duration': src[duration], 'treatment': t, 'role': 'A',
              'age': src[age], 'gender': src[gender].lower(), 'education': src[education]}
    assert person['education'] in EDUCATION_OK | {''}, person['education']
    events, partners = [], []
    for order, ((_, column, stage, question, partner, options), value) in enumerate(answered_slots(study, src, t)):
        if partner and partner not in partners:
            partners.append(partner)
        game = str(partners.index(partner) + 1) if stage == 'send' else str(len(partners) + 1)
        if stage == 'send':
            assert value in options.split(' | '), (column, value)
        events.append(dict(game=game, stage=stage, response_order=str(order), question_id=column,
                           partner_type=partner, question=question, response_set=options, response=value))
    skip = {age, gender, education} | NOT_ANSWERS | S.display_tags(study) | set(S.trust_columns(study).values())
    for r in roles:
        column = r['column']
        stage = OTHER_ROLES.get(r['role'])
        if not stage or column in skip or not src.get(column, '').strip():
            continue
        label = S.labels(study)[column]
        if label['label'].startswith('Zscore('):
            continue   # computed by the authors, though the codebook lists it as a question
        options = ' | '.join(one_line(v) for v in (label.get('values') or {}).values())
        events.append(dict(stage=stage, question_id=column, question=one_line(label['label'], spec['stand_in']),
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
    roles = S.source_roles(study)
    rows, left_out = [], []
    for src in source:
        t = treatment(study, src)
        if t is None or not any(s[0][2] == 'send' for s in answered_slots(study, src, t)):
            left_out.append(int(src['source_row']))
            continue
        rows += person_rows(study, src, t, roles)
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
                          'left_out_without_trust_decision': len(left_out),
                          'trust_decisions': sum(1 for r in rows if r['stage'] == 'send'),
                          'svo_choices': sum(1 for r in rows if r['stage'] == 'svo')}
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
            expected = [S.fix_counts(value) for _, value in answered_slots(study, src, treatment(study, src))]
            assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
            assert '${' not in rec['text'] and 'QID' not in rec['text']
    return {'status': 'passed', 'studies': summary, 'records': len(records),
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True, 'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
