"""Verify the source files, write processed_data/exp1.csv (Experiment 1) and exp2.csv (Experiment 2), one row per
recorded response in session order, generate the records and check them against the sources.
Standard library only; reads only original_data/ in this study folder.
"""
from collections import Counter, defaultdict
import csv
import hashlib
import html
import json
from pathlib import Path
import re
import zipfile
import generate_prompts as S
from generate_prompts import EXPERIMENTS as GENERATED, FIELDS, generate, in_prompt_text

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE/'original_data'
SHA256 = {
    'data_all_clean.csv': 'b6d15813d0ae02785a3e904eff2922e6b7f223fcb740c7a0bfa27f7fb4eb56b8',
    'closeness_all.csv': 'ab01b15756847bda1042f5d43800e85605a11941e6c27405eab766efb9a8ef52',
    'instructions_part1_de.docx': 'a26363a06e0a544c34cd9b2f2ce07a11b5a8e8eb04365645966b8ea4af482ab8',
    'instructions_part1_en_frontiers_supplement.docx': 'b0648f435072226b17318b66ea771a2c4e5d17b23b8527a279156981807d5b03',
    'closeness_questionnaire_bonn_de.docx': 'dec33171b40b6e3628d5be5356037a3ae0b08dd42219f19f8d8de52d8c26268f',
    'ErfurtExperiment.boxs': '89b1bfa9951ca090cdf2afdce3bbbdb21a983434d3a4992c01bde1843a67cc4a',
    'ingroup_favoritism.do': 'd66b684b45b86d42360a5acf9c9c6e74acc8f5a3a9394962d22d8cde7288a53c',
}
EXPERIMENTS = [('exp1.csv', '1', 'RPD1'), ('exp2.csv', '0', 'RPD2')]   # (file, study1 value, prefix)
# Header of closeness_all.csv, verbatim (Runde 1-3 = before the experiment, after part 1, at the end).
CLOSENESS_HEADER = ['VPN'] + [f'Runde {t}_{label}' for t, labels in (
    (1, ('Uni Bonn bzw.Erfurt/andere Universität', 'Ich selbst/Uni Bonn bzw. Erfurt', 'Ich selbst/andere Universität')),
    (2, ('Uni Bonn bzw. Erfurt/andere Universität', 'Ich selbst/Uni Bonn bzw. Erfurt', 'Ich selbst/andere Universität')),
    (3, (' Uni Bonn bzw. Erfurt/andere Universität', 'Ich selbst/Uni Bonn bzw. Erfurt', 'Ich selbst/andere Universität')))
    for label in labels]


def norm(text):
    return ' '.join(text.split())


