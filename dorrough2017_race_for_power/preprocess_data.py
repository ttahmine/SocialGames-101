"""Verify the source files, write processed_data/exp1.csv, exp2.csv and exp3.csv (one row per recorded response, in
session order), generate the records and check them against the sources and the authors' clean files.

Reads only original_data/ in this study folder. Needs xlrd (for the authors' .xls files, used as a check).
"""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile
import xlrd
import generate_prompts as G
from generate_prompts import FIELDS, ROUNDS, ENDOWMENT, generate

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'

# Experiment 1, part 1 of the sessions that began with unequal, unstable punishment power (file names as on OSF;
# the authors' study1.do reads the same files). Sessions 2, 4, 6 and 8 began with equal power: see README.
EXP1_FILES = {1: 'Session1Raise1.csv', 3: 'Session3Race1.csv', 5: 'Session5Raise1.csv', 7: 'Session7Raise1.csv',
              9: 'Session9Race1.csv'}
EXP1_VPN_FIX = {('9', 'S6', '908'): '906'}   # study1.do: replace vpn = 906 if vpn == 908 & username == "S6"
EXP2_FILE = 'raw/Race4Power_Datensatz_game.csv'
EXP2_CONDITIONS = {'1': 'equal_no_rank', '2': 'equal_rank', '3': 'unequal_stable', '4': 'unequal_unstable'}
EXP3_FILES = {'R4P3': 'unequal_stable_earnings', 'R4P4': 'unequal_unstable_earnings',
              'R4P5': 'unequal_stable_social', 'R4P6': 'unequal_unstable_social'}
EXP3_CONDITIONS = {1: 'R4P3', 2: 'R4P4', 3: 'R4P5', 4: 'R4P6'}   # clean file condition -> program version
GENDER = {'1': 'male', '2': 'female'}   # Unipark questionnaire coding (study1.do: male = 1 if v_45 == 1)
GENDER_EXP1 = {'1': 'male', '0': 'female'}   # Experiment 1 clean file: Gender, female=0; male=1


def number(value):
    """Raw values use a decimal comma in Experiment 1 ('2,50')."""
    return float(value.replace(',', '.')) if value not in ('', None) else 0.0


def plain(value):
    value = float(value)
    return str(int(value)) if value == int(value) else f'{value:g}'


