"""Write processed_data/exp1.csv from original_data/, generate the records and check them against the source.
Standard library only; reads only original_data/.

T2_lab_data.csv: the lab part (T2) of OSF project sx5b2, one row per participant (de-identified by
make_original_data.py). Kept: everyone who reached the last page (248 of 252 in the non-demo sessions); the other four
stopped before contributing. Treatment (between groups of four): cc_game (common commitment: the lowest final
proposal binds every negotiator) or ic_game (individual commitment: each negotiator is bound by their own final
proposal). Columns <game>.1.player.*: teilnahme (1 = joined the negotiation), willingness (0-100 slider),
beliefs (expected number of the other three who join), verhandlungsziel (negotiation aim), last_proposal,
contribution (cents of 800), T1_payoff / T2_payoff (cents), comprehension answers (compr*), the payoff simulator
(sim_*). <game>.1.group.*: num_negotiators, lowest_proposal, total_contribution, individual_share.
proposals.csv: every proposal sent in the three-minute negotiation, in the order the server wrote them (column
line); time has whole seconds only, so the file order decides ties.

T1_online_data.csv: the online part (T1), one row per person who reached the debriefing of the main session (287),
written to processed_data/exp2.csv. task_order is the random order of the four blocks; the two decision situations
(svo, sm = public goods game) become game 1 and game 2 in that order. svo_choice_k is the chosen position (1-9) on
slider k; contribution and cond_coop_<average> are cents of 400 (steps of 10); compr_check_<try>_<question> are the
comprehension answers (correct: 400 and 0).
"""
import csv
import hashlib
import json
from pathlib import Path
import zipfile
import generate_prompts as S

HERE = Path(__file__).resolve().parent
ROLES = {'1': 'Person A', '2': 'Person B', '3': 'Person C', '4': 'Person D'}
TREATMENT = {'cc_game': 'common commitment', 'ic_game': 'individual commitment'}
COMPREHENSION = {'cc_game': {'compr_a1': 300, 'compr_a2': 300, 'compr_a3': 800, 'compr_a4': 300, 'compr_a5': 100,
                             'compr_a6': 500, 'compr_b1': 200, 'compr_b2': 0, 'compr_b3': 800, 'compr_b4': 100},
                 'ic_game': {'ic_compr_a1': 300, 'ic_compr_a2': 600, 'ic_compr_a3': 800, 'ic_compr_a4': 500,
                             'ic_compr_b1': 600, 'ic_compr_b2': 0, 'ic_compr_b3': 800}}
SIM = [f'sim_{p}_{k}' for p in 'abcd' for k in ('participation', 'commitment', 'contribution')]
EFFORT = ['fast keine', 'sehr wenig', 'etwas', 'ziemlich viel', 'sehr viel']
ATTENTION = ['fast keine', 'sehr wenig meiner', 'etwas meiner', 'die meiste meiner', 'meine volle']


