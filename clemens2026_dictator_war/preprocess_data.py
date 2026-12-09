"""Verify the source files, write one row per recorded response to processed_data/exp1.csv (Study 2: 422
participants from Germany and Serbia), exp2.csv (Study 1: 335 participants from Germany and Serbia) and exp3.csv
(Study 3: 421 participants, UK), generate the records and check them against
the sources. Standard library only; reads only original_data/ in this study folder.

Study 2, ORDER ASSUMED: the eight dictator games are numbered in the order of the partner groups 1-8.
Studies 1 and 3, order RECORDED: original_data/display_order_study1.csv and display_order_study3.csv (made by
make_display_order.py from the authors' raw exports).
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SHA256 = {'alien_Study3.qsf': '3a76e28f2a522822f538126f0a858e8616c3d64bf74e1987a15785a708478920',
          'Prosociality_Study_2.csv': '1087a34b35536809b71bc2aa32ef89937b1e4574eefa88b1c495b8f6a9894284',
          'Prosociality_Study_1.csv': '0172d042d937fa6fb21a63a19250304e13a0829c293d9cd0cc42661f7b744ca5',
          'Prosociality_Study_3.csv': 'a8e3c66494429e8be1cd8b4e2b1c7cd5dda66a194b0bba98e75252ba07afe60c'}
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


def read(name):
    with (ORIGINAL / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    with (out / name).open('w', encoding='utf-8', newline='') as stream:
        # A field no row of this file uses (treatment in Study 2) is left out.
        fields = [f for f in S.FIELDS if any(r[f] != '' for r in rows)]
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def row_of(person, event):
    row = {f: '' for f in S.FIELDS}
    row.update(person)
    row.update(event)
    assert list(row) == S.FIELDS
    return row


def by_participant(source):
    people = {}
    for record in source:
        people.setdefault(int(record['participant']), []).append(record)
    return people


def build_study1(source, orders):
    """Study 1: six hypothetical games; order from DictatorGame_DO."""
    order_of = {int(o['participant']): o for o in orders}
    rows = []
    for number, records in sorted(by_participant(source).items()):
        assert [r['group'] for r in records] == [str(g) for g in S.S1_GROUPS], number
        first = records[0]
        assert all(r[k] == first[k] for r in records for k in ('German', 'ownposition', 'age', 'gender'))
        country = COUNTRY[first['German']]
        order = order_of[number]
        lang = S.S1_LANGUAGE[order['UserLanguage']]
        blocks = order['DictatorGame_DO'].split('|')
        assert blocks[:4] == ['Instructions', 'You_are_PersonA', 'Example', 'Intro_Decisions'], number
        shown = [S.S1_BLOCKS[b.strip()] for b in blocks[4:]]
        assert sorted(shown) == list(S.S1_GROUPS), number
        own = OPINION[first['ownposition']]                 # 1 justified, 2 unjustified
        person = {'participant_id': f'PW1_{number:03d}', 'participant_type': f'type_1={country}',
                  'session_status': 'complete', 'treatment': S.S1_IDENTITY[order['FL_13_DO']], 'role': 'A',
                  'age': first['age'], 'gender': GENDER[first['gender']]}
        question, options = S.S1_NATIONALITY[lang]
        events = [dict(stage='nationality', question_id='nationality', question=question,
                       response_set=' | '.join(options.values()), response=options[country])]
        question, positions = S.S1_OPINION[lang]
        events.append(dict(stage='opinion', question_id='ownposition', question=question,
                           response_set=' | '.join(positions.values()), response=positions[own]))
        transfers = {int(r['group']): r for r in records}
        for position_shown, group in enumerate(shown):
            r = transfers[group]
            nation, position = S.S1_GROUPS[group]
            transfer = int(r['transfer'])
            assert 0 <= transfer <= 100 and transfer % 10 == 0, (number, group)
            assert r['share_nation'] == str(int(nation == country)), (number, group)
            assert r['share_position'] == str(int(position == own)), (number, group)
            events.append(dict(game=str(group), stage='dictator', response_order=str(position_shown),
                               partner_type=f'type_1={nation}; type_2={position}', question_id=f'group_{group}',
                               question=S.s1_question(lang, group),
                               response_set='0-100 Taler in steps of 10 (slider)', response=str(transfer)))
        rows += [row_of(person, e) for e in events]
    return rows


def s3_options(tag):
    """The answer options of a Study 3 question, in the survey file's order."""
    payload = S.S3_QSF[tag]
    return [S.s3_plain(payload['Choices'][str(k)]['Display']) for k in payload['ChoiceOrder']]


