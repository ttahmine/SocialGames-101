"""Write processed_data/exp1.csv (Study 1) and exp2.csv (Study 2) from the authors' OSF data (ntmhv), generate the
records and check them against the source. Standard library only; reads only original_data/.

Both files are semicolon-separated with decimal commas, one row per participant (coding sheet.pdf). player_role:
player1 is the allocator, player2 the recipient. choice_player1: Euro given to the recipient (5 or 2,5);
choice_player2: Euro taken from the allocator (0, 2,5, 5 or 7,5); fairness: 1 if the recipient received 5 Euro.
Study 1 links each allocator to a recipient (partner); 16 of the 156 partners are not in the file. Study 2 has the
15 SVO Slider items (svoK_me, svoK_other: points to self and other) and no partner links.
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
SOURCE = {'exp1': 'data_study1.csv', 'exp2': 'data_study2.csv'}
PREFIX = {'exp1': 'HT1', 'exp2': 'HT2'}
AMOUNT = {'0': '0', '2,5': '2,50', '5': '5', '7,5': '7,50'}
EDUCATION = {'Abitur': 'Abitur', 'university degree': 'University degree', 'no degree': 'No degree'}


def read(exp):
    with (HERE / 'original_data' / SOURCE[exp]).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def euro(value):
    """'2,5' -> 2.5"""
    return float(value.replace(',', '.'))


def ztree(value):
    """z-Tree prints amounts with a point and two decimals: 2.50, -2.50."""
    return f'{value:.2f}'


def build(exp):
    data = read(exp)
    ids = {src['subject']: f'{PREFIX[exp]}_{line:04d}' for line, src in enumerate(data, 1)}
    by_subject = {src['subject']: src for src in data}
    rows = []
    for line, src in enumerate(data, 1):
        pid = ids[src['subject']]
        allocator = src['player_role'] == 'player1'
        partner = by_subject.get(src.get('partner', ''))
        person = dict(participant_id=pid, session_status='complete', age=src['age'] if src['age'] != 'NA' else '',
                      gender=src['sex'], education=EDUCATION.get(src['education'], ''),
                      partner_id=ids[partner['subject']] if partner else '')
        order = 0
        if exp == 'exp2':
            for k in range(1, 16):
                options = [f'{a}/{b}' for a, b in S.SVO_ITEMS[k - 1]]
                value = f"{src[f'svo{k}_me']}/{src[f'svo{k}_other']}"
                assert value in options, (pid, k, value)
                row = {f: '' for f in S.FIELDS}
                row.update(person, role='sender', game='1', stage='svo', round=str(k), response_order=str(order),
                           question_id=f'svo{k}_me_svo{k}_other', response_set=' | '.join(options), response=value)
                rows.append(row)
                order += 1
        game = '2' if exp == 'exp2' else '1'
        row = {f: '' for f in S.FIELDS}
        row.update(person, role='allocator' if allocator else 'recipient', game=game, response_order=str(order))
        if allocator:
            given = AMOUNT[src['choice_player1']]
            row.update(stage='allocation', question_id='choice_player1', response_set='5 | 2,50', response=given)
        else:
            received = '5' if src['fairness'] == '1' else '2,50'
            row.update(stage='deduction', question_id='choice_player2', response_set='7,50 | 5 | 2,50 | 0',
                       response=AMOUNT[src['choice_player2']], feedback=f'partner_1_item_1={received}')
        rows.append(row)
        if exp == 'exp1' and (partner or not allocator):
            result = {f: '' for f in S.FIELDS}
            result.update(person, role=row['role'], game=game, stage='result')
            if allocator:
                assert partner['player_role'] == 'player2' and partner['partner'] == src['subject'], pid
                taken = euro(partner['choice_player2'])
                payoff = 10 - euro(src['choice_player1']) - taken
                result['feedback'] = f'partner_1_item_1={ztree(taken)}; item_1={ztree(payoff)}'
            else:
                received = 5.0 if src['fairness'] == '1' else 2.5
                if partner:
                    assert euro(partner['choice_player1']) == received, pid
                result['feedback'] = f'item_1={ztree(euro(src["choice_player2"]))}; item_2={ztree(received)}'
            rows.append(result)
    for row in rows:
        if row['response_order']:
            row['question'] = S.question(row)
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
    built = {exp: build(exp) for exp in SOURCE}
    for exp, rows in built.items():
        write(HERE / 'processed_data' / f'{exp}.csv', rows)
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    source = {PREFIX[exp]: read(exp) for exp in SOURCE}
    for rec in records:
        prefix, number = rec['participant_id'].split('_')
        src = source[prefix][int(number) - 1]
        found = S.shared.MARK.findall(rec['text'])
        expected = [f"{src[f'svo{k}_me']}/{src[f'svo{k}_other']}" for k in range(1, 16)] if prefix == 'HT2' else []
        expected.append(AMOUNT[src['choice_player1' if src['player_role'] == 'player1' else 'choice_player2']])
        assert found == expected, rec['participant_id']
        if src['player_role'] == 'player2':
            received = '5' if src['fairness'] == '1' else '2,50'
            assert f'Sie haben von der/dem Anderen {received} Euro erhalten.' in rec['text'], rec['participant_id']
        assert 'Leertaste' not in rec['text'] and 'warten Sie' not in rec['text'], rec['participant_id']
    print(json.dumps({'status': 'passed', 'participants': {e: len({r['participant_id'] for r in rows})
                                                           for e, rows in built.items()},
                      'decisions': {e: sum(1 for r in rows if r['response_order']) for e, rows in built.items()},
                      'records': len(records), 'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