def docx_text(path):
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
    paras = [html.unescape(''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', p, flags=re.S)))
             for p in re.findall(r'<w:p[ >].*?</w:p>', xml, flags=re.S)]
    return [norm(p) for p in paras if p.strip()]


def program_text(path):
    """Screen strings of the BoXS program, with HTML tags removed and <br> read as a space."""
    source = path.read_text(encoding='utf-8')
    strings = re.findall(r'display\("(.*?)"(?:\s*\+|\))', source)
    return [norm(re.sub(r'<[^>]+>', ' ', s)) for s in strings]


def verify_text():
    paragraphs = docx_text(ORIGINAL/'instructions_part1_de.docx')
    start = paragraphs.index(S.INSTRUCTIONS[0])
    assert paragraphs[start:start + len(S.INSTRUCTIONS)] == S.INSTRUCTIONS, 'Instructions differ from the document'
    screens = program_text(ORIGINAL/'ErfurtExperiment.boxs')
    for screen in S.SCREENS:
        assert norm(screen) in screens, screen
    questionnaire = ' '.join(docx_text(ORIGINAL/'closeness_questionnaire_bonn_de.docx'))
    for text in (S.CLOSENESS_QUESTION, S.WE.format(uni='Bonn'), S.THEM, S.SELF):
        assert text in questionnaire, text


def read(path, encoding='utf-8'):
    with Path(path).open(encoding=encoding, newline='') as stream:
        return list(csv.DictReader(stream))


def load_sources():
    data = read(ORIGINAL/'data_all_clean.csv')
    with (ORIGINAL/'closeness_all.csv').open(encoding='latin-1', newline='') as stream:
        reader = csv.reader(stream)
        assert next(reader) == CLOSENESS_HEADER
        closeness = {r[0]: r[1:] for r in reader}
    return data, closeness


def participants(data):
    """{vpn: rounds 1-20} in order of first appearance, after checking the derived columns."""
    by_vpn = defaultdict(list)
    for r in data:
        by_vpn[r['vpn']].append(r)
    for vpn, rounds in by_vpn.items():
        assert [int(r['round']) for r in rounds] == list(range(1, 21)), vpn
        total = 0
        for r in rounds:
            action, win, received = int(r['action']), int(r['win']), float(r['pointsrec'])
            assert 0 <= action <= 10 and 0 <= int(r['belief']) <= 10 and received.is_integer() and 0 <= received <= 10
            assert win == 10 - action + 2 * received, (vpn, r['round'])
            total += win; assert int(r['totalwin']) == total, (vpn, r['round'])
            # Derived columns, as in ingroup_favoritism.do
            assert r['part'] == ('1' if int(r['round']) <= 10 else '2')
            assert r['erfurt'] == ('1' if int(vpn) % 100 >= 13 else '0')
            assert r['session'] == str(int(vpn) // 100 + 1)
            first_in = r['condition'] == '1'
            assert r['ingroup'] == ('1' if first_in == (r['part'] == '1') else '0')
        for c in ('condition', 'erfurt', 'study1', 'session'):
            assert len({r[c] for r in rounds}) == 1
    return by_vpn


def build_rows(by_vpn, closeness, study1, prefix):
    rows, position = [], 0
    for vpn, rounds in by_vpn.items():
        position += 1
        first = rounds[0]
        if first['study1'] != study1:
            continue
        uni = 'Erfurt' if first['erfurt'] == '1' else 'Bonn'
        other = 'Bonn' if uni == 'Erfurt' else 'Erfurt'
        person = dict(participant_id=f'{prefix}_{position:03d}', participant_type=f'type_1={uni}',
                      session_id=f"S{first['session']}",
                      treatment='ingroup_first' if first['condition'] == '1' else 'outgroup_first')
        values = closeness[vpn]

        def closeness_rows(stage):
            t = S.CLOSENESS_STAGES[stage]
            out = []
            for i, (name, a, b) in enumerate(S.CLOSENESS_ITEMS):
                value = values[(t - 1) * 3 + i]
                assert value == first[f'{name}{t}'], (vpn, name, t)   # same values in both files
                assert value == '' or value in '1234567'
                out.append(dict(stage=stage, question_id=f'{name}{t}', question=S.closeness_question(a, b, uni),
                                response_set=S.CLOSENESS_OPTIONS, response=value))
            return out

        events = closeness_rows('closeness_before')
        previous = None
        for r in rounds:
            game = int(r['round'])
            partner = f"type_1={uni if r['ingroup'] == '1' else other}"
            events.append(dict(stage='expectation', game=str(game), partner_type=partner, question_id='belief',
                               question=S.EXPECTATION_LABEL, response_set=S.EXPECTATION_OPTIONS, response=r['belief']))
            events.append(dict(stage='transfer', game=str(game), partner_type=partner, question_id='action',
                               question=S.DECISION, response_set=S.DECISION_OPTIONS, response=r['action'],
                               feedback=result(previous)))
            previous = r
            if game == 10:
                events += closeness_rows('closeness_between')
        events.append(dict(stage='result', game='20', partner_type=events[-1]['partner_type'],
                           feedback=result(previous)))
        events += closeness_rows('closeness_end')
        order = 0
        for event in events:
            row = {k: '' for k in FIELDS}; row.update(person); row.update(event)
            if in_prompt_text(row):
                row['response_order'] = str(order); order += 1
            assert list(row) == FIELDS
            rows.append(row)
    return rows


def result(r):
    """Round results shown after a round: own transfer, the partner's transfer, own round income."""
    if r is None:
        return ''
    return f"item_1={r['action']}; partner_{r['round']}_item_1={int(float(r['pointsrec']))}; item_2={r['win']}"


def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    for name, digest in SHA256.items():
        assert hashlib.sha256((ORIGINAL/name).read_bytes()).hexdigest() == digest, name
    verify_text()
    data, closeness = load_sources()
    by_vpn = participants(data)
    assert set(closeness) == set(by_vpn) and len(by_vpn) == 168
    out = HERE/'processed_data'; out.mkdir(exist_ok=True)
    total = 0
    for filename, study1, prefix in EXPERIMENTS:
        rows = build_rows(by_vpn, closeness, study1, prefix)
        with (out/filename).open('w', encoding='utf-8', newline='') as stream:
            w = csv.DictWriter(stream, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
        total += len(rows)
    records = generate()
    print(f'Verified source files, instructions and program screens; wrote {total} rows and {len(records)} records.')
    print(json.dumps(validate(), indent=2))


def check_experiment(filename, study1, prefix, records, by_vpn):
    table = read(HERE/'processed_data'/filename)
    assert list(table[0]) == FIELDS
    source = {}
    for position, (vpn, rounds) in enumerate(by_vpn.items(), 1):
        if rounds[0]['study1'] == study1:
            source[f'{prefix}_{position:03d}'] = rounds
    assert {r['participant_id'] for r in records} == set(source)
    by_pid = defaultdict(list)
    for r in table:
        by_pid[r['participant_id']].append(r)
    lengths, spans = [], 0
    for rec in records:
        pid, text = rec['participant_id'], rec['text']
        rounds, rows = source[pid], by_pid[pid]
        transfers = [r for r in rows if r['stage'] == 'transfer']
        assert [r['response'] for r in transfers] == [r['action'] for r in rounds]
        assert [r['response_order'] for r in transfers] == [str(i) for i in range(20)]
        assert all(r['response_order'] == '' for r in rows if r['stage'] != 'transfer')
        # Each round: the expectation (a guess, marked) and then the transfer (marked).
        answers = re.findall(r'<<([^<>]+)>>', text)
        assert answers == [v for r in rounds for v in (str(int(r['belief'])), r['action'])]
        assert re.findall(r'Sie geben <<(\d+)>> Taler ab\.', text) == [r['action'] for r in rounds]
        assert [m.get('guess', False) for m in rec['event_meta']] == [True, False] * 20
        # Every round's results screen, with the partner's transfer and the round income, after its decision.
        shown = re.findall(r'Ergebnisse\nSie haben (\d+) abgegeben\. Das entspricht einem Betrag von '
                           r'(\d+) Taler\.\nSpieler B hat (\d+) abgegeben\. Das entspricht einem Betrag von (\d+) '
                           r'Taler\.\nIhr Taler-Einkommen aus dieser Runde: (\d+) Taler\.', text)
        assert shown == [(r['action'], str(2 * int(r['action'])), str(int(float(r['pointsrec']))),
                          str(2 * int(float(r['pointsrec']))), r['win']) for r in rounds]
        positions = [m.start() for m in re.finditer(r'\n\nErgebnisse\n', text)]
        assert len(positions) == 20 and 'Ergebnisse der Runde' not in text
        marks = [m.start() for m in re.finditer(r'Sie geben <<', text)]
        assert all(marks[g] < positions[g] < (marks[g + 1] if g < 19 else len(text)) for g in range(20))
        # Each round's expectation is shown, marked, after the previous results and before the transfer; it is
        # also in the expectations field. Closeness stays out of the text, in fields.
        assert [e['answer'] for e in rec['expectations']] == [int(r['belief']) for r in rounds]
        assert [e['game'] for e in rec['expectations']] == list(range(1, 21))
        stated = [m for m in re.finditer(re.escape(S.EXPECTATION) + r' <<(\d+)>> Taler\.\n\n' + re.escape(S.DECISION.replace('Sie nun ein wie viele', 'Sie nun ein, wie viele')), text)]
        assert text.count(S.DECISION.replace('Sie nun ein wie viele', 'Sie nun ein, wie viele')) == 20   # the full question every round
        assert [m.group(1) for m in stated] == [str(int(r['belief'])) for r in rounds]
        assert all((positions[g - 1] if g else 0) < stated[g].start() < marks[g] for g in range(20))
        assert S.CLOSENESS_QUESTION not in text
        for stage, t in S.CLOSENESS_STAGES.items():
            for name, *_ in S.CLOSENESS_ITEMS:
                raw = rounds[0][f'{name}{t}']
                assert rec[stage][name]['answer'] == (int(raw) if raw else None)
        first_in = rounds[0]['condition'] == '1'
        order = [S.ANNOUNCE['1'], S.ANNOUNCE['0']] if first_in else [S.ANNOUNCE['0'], S.ANNOUNCE['1']]
        assert text.index(S.PART1_LABEL) < text.index(order[0]) < positions[9] < text.index('\n\n' + S.PART2_LABEL + '\n\n') \
            < text.index(order[1]) < marks[10]
        assert 'Warten Sie' not in text
        # Each round starts with its number, before its expectation.
        starts = [text.index(f'\n\nRunde {g}\n\n') for g in range(1, 21)]
        assert starts == sorted(starts) and all(starts[g] < stated[g].start() for g in range(20))
        assert text.index(order[1]) < marks[10] and text.index(order[0]) < marks[0]
        for token in (pid, rounds[0]['vpn'], 'ingroup', 'outgroup', 'S' + rounds[0]['session']):
            assert not re.search(rf'\b{re.escape(token)}\b', text), token
        spans += len(answers); lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < 32768
    return {'participants': len(records), 'rows': len(table),
            'rows_by_stage': dict(Counter(r['stage'] for r in table)),
            'by_treatment': dict(Counter(r['metadata']['treatment'] for r in records)),
            'by_lab': dict(Counter(r['metadata']['participant_type'] for r in records)),
            'closeness_values_missing': sum(1 for r in table if r['stage'].startswith('closeness') and not r['response']),
            'marked_spans': spans, 'token_upper_bound_max': max(lengths) + 1}


def validate():
    if not __debug__:
        raise RuntimeError('Assertions required')
    before = (HERE/'prompts.jsonl.zip').read_bytes()
    generate()
    assert (HERE/'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    records = [json.loads(l) for l in
               zipfile.ZipFile(HERE/'prompts.jsonl.zip').read('prompts.jsonl').decode().splitlines()]
    data, _ = load_sources()
    by_vpn = participants(data)
    result = {'status': 'passed'}
    for filename, study1, prefix in EXPERIMENTS:
        mine = [r for r in records if r['experiment'] == GENERATED[filename]]
        result[filename] = check_experiment(filename, study1, prefix, mine, by_vpn)
    assert sum(v['participants'] for k, v in result.items() if k != 'status') == len(records) == 168
    result['archive_reproduces_byte_identical'] = True
    result['jsonl_sha256'] = hashlib.sha256(
        zipfile.ZipFile(HERE/'prompts.jsonl.zip').read('prompts.jsonl')).hexdigest()
    return result


if __name__ == '__main__':
    preprocess()
