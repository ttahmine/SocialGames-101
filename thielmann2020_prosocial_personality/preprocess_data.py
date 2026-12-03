"""Write processed_data/exp1.csv (one row per recorded answer) from the de-identified wave-6 extract of the
Prosocial Personality Project, generate the records and check them against the source. Standard library only;
reads only original_data/ in this study folder.

Wave 6 (April 2020, online, German panel): each person played ONE of six games, assigned at random (column `game`),
after the game's instructions and one comprehension question; the same wave held the mind game (a die-roll-like
cheating task). The authors' data keep a game answer only for people who answered the comprehension question wrongly
at most once; the others have no game answer and no record here.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S
from ppp_materials import comprehension, screens

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'original_data' / 'ppp_t6_source.csv'
# game code -> (treatment, paradigm in the materials, prefix of the source columns, role, stage)
GAMES = {
    '1': ('public_goods', 'Public Goods Game', 'pgg', 'group member', 'contribution'),
    '2': ('trust_trustor', 'Trust Game (Trustor)', 'tg1', 'trustor', 'send'),
    '3': ('trust_trustee', 'Trust Game (Trustee)', 'tg2', 'trustee', 'return'),
    '4': ('spite_proposer', 'Spite Game Proposer', 'sg1', 'proposer', 'offer'),
    '5': ('spite_responder', 'Spite Game Responder', 'sg2', 'responder', 'minimum_offer'),
    '6': ('volunteers_dilemma', "Volunteer's Dilemma", 'vd', 'group member', 'volunteer'),
}
ANSWERS = {'pgg': ['pgg_contrib'], 'tg1': ['tg1_trust'],
           'tg2': ['tg2_ret_0.50', 'tg2_ret_1.00', 'tg2_ret_1.50', 'tg2_ret_2.00', 'tg2_ret_2.50', 'tg2_ret_3.00'],
           'sg1': ['sg1_give'], 'sg2': ['sg2_mao'], 'vd': ['vd_volu']}
# Highest amount per answer column (euros); every answer is a multiple of 0.50.
MAXIMUM = {'pgg_contrib': 4, 'tg1_trust': 3, 'sg1_give': 5, 'sg2_mao': 5,
           **{f'tg2_ret_{s}': 3 * float(s) for s in ('0.50', '1.00', '1.50', '2.00', '2.50', '3.00')}}
SCREENS = screens()
GENDER = {'female', 'male', 'diverse'}
EDUCATION = {'none', 'hauptschule', 'realschule', 'abi', 'uni', 'other'}


def euros(value):
    """'1.5' -> '1.50': the amount with two decimals, as the instructions write steps ('in 0.50€ Schritten')."""
    return f'{float(value):.2f}'


def options_of(text):
    return [line.removeprefix('* ').strip() for line in text.split('\n') if line.startswith('* ')]


def person_rows(src):
    treatment, paradigm, prefix, role, stage = GAMES[src['game']]
    pages = {p['variables']: p['text'] for p in SCREENS[paradigm]}
    person = {'participant_id': f"PPP_{int(src['source_row']):04d}", 'session_status': 'complete',
              'treatment': treatment, 'role': role, 'age': src['age_t6'], 'gender': src['sex_t6'],
              'education': src['education']}
    assert src['include_t6'] == '1' and person['gender'] in GENDER and person['education'] in EDUCATION, person
    events = []
    question, options, correct = comprehension(pages[f'{prefix}_compr, {prefix}_compr_n'], prefix)
    # <prefix>_compr is 1 (solved) for all but 5 people, for whom it is NA while the count of wrong answers is given.
    assert src[f'{prefix}_compr'] in ('1', 'NA') and src[f'{prefix}_compr_n'].isdigit()
    assert src['comprehension_game'] == src[f'{prefix}_compr_n']
    events.append(dict(stage='comprehension', question_id=f'{prefix}_compr_n', question=question,
                       response_set=' | '.join(options), response=src[f'{prefix}_compr_n'],
                       feedback=''))
    for order, column in enumerate(ANSWERS[prefix]):
        value = src[column]
        if prefix == 'vd':
            assert value in ('0', '1')
            response, response_set = {'1': 'Ja', '0': 'Nein'}[value], 'Ja | Nein'
        else:
            response = euros(value)
            steps = round(MAXIMUM[column] * 2)
            assert float(value) * 2 == round(float(value) * 2) and 0 <= float(value) <= MAXIMUM[column], (column, value)
            response_set = f'0.00 to {MAXIMUM[column]:.2f} euros in steps of 0.50 ({steps + 1} amounts)'
        events.append(dict(game='1', stage=stage, response_order=str(order), question_id=column,
                           question=pages[column], response_set=response_set, response=response, feedback=''))
    mind = {p['variables']: p['text'] for p in SCREENS['Mindgame']}['mindgame']
    events.append(dict(stage='mindgame', question_id='mindgame', question=mind.split('\n')[0],
                       response_set=' | '.join(options_of(mind)),
                       response=options_of(mind)[{'1': 0, '0': 1}[src['mindgame']]],
                       feedback=f"item_1={src['mindgame_number']}"))
    assert src['mindgame_number'] in '12345678' and len(src['mindgame_number']) == 1
    rows = []
    for event in events:
        row = {f: '' for f in S.FIELDS}
        row.update(person)
        row.update(event)
        assert list(row) == S.FIELDS
        rows.append(row)
    return rows


def build():
    with SOURCE.open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    rows, left_out = [], []
    for src in source:
        prefix = GAMES[src['game']][2]
        answered = {src[c] != 'NA' for c in ANSWERS[prefix]}
        assert len(answered) == 1, src['source_row']
        # The authors set the game answer to NA after two or more wrong comprehension answers, and only then.
        assert answered.pop() == (int(src[f'{prefix}_compr_n']) <= 1), src['source_row']
        if src[ANSWERS[prefix][0]] == 'NA':
            left_out.append(int(src['source_row']))
            continue
        for other, (_, _, p, _, _) in GAMES.items():
            if other != src['game']:
                assert all(src[c] == 'NA' for c in ANSWERS[p] + [f'{p}_compr_n']), (src['source_row'], p)
        rows += person_rows(src)
    return source, rows, left_out


SOURCE_T5 = HERE / 'original_data' / 'ppp_t5_svo_source.csv'
# The six primary items of the SVO Slider Measure, as in the authors' item picture: (you receive, other receives).
SVO_ITEMS = {
    1: ([85] * 9, [85, 76, 68, 59, 50, 41, 33, 24, 15]),
    2: ([85, 87, 89, 91, 93, 94, 96, 98, 100], [15, 19, 24, 28, 33, 37, 41, 46, 50]),
    3: ([50, 54, 59, 63, 68, 72, 76, 81, 85], [100, 98, 96, 94, 93, 91, 89, 87, 85]),
    4: ([50, 54, 59, 63, 68, 72, 76, 81, 85], [100, 89, 79, 68, 58, 47, 36, 26, 15]),
    5: ([100, 94, 88, 81, 75, 69, 63, 56, 50], [50, 56, 63, 69, 75, 81, 88, 94, 100]),
    6: ([100, 98, 96, 94, 93, 91, 89, 87, 85], [50, 54, 59, 63, 68, 72, 76, 81, 85]),
}


# The order of the six screens ("Aufteilung 1 von 6" ... "6 von 6") in the wave-5 survey, by item number above.
SVO_SCREEN_ORDER = [6, 3, 4, 2, 5, 1]


def svo_options(k):
    return [f'{you}/{other}' for you, other in zip(*SVO_ITEMS[k])]


def build_svo():
    """exp2: one row per answered SVO item; svo<k> = -8 is no answer (no row)."""
    with SOURCE_T5.open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    rows, unanswered = [], 0
    for src in source:
        person = {'participant_id': f"PPP_{int(src['source_row']):04d}", 'session_status': 'complete',
                  'age': src['age_t5'], 'gender': src['sex_t5'], 'education': src['education']}
        assert src['include_t5'] == '1' and person['gender'] in GENDER and person['education'] in EDUCATION
        order = 0
        for screen, k in enumerate(SVO_SCREEN_ORDER, 1):
            region = src[f'svo{k}']
            if region == '-8':
                unanswered += 1
                continue
            choice = svo_options(k)[int(region) - 1]
            assert choice == f"{src[f'svo{k}_me']}/{src[f'svo{k}_other']}", (src['source_row'], k)
            row = {f: '' for f in S.FIELDS}
            row.update(person)
            row.update(game='1', stage='svo', response_order=str(order), question_id=f'svo{k}',
                       question=f'SVO Slider item {k}, screen {screen}', response_set=' | '.join(svo_options(k)), response=choice)
            rows.append(row)
            order += 1
    return source, rows, unanswered


def write(path, rows):
    """Columns empty in every row are left out."""
    fields = [f for f in S.FIELDS if any(r[f] for r in rows)]
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    (HERE / 'processed_data').mkdir(exist_ok=True)
    source, rows, left_out = build()
    write(HERE / 'processed_data' / 'exp1.csv', rows)
    svo_source, svo_rows, unanswered = build_svo()
    write(HERE / 'processed_data' / 'exp2.csv', svo_rows)
    by_game = {}
    for r in rows:
        if r['response_order'] == '0':
            by_game[r['treatment']] = by_game.get(r['treatment'], 0) + 1
    summary = {'wave6_participants': len(source), 'participants': len({r['participant_id'] for r in rows}),
               'left_out_without_game_answer': len(left_out), 'participants_per_game': by_game,
               'game_responses': sum(1 for r in rows if r['response_order'] != ''),
               'svo_participants': len(svo_source), 'svo_choices': len(svo_rows), 'svo_items_unanswered': unanswered}
    S.generate()
    print(json.dumps(validate(summary), indent=2))


def validate(summary):
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    with SOURCE.open(encoding='utf-8', newline='') as stream:
        by_row = {int(r['source_row']): r for r in csv.DictReader(stream)}
    svo = [r for r in records if r['metadata']['session_designation'].startswith('wave 5')]
    records = [r for r in records if not r['metadata']['session_designation'].startswith('wave 5')]
    assert len(records) == summary['participants'] and len(svo) == summary['svo_participants']
    with SOURCE_T5.open(encoding='utf-8', newline='') as stream:
        t5 = {int(r['source_row']): r for r in csv.DictReader(stream)}
    for rec in svo:
        src = t5[int(rec['participant_id'].split('_')[1])]
        expected = [svo_options(k)[int(src[f'svo{k}']) - 1] for k in SVO_SCREEN_ORDER if src[f'svo{k}'] != '-8']
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
        assert rec['text'].startswith('Entscheidungsaufgabe\n\nVielen Dank') and '\n\nAufteilung ' in rec['text']
    for rec in records:
        src = by_row[int(rec['participant_id'].split('_')[1])]
        prefix = GAMES[src['game']][2]
        expected = [{'1': 'Ja', '0': 'Nein'}[src[c]] if prefix == 'vd' else euros(src[c]) for c in ANSWERS[prefix]]
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
        assert rec['comprehension']['wrong_answers'] == int(src[f'{prefix}_compr_n'])
        assert rec['mindgame']['number_shown'] == int(src['mindgame_number'])
        assert '[Dropdown' not in rec['text'] and '(x)' not in rec['text']
    return {'status': 'passed', **summary, 'records': len(records) + len(svo),
            'marked_responses': sum(len(r['event_meta']) for r in records + svo),
            'archive_reproduces_byte_identical': True, 'jsonl_sha256': hashlib.sha256(payload).hexdigest()}


if __name__ == '__main__':
    preprocess()
