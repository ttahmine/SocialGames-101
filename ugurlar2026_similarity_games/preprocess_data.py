"""Verify the source files, write processed_data/exp1.csv (trust game) and exp2.csv (take game) with one row per
recorded answer, generate the records and check them against the source. Standard library only; reads only
original_data/ in this study folder.

Everyone is kept except source row 1 of the take study, a test run (not started from Prolific; see
original_data/prepare_source.py). Nobody is excluded for attention: the attention answers are fields, so the
preregistered exclusions can be applied later.
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
TEST_ROWS = {'exp1': (), 'exp2': (1,)}
SOURCE_ROWS = {'exp1': 199, 'exp2': 201}
GENDER = {'Woman': 'female', 'Man': 'male', 'Non-binary': 'non-binary', 'Prefer to self-describe:': 'self-described',
          'Prefer not to say': 'prefer not to say', '': ''}
RESIDENCE = {'United States': 'United States', 'Other (please specify):': 'other (not specified)', '': ''}
RATING_SET = '1 (Not at all) | 2 | 3 | 4 | 5 | 6 | 7 (Extremely)'


def one_line(text):
    return ' '.join(str(text).split())


def read(spec):
    with (ORIGINAL / f"{spec['source']}_source.csv").open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    labels = json.loads((ORIGINAL / f"{spec['source']}_question_labels.json").read_text(encoding='utf-8'))
    return source, labels


def options(labels, column):
    return ' | '.join(one_line(v) for v in labels[column]['values'].values())


def verify_survey(spec, labels):
    """The wording used for the text is the survey's: the Word export matches the question labels of the data."""
    screens = spec['screens']
    assert one_line(labels[spec['decision']]['label']) == one_line(S.decision_question(spec))
    assert list(labels[spec['decision']]['values'].values()) == [f'${k}' for k in range(11)]
    for condition, tag in S.LISTING.items():
        stem = one_line(labels[f'{tag}_1']['label']).removesuffix(' - 1.')
        assert stem == one_line(' '.join(S.listing_screen(spec, condition))), (tag, stem)
    for tag in S.RATINGS:
        assert labels[tag]['label'] == screens[tag]['paragraphs'][0], tag
        assert list(labels[tag]['values'].values()) == ['1Not at all', '2', '3', '4', '5', '6', '7Extremely']
    for tag in ('nationality', 'attention_check', 'attention_self'):
        assert one_line(labels[tag]['label']).removesuffix(' - Selected Choice') == screens[tag]['paragraphs'][0], tag
    assert labels['age']['label'] == screens['age']['paragraphs'][0]


def person_rows(spec, src, labels):
    condition = src['condition']
    listing_tag = S.LISTING[condition]
    other_tag = S.LISTING['dissimilarity' if condition == 'similarity' else 'similarity']
    assert all(src[f'{other_tag}_{k}'] == '' for k in range(1, 6)) and src[f'{other_tag}_timing_Page_Submit'] == ''
    assert src[f'{listing_tag}_timing_Page_Submit'] != ''
    assert src['Finished'] == 'True' and src['consent'].startswith('Yes')
    person = {'participant_id': f"{spec['prefix']}_{int(src['source_row']):03d}", 'session_status': 'complete',
              'duration': src['Duration__in_seconds_'], 'treatment': condition, 'role': spec['role'],
              'age': src['age'], 'gender': GENDER[src['gender']], 'country_of_residence': RESIDENCE[src['residence']]}
    question = '\n\n'.join(S.listing_screen(spec, condition))
    events = [dict(stage='listing', question_id=f'{listing_tag}_{k}', question=question,
                   response_set='free text, one line (5 lines numbered 1. to 5.)', response=one_line(src[f'{listing_tag}_{k}']))
              for k in range(1, 6)]
    seconds = src[spec['timer']]
    events.append(dict(game='1', stage=spec['stage'], response_order='0', question_id=spec['decision'],
                       question=S.decision_question(spec), response_set='$0 to $10 in whole dollars',
                       response=src[spec['decision']].removeprefix('$'),
                       rt=str(round(float(seconds) * 1000)) if seconds else ''))
    for tag in S.RATINGS:
        if src[tag]:
            events.append(dict(stage='rating', question_id=tag, question=labels[tag]['label'],
                               response_set=RATING_SET, response=re.match(r'\d', src[tag]).group()))
    for tag, stage in (('nationality', 'nationality'), ('attention_check', 'attention'),
                       ('attention_self', 'attention')):
        if src[tag]:
            events.append(dict(stage=stage, question_id=tag,
                               question=one_line(labels[tag]['label']).removesuffix(' - Selected Choice'),
                               response_set=options(labels, tag), response=src[tag]))
    rows = []
    for event in events:
        row = {f: '' for f in S.FIELDS}
        row.update(person)
        row.update(event)
        assert list(row) == S.FIELDS
        rows.append(row)
    return rows


def build(name):
    spec = S.EXPERIMENTS[name]
    source, labels = read(spec)
    assert len(source) == SOURCE_ROWS[name]
    verify_survey(spec, labels)
    rows, left_out = [], []
    for src in source:
        number = int(src['source_row'])
        if number in TEST_ROWS[name]:
            assert src['age'] == '' and not any(src[f'{t}_{k}'] for t in S.LISTING.values() for k in range(1, 6))
            left_out.append(number)
            continue
        rows += person_rows(spec, src, labels)
    return source, rows, left_out


def write(path, rows):
    fields = [f for f in S.FIELDS if any(r[f] for r in rows)]
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def validate(built):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    report = {}
    for name, (source, rows, left_out) in built.items():
        spec = S.EXPERIMENTS[name]
        mine = [r for r in records if r['experiment'] == spec['experiment']]
        assert len(mine) + len(left_out) == len(source)
        by_row = {int(s['source_row']): s for s in source}
        for rec in mine:
            src = by_row[int(rec['participant_id'].split('_')[1])]
            assert S.shared.MARK.findall(rec['text']) == [src[spec['decision']].removeprefix('$')], rec['participant_id']
            tag = S.LISTING[src['condition']]
            for k in range(1, 6):
                answer = one_line(src[f'{tag}_{k}'])
                assert answer == '' or S.shared.tidy(f'{k}. {answer}') in rec['text'], (rec['participant_id'], k)
        report[name] = {'participants': len(mine), 'left_out_test_rows': left_out,
                        'by_condition': {c: sum(r['metadata']['treatment'] == c for r in mine) for c in S.LISTING}}
    return {'status': 'passed', **report, 'archive_reproduces_byte_identical': True,
            'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    built = {}
    for name in S.EXPERIMENTS:
        built[name] = build(name)
        write(out / f'{name}.csv', built[name][1])
    records = S.generate()
    print(f'Wrote {len(records)} records.')
    print(json.dumps(validate(built), indent=2))


if __name__ == '__main__':
    preprocess()
