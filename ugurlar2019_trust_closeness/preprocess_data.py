"""Write processed_data/exp*.csv (one row per recorded answer) from the de-identified extracts, generate the records
and check them against the source. Standard library only; reads only original_data/ in this study folder.

ORDER ASSUMED for the randomized return pages: see generate_prompts.py.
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
    if study == 'acp_dfg_7':
        return src['closeness']
    if study == 'acp_dfg_12':
        return f"{src['close']}, {src['game']}"
    if study == 'acp_dfg_5':
        return (f"{ {'1': 'close', '2': 'distant'}[src['close.0']] }, "
                f"{ {'1': 'accepts', '2': 'refuses', '3': 'no answer shown'}[src['trust']] }")
    if study in ('acp_dfg_1', 'acp_dfg_2'):
        return ''   # within subjects: every participant has all six partners
    return {'1': 'close', '2': 'distant'}[src['close']]


def response(src, column, stage):
    """The recorded answer; an SVO item's clicked region (exactly one is On) as 'you-other'."""
    if stage != 'svo':
        return src[column].strip()
    on = [k for k in range(1, 10) if src[f'{column}_{k}'] == 'On']
    if not on:
        return ''
    assert len(on) == 1, (column, on)
    you, other = S.SVO_ITEMS[column][on[0] - 1]
    return f'{you}-{other}'


def person_rows(study, src, labels, roles):
    spec = S.STUDIES[study]
    t = treatment(study, src)
    person = {'participant_id': f"{spec['prefix']}_{int(src['source_row']):03d}",
              'session_status': 'complete' if src['Finished'] == 'True' else 'incomplete',
              'duration': src['Duration__in_seconds_'], 'treatment': t, 'role': '' if study == 'acp_dfg_5' else 'B',
              'age': src['Age'], 'gender': src['Gender'].lower(), 'education': src['Edu']}
    assert person['education'] in EDUCATION_OK | {''}, person['education']
    events, order, partners = [], 0, []
    for _, column, stage, question in S.slots(study, t):
        value = response(src, column, stage)
        partner = S.partner_of_column(study, column) if stage == 'return' else None
        if partner and partner not in partners:
            partners.append(partner)
        if stage == 'svo':
            game = str(list(S.SVO_ITEMS).index(column) + 1)
        else:
            game = '' if stage.startswith('practice') else str(partners.index(partner) + 1) if partner else '1'
        events.append(dict(game=game, stage=stage, response_order=str(order), question_id=column,
                           partner_type=partner or '', question=question, response_set='typed amount',
                           response=value))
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
        t = treatment(study, src) if study != 'acp_dfg_12' or all(src.get(c) for c in ('close', 'game')) else None
        decided = t is not None and any(response(src, s[1], s[2]) for s in S.slots(study, t)
                                        if s[2] in ('return', 'svo'))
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
                          'game_decisions': sum(1 for r in rows if r['stage'] in ('return', 'svo') and r['response'])}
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