def build_study3(source, orders):
    """Study 3: four incentivized games in all eight conditions; game order from FL_90_DO."""
    order_of = {int(o['participant']): o for o in orders}
    rows = []
    for number, records in sorted(by_participant(source).items()):
        assert [r['group'] for r in records] == [str(g) for g in S.S3_GROUPS], number
        first = records[0]
        order = order_of[number]
        nation = {'1': 'Brown', '0': 'Purple'}[first['nation']]
        assert nation == order['own_nation'], number
        position = order['own_opinion']
        fields = {'own_nation': nation, 'own_opinion': position, 'attacking_nation': order['attacking_nation'],
                  'attacked_nation': order['attacked_nation']}
        shown = [S.S3_BLOCKS[b] for b in order['FL_90_DO'].split('|')]
        assert sorted(shown) == list(S.S3_GROUPS), number
        person = {'participant_id': f'PW3_{number:03d}', 'participant_type': f'type_1={nation}; type_2={position}',
                  'session_status': 'complete',
                  'treatment': f"{fields['attacking_nation']}_attacks_{fields['attacked_nation']}".lower(),
                  'role': 'A', 'age': first['age'], 'gender': GENDER[first['gender']]}
        events = []
        for column in ('mc_justified', 'care'):
            events.append(dict(stage='rating', question_id=column, question=S.s3_screen(column, fields),
                               response_set=' | '.join(s3_options(column)), response=first[column]))
        for column in ('group_rep_nation', 'group_rep_opinion'):
            options = order[f'{column}_DO'].split('|')
            assert sorted(options) == sorted(s3_options(column)), number
            assert order[column] in options, number
            events.append(dict(stage='check', question_id=column, question=S.s3_screen(column, fields),
                               response_set=' | '.join(options), response=order[column]))
        transfers = {int(r['group']): r for r in records}
        for position_shown, group in enumerate(shown):
            r = transfers[group]
            partner_nation, partner_position = S.S3_GROUPS[group]
            transfer = int(r['transfer'])
            assert 0 <= transfer <= 100 and transfer % 10 == 0, (number, group)
            assert r['share_nation'] == str(int(partner_nation == nation)), (number, group)
            assert r['share_position'] == str(int(partner_position == position)), (number, group)
            events.append(dict(game=str(group), stage='dictator', response_order=str(position_shown),
                               partner_type=f'type_1={partner_nation}; type_2={partner_position}',
                               question_id=f'group_{group}', question=S.s3_question(group, fields),
                               response_set='0-100 Talers in steps of 10 (slider)', response=str(transfer)))
        rows += [row_of(person, e) for e in events]
    return rows


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    for name, digest in SHA256.items():
        assert hashlib.sha256((ORIGINAL / name).read_bytes()).hexdigest() == digest, name
    sources = {'exp1.csv': read('Prosociality_Study_2.csv'), 'exp2.csv': read('Prosociality_Study_1.csv'),
               'exp3.csv': read('Prosociality_Study_3.csv')}
    built = {'exp1.csv': build_rows(sources['exp1.csv']),
             'exp2.csv': build_study1(sources['exp2.csv'], read('display_order_study1.csv')),
             'exp3.csv': build_study3(sources['exp3.csv'], read('display_order_study3.csv'))}
    for name, rows in built.items():
        write(name, rows)
    records = S.generate()
    print(f'Verified the source files; wrote {sum(map(len, built.values()))} rows and {len(records)} records.')
    print(json.dumps(validate(sources, built), indent=2))


def validate(sources, built):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    counts = {}
    for rec in records:
        counts[rec['experiment']] = counts.get(rec['experiment'], 0) + 1
    assert counts == {S.EXPERIMENT: 422, S.STUDY1: 335, S.STUDY3: 421}, counts
    # Every record's markers are its transfers, in the order the rows give (Study 2: groups 1-8; Studies 1 and
    # 3: the recorded display order).
    expected = {}
    for rows in built.values():
        for r in rows:
            if r['response_order'] != '':
                expected.setdefault(r['participant_id'], []).append(r['response'])
    transfers = {}
    for name, prefix in (('exp1.csv', 'PW2'), ('exp2.csv', 'PW1'), ('exp3.csv', 'PW3')):
        for r in sources[name]:
            transfers[(f"{prefix}_{int(r['participant']):03d}", int(r['group']))] = r['transfer']
    languages = {}
    for rec in records:
        found = S.shared.MARK.findall(rec['text'])
        assert found == expected[rec['participant_id']], rec['participant_id']
        groups = [int(m['game']) if 'game' in m else None for m in rec['event_meta']]
        lang = rec['metadata']['language']
        languages[(rec['experiment'], lang)] = languages.get((rec['experiment'], lang), 0) + 1
    for rows in built.values():
        for r in rows:
            if r['response_order'] != '':
                assert transfers[(r['participant_id'], int(r['game']))] == r['response']
    return {'status': 'passed', 'participants': counts,
            'languages': {f'{e} {l}': n for (e, l), n in sorted(languages.items())},
            'marked_responses': sum(len(r['event_meta']) for r in records),
            'archive_reproduces_byte_identical': True, 'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