def read_raw(path, delimiter):
    with path.open(encoding='latin-1', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def clean_file(experiment):
    sheet = xlrd.open_workbook(ORIGINAL / experiment / f'race_for_power_study{experiment[-1]}_clean.xls').sheet_by_index(0)
    head = [str(c.value) for c in sheet.row(0)]
    return [dict(zip(head, (c.value for c in sheet.row(i)))) for i in range(1, sheet.nrows)]


def players_exp1():
    players = []
    for session, name in EXP1_FILES.items():
        for p in read_raw(ORIGINAL / 'exp1' / 'raw' / name, '\t'):
            vpn = EXP1_VPN_FIX.get((str(session), p['username'], p['VPN']), p['VPN'])
            players.append(dict(p, VPN=vpn, _session=str(session), _treatment='unequal_unstable'))
    return players


def players_exp2():
    return [dict(p, _session=p['Session'], _treatment=EXP2_CONDITIONS[p['Condition']])
            for p in read_raw(ORIGINAL / 'exp2' / EXP2_FILE, ',')]


def players_exp3():
    players = []
    for path in sorted((ORIGINAL / 'exp3' / 'raw').glob('S*_R4P*.csv')):
        session, version = path.stem.split('_')
        for p in read_raw(path, ','):
            if not p['VPN']:   # one empty row in S6_R4P4.csv (no player, no decisions)
                assert not any(p.get(f'contribution[{t}]') for t in range(1, ROUNDS + 1))
                continue
            players.append(dict(p, _session=session[1:], _treatment=EXP3_FILES[version]))
    return players


def rounds(p, groupmates):
    """Per round: contribution, role (A/B), position, points to the other three players (in label order)."""
    others = sorted((q for q in groupmates if q is not p), key=lambda q: q['role'])
    own = p['role'][1]
    out = []
    for t in range(1, ROUNDS + 1):
        assert number(p[f'punishToB{own}[{t}]']) == 0, 'no points to oneself'
        out.append({'contribution': int(p[f'contribution[{t}]']), 'type': p[f'rolle[{t}]'],
                    'position': int(number(p[f'position[{t}]'])),
                    'points': [number(p[f'punishToB{q["role"][1]}[{t}]']) for q in others],
                    'others': [(int(q[f'contribution[{t}]']), int(number(q[f'position[{t}]']))) for q in others]})
    return out


def build_rows(players, prefix, clean):
    background = {}
    for c in clean:
        background[str(int(c['subject']))] = (c['age'], c['gender'])
    groups = defaultdict(list)
    for p in players:
        groups[(p['_session'], p['_treatment'], p['group'])].append(p)
    assert all(len(g) == 4 for g in groups.values()), 'groups of four'
    group_ids = {key: f'{prefix}_G{i:02d}' for i, key in enumerate(sorted(groups, key=lambda k: (int(k[0]), k[1], int(k[2]))), 1)}
    rows = []
    ordered = sorted(players, key=lambda p: int(p['VPN']))
    for index, p in enumerate(ordered, 1):
        pid = f'{prefix}_{index:03d}'
        age, gender = background[p['VPN']]
        codes = GENDER_EXP1 if prefix == 'R4P1' else GENDER
        base = {'participant_id': pid, 'session_id': p['_session'], 'treatment': p['_treatment'],
                'game': '1', 'group_id': group_ids[(p['_session'], p['_treatment'], p['group'])],
                'age': str(int(age)) if age != '' else '',
                'gender': codes[plain(gender)] if gender != '' else ''}
        unequal = G.TREATMENTS[(G.PREFIX[prefix], p['_treatment'])][1]
        ranked = G.TREATMENTS[(G.PREFIX[prefix], p['_treatment'])][2]
        history = rounds(p, groups[(p['_session'], p['_treatment'], p['group'])])
        for t, r in enumerate(history, 1):
            role = r['type'] if unequal else ''
            group_total = r['contribution'] + sum(c for c, _ in r['others'])
            income = ENDOWMENT - r['contribution'] + 0.4 * group_total
            contribution = dict(base, role=role, stage='contribution', round=str(t),
                                response_order=str(2 * (t - 1)), question_id='contribution',
                                question=G.CONTRIBUTION_QUESTION, response_set=G.CONTRIBUTION_OPTIONS,
                                response=str(r['contribution']), feedback='')
            shown = [f'item_1={group_total}', f"item_2={r['contribution']}", f'item_3={plain(round(income, 2))}']
            if ranked:
                shown.append(f"item_4={r['position']}")
            for k, (c, pos) in enumerate(r['others'], 1):
                shown.append(f'partner_{k}_item_1={c}')
                if ranked:
                    shown.append(f'partner_{k}_item_2={pos}')
            most = 5 if unequal and role == 'A' else 10
            punishment = dict(base, role=role, stage='punishment', round=str(t), response_order=str(2 * t - 1),
                              question_id='punishment', question=G.PUNISHMENT_QUESTION,
                              response_set=G.PUNISHMENT_OPTIONS.format(most=most),
                              response='; '.join(f'partner_{k}={plain(v)}' for k, v in enumerate(r['points'], 1)),
                              feedback='; '.join(shown))
            rows += [{f: row.get(f, '') for f in FIELDS} for row in (contribution, punishment)]
    return rows, ordered


def check_clean(players, clean, experiment):
    """Every round of every player matches the authors' clean file: contribution, ID label, position, strong
    player, points given."""
    by = {(str(int(c['subject'])), int(c['round'])): c for c in clean}
    used = set()
    for p in players:
        for t in range(1, ROUNDS + 1):
            c = by[(p['VPN'], t)]
            used.add((p['VPN'], t))
            given = sum(number(p[f'punishToB{k}[{t}]']) for k in range(1, 5))
            assert int(p[f'contribution[{t}]']) == c['contribution'], (experiment, p['VPN'], t)
            assert p['role'] == c['role'] and int(number(p[f'position[{t}]'])) == c['position'], (p['VPN'], t)
            assert (p[f'rolle[{t}]'] == 'A') == bool(c['strongp']), (p['VPN'], t)
            if c['punish_given'] != '':
                assert abs(given - c['punish_given']) < 1e-6, (experiment, p['VPN'], t, given, c['punish_given'])
            if 'session' in c and experiment != 'exp3':
                assert str(int(c['session'])) == p['_session']
    return used


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    for name, digest in json.loads((HERE / 'original_data' / 'SHA256SUMS.json').read_text()).items():
        assert hashlib.sha256((ORIGINAL / name).read_bytes()).hexdigest() == digest, name
    out = HERE / 'processed_data'
    out.mkdir(exist_ok=True)
    summary = {}
    for filename, prefix, experiment, loader in (('exp1.csv', 'R4P1', 'exp1', players_exp1),
                                                 ('exp2.csv', 'R4P2', 'exp2', players_exp2),
                                                 ('exp3.csv', 'R4P3', 'exp3', players_exp3)):
        players, clean = loader(), clean_file(experiment)
        used = check_clean(players, clean, experiment)
        if experiment == 'exp1':
            assert {(str(int(c['subject'])), int(c['round'])) for c in clean if c['unequalP'] == 1} == used
        else:
            assert {(str(int(c['subject'])), int(c['round'])) for c in clean} == used
        if experiment == 'exp3':   # the program version of each player's file is the clean file's condition
            cond = {str(int(c['subject'])): int(c['condition']) for c in clean}
            assert all(EXP3_FILES[EXP3_CONDITIONS[cond[p['VPN']]]] == p['_treatment'] for p in players)
        rows, _ = build_rows(players, prefix, clean)
        with (out / filename).open('w', encoding='utf-8', newline='') as stream:
            w = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
        summary[filename] = {'participants': len(players), 'rows': len(rows),
                             'by_treatment': dict(Counter(p['_treatment'] for p in players))}
    records = generate()
    print(f'Verified sources against the authors\' clean files; wrote {summary} and {len(records)} records.')
    print(json.dumps(validate(), indent=2))


def validate():
    if not __debug__:
        raise RuntimeError('Assertions required')
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    records = [json.loads(line) for line in
               zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl').decode().splitlines()]
    result = {'status': 'passed'}
    lengths = []
    for filename, experiment in G.EXPERIMENTS.items():
        with (HERE / 'processed_data' / filename).open(encoding='utf-8', newline='') as stream:
            table = list(csv.DictReader(stream))
        assert list(table[0]) == FIELDS
        by_pid = defaultdict(list)
        for r in table:
            by_pid[r['participant_id']].append(r)
        mine = [r for r in records if r['experiment'] == experiment]
        assert {r['participant_id'] for r in mine} == set(by_pid)
        for rec in mine:
            rows, text = by_pid[rec['participant_id']], rec['text']
            answers = re.findall(r'<<([^<>]+)>>', text)
            expected = []
            for r in rows:
                expected += list(G.parts(r['response']).values()) if r['stage'] == 'punishment' else [r['response']]
            assert answers == expected
            assert len(re.findall(r'Sie tragen <<\d+>> Taler zum Projekt bei\.', text)) == ROUNDS
            assert [int(m) for m in re.findall(r'^Runde (\d+)$', text, flags=re.M)] == list(range(1, ROUNDS + 1))
            # Instructions first, verbatim; the comprehension questions are not printed.
            first = G.instructions(rows[0])
            assert text.startswith('\n\n'.join(G.shared.apply_headings(first, G.HEADINGS))) and G.INSTRUCTIONS_END not in text
            # Each stage-1 result shows the group total and own income of that round, before the punishment.
            for r in rows:
                if r['stage'] == 'punishment':
                    shown = G.parts(r['feedback'])
                    line = G.STAGE1_RESULT.format(total=shown['item_1'], own=shown['item_2'],
                                                  kept=ENDOWMENT - int(shown['item_2']),
                                                  income=G.german(shown['item_3']))
                    assert G.shared.apply_headings([line], G.HEADINGS)[0] in text
            unequal = G.TREATMENTS[G.condition(rows[0])][1]
            assert ('Spielertyp A' in text) == unequal or 'Spielertyp' not in text.split('Runde 1')[1]
            lengths.append(len(text.encode('utf-8')))
        result[filename] = {'participants': len(mine), 'rows': len(table),
                            'by_treatment': dict(Counter(r['metadata']['treatment'] for r in mine)),
                            'marked_responses': sum(r['metadata']['marked_responses'] for r in mine)}
    assert max(lengths) + 1 < 32768
    result['token_upper_bound_max'] = max(lengths) + 1
    result['archive_reproduces_byte_identical'] = True
    result['jsonl_sha256'] = hashlib.sha256(
        zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')).hexdigest()
    return result


if __name__ == '__main__':
    preprocess()
