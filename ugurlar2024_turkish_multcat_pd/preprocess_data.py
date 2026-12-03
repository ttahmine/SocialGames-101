"""Verify the source files, write processed_data/exp1.csv (one row per recorded answer), generate the records and
check them against the source. Standard library only; reads only original_data/ in this study folder.

ORDER ASSUMED: the four decisions are numbered in survey-flow order (see generate_prompts.py).
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SOURCE, LABELS = ORIGINAL / 'cseb3_turkish_source.csv', ORIGINAL / 'cseb3_turkish_question_labels.json'
PREFIX = 'TR1'
CHECK_CORRECT = '(a) Eğer ikimiz de 1000 liranın tamamını diğerine verirsek ben 2000 TL kazanırım. (b) Eğer ikimiz ' \
                'de 1000 liranın tamamını kendimizde tutmaya karar verirsek ben 1000 TL kazanırım.'
# The decision page's timer (Page Submit, seconds) for each decision column, from the survey's block layout.
TIMERS = {'Contribution_BT': 'Contribution_BC_Page_Submit', 'Contribution_GT': 'ContributionT_BC_Page_Submit',
          'Contribution_GS': 'ContributionT_WL_Page_Submit', 'Contribution_BS': 'ContributionT_WC_Page_Submit'}
CLOSENESS = [('Closeness_GS', 'Green', 'Square'), ('Closeness_GT', 'Green', 'Triangle'),
             ('Closeness_BS', 'Blue', 'Square'), ('Closeness_BT', 'Blue', 'Triangle')]
CLOSENESS_SET = 'pictures 1 to 7 (overlapping circles; images not available)'
GENDER = {'Female': 'female', 'Male': 'male', 'Other': 'other', '': ''}


def one_line(text):
    return ' '.join(str(text).split())


def labels():
    return json.loads(LABELS.read_text(encoding='utf-8'))


def options(column):
    return ' | '.join(one_line(v) for v in labels()[column]['values'].values())


def verify_survey():
    """The wording used for the text and the data is the survey's (the export labels match the .qsf)."""
    lab = labels()
    for column, group, *_ in S.DECISIONS:
        shown = S.decision_question(column)
        assert one_line(lab[f'{column}_1']['label']).removesuffix(' - 1') == one_line(shown), column
        assert f'"{group}"' in shown
        qid = S.tagged(column, 'Slider')
        config = S.survey()[qid]['Configuration']
        assert (config['CSSliderMin'], config['CSSliderMax']) == (0, 1000), config
    for column in ('own_shape', 'own_color'):
        assert S.question_text(S.tagged(column, 'MC')) == [lab[column]['label']], column
    assert list(lab['own_color']['values'].values()) == list(S.COLORS)
    assert list(lab['own_shape']['values'].values()) == list(S.SHAPES)
    for group, qid in S.GROUP_SCREEN.items():
        assert S.question_text(qid) == [f'Grubunuz “{group}”:'], qid
    assert S.question_text('QID59') == [S.NEXT_SCREEN]


def person_rows(src, number):
    pid = f'{PREFIX}_{number:03d}'
    color, shape = src['own_color'], src['own_shape']
    own = f"type_1={S.COLORS[color]}; type_2={S.SHAPES[shape][1]}"
    decisions = [d for d in S.DECISIONS if src[f'{d[0]}_1'] != '']
    complete = src['Finished'] == 'True' and len(decisions) == 4
    person = {'participant_id': pid, 'participant_type': own,
              'session_status': 'complete' if complete else 'incomplete',
              'duration': src['Duration__in_seconds_'], 'age': src['age'], 'gender': GENDER[src['gender']]}
    lab = labels()
    events = []
    for column, stage in (('Q62', 'comprehension'), ('Q65', 'comprehension_retry')):
        if src[column]:
            events.append(dict(stage=stage, question_id=column, question=one_line(lab[column]['label']),
                               response_set=options(column), response=one_line(src[column])))
    for column in ('own_shape', 'own_color'):
        events.append(dict(stage='preferences', question_id=column, question=lab[column]['label'],
                           response_set=' | '.join(lab[column]['values'].values()), response=src[column]))
    for order, (column, group, c, s) in enumerate(decisions):
        game = [d[0] for d in S.DECISIONS].index(column) + 1
        seconds = src[TIMERS[column]]
        events.append(dict(game=str(game), stage='decision', response_order=str(order),
                           partner_type=f'type_1={c}; type_2={s}', question_id=f'{column}_1',
                           question=S.decision_question(column), response_set='slider from 0 to 1000 TL',
                           response=src[f'{column}_1'],
                           rt=str(round(float(seconds) * 1000)) if seconds else ''))
    for column, c, s in CLOSENESS:
        if src[column]:
            events.append(dict(stage='closeness', partner_type=f'type_1={c}; type_2={s}', question_id=column,
                               question=lab[column]['label'], response_set=CLOSENESS_SET, response=src[column]))
    for k in range(1, 13):
        column = f'SCC_{k}'
        if src[column]:
            events.append(dict(stage='self_concept', question_id=column, question=lab[column]['label'],
                               response_set=options(column), response=one_line(src[column])))
    rows = []
    for event in events:
        row = {f: '' for f in S.FIELDS}
        row.update(person)
        row.update(event)
        assert list(row) == S.FIELDS
        rows.append(row)
    return rows


def build_rows(source):
    rows, left_out = [], []
    for src in source:
        number = int(src['source_row'])
        if not any(src[f'{d[0]}_1'] for d in S.DECISIONS):
            left_out.append(number)       # no decision recorded: nothing to model
            continue
        rows += person_rows(src, number)
    return rows, left_out


def read_source():
    with SOURCE.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    verify_survey()
    source = read_source()
    rows, left_out = build_rows(source)
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    with (out / 'exp1.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=S.FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    records = S.generate()
    print(f'Wrote {len(rows)} rows and {len(records)} records; left out {len(left_out)} rows without a decision.')
    print(json.dumps(validate(source, left_out), indent=2))


def validate(source, left_out):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    assert len(records) + len(left_out) == len(source) == 213
    by_row = {int(s['source_row']): s for s in source}
    for rec in records:
        src = by_row[int(rec['participant_id'].split('_')[1])]
        expected = [src[f'{d[0]}_1'] for d in S.DECISIONS if src[f'{d[0]}_1'] != '']
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
        assert f"Grubunuz “{src['own_color']} {S.SHAPES[src['own_shape']][2]}”:" in rec['text']
    return {'status': 'passed', 'participants': len(records), 'left_out_without_decision': len(left_out),
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True,
            'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
