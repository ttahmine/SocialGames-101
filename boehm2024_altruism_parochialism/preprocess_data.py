"""Write processed_data/exp1.csv (Study 3) and exp2.csv (Study 5) from the authors' OSF data (rg6vy), generate the
records and check them against the source. Standard library only; reads only original_data/.

Both files are semicolon-separated with decimal commas, one row per participant (Data Codebook.pdf). Kept: filter = 1
(the authors' exclusions). Study 3: ipd_poolA and ipd_poolB are the tokens invested in Projects A and B; the rest of
10 is kept. Study 5: MeasureOrder 1-8 (1-4 individual SVO first, 5-8 group SVO first). Slider columns S (group SVO) and V
(individual SVO), then C abortion, D diet, G gender, P politics, R religion; items 01-06 when the in-group is the first
group of the pair (pro-choice, no meat-eaters, women, Democrats, Christians), 07-12 otherwise. Values 1-9: the
position on the slider, left to right. Each SVO angle is recomputed from the positions as a check.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
SOURCE = {'exp1': 'BGRT gSVO Data Study 3.csv', 'exp2': 'BGRT gSVO Data Study 5.csv'}
LETTER = {'ABORTION': 'C', 'DIET': 'D', 'GENDER': 'G', 'POLITICS': 'P', 'RELIGION': 'R'}
FIRST = {'PROCHOICE', 'NOMEAT', 'WOMEN', 'DEMOCRATS', 'CHRISTIANS'}
# MeasureOrder -> the four tasks (kind, HIGH or LOW pairing)
ORDER = {'1': [('isvo', 'HIGH'), ('isvo', 'LOW'), ('gsvo', 'LOW'), ('gsvo', 'HIGH')],
         '2': [('isvo', 'HIGH'), ('isvo', 'LOW'), ('gsvo', 'HIGH'), ('gsvo', 'LOW')],
         '3': [('isvo', 'LOW'), ('isvo', 'HIGH'), ('gsvo', 'HIGH'), ('gsvo', 'LOW')],
         '4': [('isvo', 'LOW'), ('isvo', 'HIGH'), ('gsvo', 'LOW'), ('gsvo', 'HIGH')],
         '5': [('gsvo', 'HIGH'), ('gsvo', 'LOW'), ('isvo', 'LOW'), ('isvo', 'HIGH')],
         '6': [('gsvo', 'HIGH'), ('gsvo', 'LOW'), ('isvo', 'HIGH'), ('isvo', 'LOW')],
         '7': [('gsvo', 'LOW'), ('gsvo', 'HIGH'), ('isvo', 'HIGH'), ('isvo', 'LOW')],
         '8': [('gsvo', 'LOW'), ('gsvo', 'HIGH'), ('isvo', 'LOW'), ('isvo', 'HIGH')]}
ANGLE = {'gsvo': 'gSVO', 'isvo': 'iSVO'}
GENDER5 = {'1': 'female', '2': 'male'}


def read(exp):
    with (HERE / 'original_data' / SOURCE[exp]).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def angle(positions):
    top = sum(S.SVO_ITEMS[i][p - 1][0] for i, p in enumerate(positions)) / 6
    bottom = sum(S.SVO_ITEMS[i][p - 1][1] for i, p in enumerate(positions)) / 6
    return math.degrees(math.atan2(bottom - 50, top - 50))


def columns(src, kind, level):
    category, group = src[f'INGROUP.{level}'].split('.')
    start = 1 if group in FIRST else 7
    letter = 'S' if kind == 'gsvo' else 'V'
    return [f'{letter}{LETTER[category]}{k:02d}_01' for k in range(start, start + 6)]


def build3():
    rows = []
    for line, src in enumerate(read('exp1'), 1):
        if src['filter'] != '1':
            continue
        a, b = int(src['ipd_poolA']), int(src['ipd_poolB'])
        assert a + b == int(src['ipd_contribution']) <= 10
        row = {f: '' for f in S.FIELDS}
        row.update(participant_id=f'BG3_{line:04d}', session_status='complete', role='team member', game='1',
                   stage='allocation', response_order='0', question_id='ipd_poolA_ipd_poolB',
                   question=S.S3_DECISION, response_set='0 to 10 tokens per option, sum 10',
                   response=f'account_1={10 - a - b}; account_2={a}; account_3={b}',
                   age=src['age'] if src['age'].isdigit() else '',
                   gender=src['gender'] if src['gender'] in ('male', 'female') else '',
                   political_party=src['politic_o'])
        rows.append(row)
    return rows


def build5():
    rows = []
    for line, src in enumerate(read('exp2'), 1):
        if src['filter'] != '1' or src['MeasureOrder'] not in ORDER:
            continue
        person = {'participant_id': f'BG5_{line:04d}', 'session_status': 'complete',
                  'treatment': src['TREATMENT'].lower(), 'age': src['Age'] if src['Age'].isdigit() else '',
                  'gender': GENDER5.get(src['Gender'], '')}
        order = 0
        for k, (kind, level) in enumerate(ORDER[src['MeasureOrder']], 1):
            own = S.GROUP_NAME[src[f'INGROUP.{level}']]
            names = columns(src, kind, level)
            positions = [int(src[c]) for c in names]
            assert abs(angle(positions) - float(src[f'{ANGLE[kind]}.{level}'].replace(',', '.'))) < 1e-6
            partner = (f'partner_1_type_1={own}; partner_2_type_1={S.PAIR[own]}' if kind == 'gsvo' else
                       f'type_1={own}')
            for j, (name, position) in enumerate(zip(names, positions), 1):
                options = [f'{a}/{b}' for a, b in S.SVO_ITEMS[j - 1]]
                row = {f: '' for f in S.FIELDS}
                row.update(person, role='allocator' if kind == 'gsvo' else 'sender', game=str(k), stage=kind,
                           round=str(j), response_order=str(order), partner_type=partner, question_id=name,
                           question=S.svo_question(kind, j, own, k, j), response_set=' | '.join(options),
                           response=options[position - 1])
                rows.append(row)
                order += 1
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
    built = {'exp1': build3(), 'exp2': build5()}
    for exp, rows in built.items():
        write(HERE / 'processed_data' / f'{exp}.csv', rows)
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    source = {'BG3': read('exp1'), 'BG5': read('exp2')}
    for rec in records:
        prefix, number = rec['participant_id'].split('_')
        src = source[prefix][int(number) - 1]
        found = S.shared.MARK.findall(rec['text'])
        if prefix == 'BG3':
            a, b = int(src['ipd_poolA']), int(src['ipd_poolB'])
            assert found == [str(10 - a - b), str(a), str(b)], rec['participant_id']
        else:
            expected = []
            for kind, level in ORDER[src['MeasureOrder']]:
                for j, name in enumerate(columns(src, kind, level)):
                    a, b = S.SVO_ITEMS[j][int(src[name]) - 1]
                    expected.append(f'{a}/{b}')
            assert found == expected, rec['participant_id']
            assert rec['text'].count('You can earn real money!') == 1, rec['participant_id']
            assert rec['text'].count('You can earn real money again.') == 1, rec['participant_id']
            assert rec['text'].index('real money!') < rec['text'].index('real money again.'), rec['participant_id']
    print(json.dumps({'status': 'passed', 'participants': {e: len({r['participant_id'] for r in rows})
                                                           for e, rows in built.items()},
                      'decisions': {e: len(rows) for e, rows in built.items()}, 'records': len(records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