def read(name):
    with (HERE / 'original_data' / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def number(value):
    """'300.0' -> '300' (oTree exports currency as floats)."""
    return '' if value in ('', 'NA') else str(int(float(value)))


def proposals():
    by_group = {}
    for msg in read('proposals.csv'):
        by_group.setdefault((msg['session'], msg['treatment'], msg['group']), []).append(msg)
    for msgs in by_group.values():
        assert [int(m['line']) for m in msgs] == sorted(int(m['line']) for m in msgs)
    return by_group


def tries(src, g, item):
    """A comprehension item's answers over up to three tries ('compr_a1', 'compr2_a1', 'compr3_a1')."""
    stem, k = item.rsplit('_', 1)
    names = [f'{stem}_{k}', f'{stem.replace("compr", "compr2")}_{k}', f'{stem.replace("compr", "compr3")}_{k}']
    return [number(src[f'{g}.1.player.{n}']) for n in names]


def build():
    rows, chat = [], proposals()
    groups = {}
    for src in read('T2_lab_data.csv'):
        g = src['treatment']
        groups.setdefault((src['session'], g, src[f'{g}.1.group.id_in_subsession']), []).append(src)
    for src in read('T2_lab_data.csv'):
        if src['last_page'] != 'Endpage':
            continue
        g = src['treatment']
        p = lambda name: src[f'{g}.1.player.{name}']
        group = src[f'{g}.1.group.id_in_subsession']
        me = p('id_in_group')
        members = sorted(groups[(src['session'], g, group)], key=lambda r: r[f'{g}.1.player.id_in_group'])
        negotiators = [m[f'{g}.1.player.id_in_group'] for m in members if m[f'{g}.1.player.teilnahme'] == '1']
        assert len(negotiators) == int(float(src[f'{g}.1.group.num_negotiators']))
        joined = p('teilnahme') == '1'
        person = {'participant_id': f'NG_{int(src["row"]):03d}', 'session_id': src['session'],
                  'session_status': 'complete', 'treatment': TREATMENT[g], 'role': ROLES[me],
                  'group_id': f'{src["session"]}_{g[:2].upper()}{int(group):02d}', 'game': '1'}
        order = 0

        def row(stage, qid, response, game=True, feedback='', response_set=''):
            nonlocal order
            out = {f: '' for f in S.FIELDS}
            out.update(person, stage=stage, question_id=qid, response=response, feedback=feedback,
                       response_set=response_set)
            if game:
                out['response_order'] = str(order)
                order += 1
            else:
                out['game'] = ''
            rows.append(out)

        for item, correct in COMPREHENSION[g].items():
            row('comprehension', item, ' | '.join(tries(src, g, item)), game=False, response_set=f'correct={correct}')
        for item in SIM:
            row('simulation', item, number(p(item)) if 'participation' not in item else
                {'1': 'Ja', '2': 'Nein'}.get(p(item), ''), game=False)
        row('willingness', 'willingness', number(p('willingness')), game=False, response_set='0 to 100')
        row('participation', 'teilnahme', 'Ja' if joined else 'Nein', response_set='Ja | Nein')
        row('belief', 'beliefs', p('beliefs'), game=False, response_set='0 | 1 | 2 | 3')
        if joined and len(negotiators) >= 2:
            row('negotiation_aim', 'verhandlungsziel', number(p('verhandlungsziel')), game=False,
                response_set='0 to 800 cents in steps of 10')
            seen = []
            for msg in chat.get((src['session'], g, group), []):
                if msg['id_in_group'] == me:
                    row('proposal', f'proposal_line_{msg["line"]}', number(msg['proposal']), feedback=' | '.join(seen))
                    seen = []
                else:
                    assert msg['id_in_group'] in negotiators
                    seen.append(f'{ROLES[msg["id_in_group"]]}: {msg["proposal"]}')
            row('final_proposal', 'last_proposal', number(p('last_proposal')), feedback=' | '.join(seen))
        else:
            assert not any(m['id_in_group'] == me for m in chat.get((src['session'], g, group), []))
        contribution = number(p('contribution'))
        names = [ROLES[n] for n in negotiators]
        row('negotiators', 'num_negotiators', ','.join(names), game=False)
        negotiated = joined and len(negotiators) >= 2
        lowest = number(src[f'{g}.1.group.lowest_proposal']) if negotiated and g == 'cc_game' else ''
        own_last = number(p('last_proposal')) if negotiated and g == 'ic_game' else ''
        row('contribution', 'contribution', contribution, response_set='0 to 800 cents in steps of 10')
        rows[-1]['question'] = S.contribution_question(g, joined, names, lowest, own_last)
        assert int(contribution) >= int(lowest or own_last or 0)
        share = number(src[f'{g}.1.group.individual_share'])
        total = number(src[f'{g}.1.group.total_contribution'])
        assert int(number(p('T2_payoff'))) == 800 - int(contribution) + int(share) and int(share) * 2 == int(total)
        result = {'item_1': contribution, 'item_2': total, 'item_3': share, 'item_4': number(p('T2_payoff')),
                  'item_5': number(p('T1_payoff'))}
        result.update({f'partner_{m[f"{g}.1.player.id_in_group"]}_item_1': number(m[f'{g}.1.player.T2_payoff'])
                       for m in members if m[f'{g}.1.player.id_in_group'] != me})
        row('result', 'results', '', game=False, feedback='; '.join(f'{k}={v}' for k, v in result.items()))
        for item, labels in (('effort', EFFORT), ('attention', ATTENTION)):
            value = src[f'Ende.1.player.{item}']
            row('questionnaire', item, labels[int(value) - 1] if value not in ('', 'NA') else '', game=False,
                response_set=' | '.join(labels))
            rows[-1]['question'] = S.SERIOUSNESS[item]
        value = src['Ende.1.player.use_data']
        row('questionnaire', 'use_data', {'1': 'Ja', '0': 'Nein'}.get(value, ''), game=False, response_set='Ja | Nein')
        rows[-1]['question'] = S.SERIOUSNESS['use_data']
    return rows


def build_t1():
    rows = []
    for src in read('T1_online_data.csv'):
        person = {'participant_id': f'ON_{int(src["row"]):04d}', 'session_id': 'T1', 'session_status': 'complete'}
        order = 0

        def row(stage, qid, response, game='', response_set=''):
            nonlocal order
            out = {f: '' for f in S.FIELDS}
            out.update(person, stage=stage, question_id=qid, response=response, response_set=response_set, game=game)
            if game:
                out['response_order'] = str(order)
                order += 1
            rows.append(out)

        tasks = [t for t in src['task_order'].split(',') if t in ('svo', 'sm')]
        for k, task in enumerate(tasks, 1):
            if task == 'svo':
                ego = 0
                for item in range(1, 16):
                    choice = int(src[f'svo_choice_{item}'])
                    options = S.SVO_ITEMS[item - 1]
                    row('svo', f'svo_item_{item}', options[choice - 1], game=str(k), response_set=' | '.join(options))
                    ego += int(options[choice - 1].split('/')[0]) if item <= 6 else 0
                assert ego == int(src['svo_tot_ego']), src['row']
            else:
                for q, correct in ((1, 400), (2, 0)):
                    answers = [number(src[f'compr_check_{t}_{q}']) for t in ('1st', '2nd', '3rd')]
                    row('comprehension', f'compr_{q}', ' | '.join(answers), response_set=f'correct={correct}')
                row('contribution', 'contribution', number(src['contribution']), game=str(k),
                    response_set='0 to 400 cents in steps of 10')
                for average in range(0, 401, 20):
                    row('conditional_contribution', f'cond_coop_{average}', number(src[f'cond_coop_{average}']),
                        game=str(k), response_set='0 to 400 cents in steps of 10')
        for item, labels in (('effort', EFFORT), ('attention', ATTENTION)):
            value = src[item]
            row('questionnaire', item, labels[int(value) - 1] if value not in ('', 'NA') else '',
                response_set=' | '.join(labels))
            rows[-1]['question'] = S.T1_SERIOUSNESS[item]
        row('questionnaire', 'use_data', {'1': 'Ja', '0': 'Nein'}.get(src['use_data'], ''), response_set='Ja | Nein')
        rows[-1]['question'] = S.T1_SERIOUSNESS['use_data']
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
    rows = build()
    write(HERE / 'processed_data' / 'exp1.csv', rows)
    online = build_t1()
    write(HERE / 'processed_data' / 'exp2.csv', online)
    S.generate()
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    S.generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    payload = zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
    records = [json.loads(line) for line in payload.decode('utf-8').splitlines()]
    source = {f'NG_{int(r["row"]):03d}': r for r in read('T2_lab_data.csv')}
    online_source = {f'ON_{int(r["row"]):04d}': r for r in read('T1_online_data.csv')}
    chat = proposals()
    for rec in records:
        if rec['participant_id'].startswith('ON_'):
            src = online_source[rec['participant_id']]
            expected = []
            for task in [t for t in src['task_order'].split(',') if t in ('svo', 'sm')]:
                if task == 'svo':
                    expected += [S.SVO_ITEMS[k - 1][int(src[f'svo_choice_{k}']) - 1] for k in range(1, 16)]
                else:
                    expected += [number(src['contribution'])] + [number(src[f'cond_coop_{a}']) for a in range(0, 401, 20)]
            assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
            assert rec['text'].index('Teil 1') < rec['text'].index('Teil 2'), rec['participant_id']
            continue
        src = source[rec['participant_id']]
        g = src['treatment']
        p = lambda name: src[f'{g}.1.player.{name}']
        group = src[f'{g}.1.group.id_in_subsession']
        joined = p('teilnahme') == '1'
        expected = ['Ja' if joined else 'Nein', p('beliefs')]
        flags = [False, True]
        if joined and int(float(src[f'{g}.1.group.num_negotiators'])) >= 2:
            own = [m['proposal'] for m in chat.get((src['session'], g, group), [])
                   if m['id_in_group'] == p('id_in_group') and m['proposal'] != 'NA']
            expected += own + [number(p('last_proposal'))]
            flags += [False] * (len(own) + 1)
        expected.append(number(p('contribution')))
        flags.append(False)
        assert S.shared.MARK.findall(rec['text']) == expected, rec['participant_id']
        assert [m.get('guess', False) for m in rec['event_meta']] == flags, rec['participant_id']
    print(json.dumps({'status': 'passed', 'participants': len(records),
                      'decisions': sum(1 for r in rows + online if r['response_order']),
                      'marked_responses': sum(len(r['event_meta']) for r in records),
                      'archive_reproduces_byte_identical': True,
                      'jsonl_sha256': hashlib.sha256(payload).hexdigest()}, indent=2))


if __name__ == '__main__':
    preprocess()
