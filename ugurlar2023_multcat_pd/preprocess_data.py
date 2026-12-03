"""Verify the source files, write processed_data/exp*.csv (one row per recorded response), generate the
records and check them against the sources. Reads only original_data/ in this study folder; needs pypdf.

The survey prints' embedded font extracts most letters "i" as a NUL character; materials_key() restores
them before paragraphs are compared (ignoring whitespace and line breaks).
"""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile
from pypdf import PdfReader
import generate_prompts as S
from generate_prompts import EXPERIMENTS as GENERATED, FIELDS, generate, in_prompt_text, decision_position

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE/'original_data'
SHA256 = {'experiment3_question_labels.json': 'aba9265b0c198f4f376cde6960ea59e3dde04a1e4c9287c3f0c3f7a804ca9dc4',
    'experiment3_source.csv': '37b371fccf5e927fad12c267fea109363fc98f73c3645c34e5784b67ef6c6e43',
    'Experiment 3 - Materials.pdf': '9c02f0f31584224a4767508bcb4a109b6b134ab9140d9da85c528c30e943a134',
    'experiment2_question_labels.json': '99614ab62973822eac40ceb20016df8352372ca4e413be183a334c9da6f1729a',
    'experiment2_source.csv': '740ec9ea000ac8801d67e2f80e89307774fd8ff71ad6be80baf49d9fca36301d',
    'Experiment 2 - Materials.pdf': '1891478fa9b0ae70713a1d5eb351759fec9834497fe11fc179af2c62128eefa9',
    'Experiment 1 - Materials.pdf': '3230530da7a037fe5c4469e257a889df337d3b19659ac6efd018501de74f4ca3',
    'experiment1_source.csv': '1cce63ebec6f0dbb69455c64b0849bc0ef39611b3fe8f8b1d783a37e361df9f5',
    'experiment1_question_labels.json': '78f430dab4d91e77d9e33620066e7161ad10efaa9c8980b13a7c7378e5149ed0',
}
EXPERIMENTS = [('exp1', 'exp1.csv', 'experiment1', 'UG1'), ('exp2', 'exp2.csv', 'experiment2', 'UG2'), ('exp3', 'exp3.csv', 'experiment3', 'UG3')]
GROUP_NAMES = {'BT': 'Blue Triangles', 'GT': 'Green Triangles', 'GS': 'Green Squares', 'BS': 'Blue Squares'}


def verify_text(exp):
    spec = S.SPECS[exp]
    key = materials_key(ORIGINAL/spec['materials'])
    fixed = (S.INSTRUCTIONS + S.NAVIGATION + [S.FIRST_PART, S.DESCRIPTION[spec['kind']], S.DESCRIPTION_REPEAT[spec['kind']]]
             + S.RULES + [S.CHECK_QUESTION, S.NEXT] + list(S.CHECK_OPTIONS.values()) + S.RETRY_LEAD
             + [S.decision_text(*b[2:]) for b in spec['blocks']])
    if spec['kind'] == 'minimal':
        fixed += S.PREFERENCE_INTRO + [S.SHAPE_QUESTION, S.COLOR_QUESTION, S.GROUP_EXPLANATION]
        fixed += [S.GROUP_LINE.format(group=g) for g in GROUP_NAMES.values()]
    for paragraph in fixed:
        assert matches(paragraph, key), paragraph
    # Each display-order block name precedes its decision text in the print.
    for block, _, partner, quoted, give_to in spec['blocks']:
        start = key.find(squash(f'{block}_Decision'))
        assert start >= 0, block
        next_blocks = [key.find(squash(f'{other[0]}_Decision'), start + 1) for other in spec['blocks']]
        end = min((p for p in next_blocks if p >= 0), default=len(key))
        assert matches(S.decision_text(partner, quoted, give_to), key[start:end]), block
    return key


def ordered(record, prefix, items):
    """Items sorted by their recorded Qualtrics display position (columns prefix + item)."""
    positions = {item: int(record[prefix + item]) for item in items}
    assert sorted(positions.values()) == list(range(1, len(items) + 1)), positions
    return sorted(items, key=positions.get)


def build_rows(exp, source, meta, prefix):
    spec = S.SPECS[exp]
    labels = meta['value_labels']
    rows = []
    for record in source:
        if record['Q27'] != '1' or record[spec['blocks'][0][1]] == '':
            continue
        pid = f"{prefix}_{int(record['source_row']):03d}"
        events = [dict(stage='comprehension', question_id='Q62', question=S.CHECK_QUESTION,
                       response_set=' | '.join(S.CHECK_OPTIONS.values()), response=S.CHECK_OPTIONS[record['Q62']])]
        if record['Q62'] != S.CHECK_CORRECT:
            assert record['Q65'] in S.CHECK_OPTIONS
            events.append(dict(stage='comprehension_retry', question_id='Q65', question=S.CHECK_QUESTION,
                               response_set=' | '.join(S.CHECK_OPTIONS.values()), response=S.CHECK_OPTIONS[record['Q65']]))
        else:
            assert record['Q65'] == ''
        own = ''
        if spec['kind'] == 'minimal':
            shapes = [S.SHAPES[c] for c in ordered(record, 'own_shape_DO_', ['1', '2'])]
            colors = [S.COLORS[c] for c in ordered(record, 'own_color_DO_', ['1', '2'])]
            events.append(dict(stage='preferences', question_id='own_shape', question=S.SHAPE_QUESTION,
                               response_set=' | '.join(shapes), response=S.SHAPES[record['own_shape']]))
            events.append(dict(stage='preferences', question_id='own_color', question=S.COLOR_QUESTION,
                               response_set=' | '.join(colors), response=S.COLORS[record['own_color']]))
            own = f"{S.COLORS[record['own_color']]} {S.SHAPES[record['own_shape']].title()}s"
        blocks = {b[0]: b for b in spec['blocks']}
        for i, block in enumerate(ordered(record, 'FL_12_DO_', [f'{b}_Decision' for b in blocks]), 1):
            _, column, partner, quoted, give_to = blocks[block[:-len('_Decision')]]
            give = int(record[column]); assert 0 <= give <= 50
            group = GROUP_NAMES[column.split('_')[1]]
            events.append(dict(stage='decision', game=str(i), question_id=column,
                               question=S.decision_text(partner, quoted, give_to), response_set=S.DECISION_OPTIONS,
                               response=str(give), partner_type=group))
        # Questionnaire after the decisions (closeness to each group): fields, not text.
        for code, group in GROUP_NAMES.items():
            column = f'Closeness_{code}'
            events.append(dict(stage='closeness', question_id=column,
                               question=' '.join(str(meta['labels'][column]).split()),
                               response_set='pictures 1 to 7 (overlapping circles; images not available)',
                               response=record[column], partner_type=group))
        person = dict(participant_id=pid,
                      session_status='complete' if record['Finished'] == '1' else 'incomplete', participant_type=own,
                      duration=record['Duration (in seconds)'], age=record['age'],
                      gender=labels['gender'].get(record['gender'], ''),
                      education=labels['Education'].get(record['Education'], ''),
                      country_of_residence=labels['Residency'].get(record['Residency'], ''))
        game_responses = 0
        for event in events:
            row = {k: '' for k in FIELDS}; row.update(person); row.update(event)
            if in_prompt_text(row):  # only game responses are ordered
                row['response_order'] = game_responses; game_responses += 1
            for field in ('participant_type', 'partner_type'):
                row[field] = S.type_value(row[field])
            assert list(row) == FIELDS
            rows.append(row)
    return rows




def preprocess():
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    for name, digest in SHA256.items():
        assert hashlib.sha256((ORIGINAL/name).read_bytes()).hexdigest() == digest, name
    out = HERE/'processed_data'; out.mkdir(exist_ok=True)
    total = 0
    for exp, filename, stem, prefix in EXPERIMENTS:
        key = verify_text(exp)
        meta = json.loads((ORIGINAL/f'{stem}_question_labels.json').read_text(encoding='utf-8'))
        for _, column, partner, _, _ in S.SPECS[exp]['blocks']:
            assert partner in ' '.join(str(meta['labels'][column]).split()), column
        if exp != 'exp1':
            # Questionnaire wording, cleaned of export artifacts, must be the printed wording.
            for col, label in meta['labels'].items():
                if col.startswith(('Belief_', 'Closeness_')) or col.endswith(('_closeness', '_closness')):
                    assert matches(clean_label(label), key), col
        with (ORIGINAL/f'{stem}_source.csv').open(encoding='utf-8', newline='') as stream:
            source = list(csv.DictReader(stream))
        fields = FIELDS if exp == 'exp1' else FIELDS + EXTRA_FIELDS
        rows = build_rows(exp, source, meta, prefix) if exp == 'exp1' else build_profile_rows(exp, source, meta, prefix, fields)
        with (out/filename).open('w', encoding='utf-8', newline='') as stream:
            w = csv.DictWriter(stream, fieldnames=fields); w.writeheader(); w.writerows(rows)
        total += len(rows)
    records = generate()
    print(f'Verified source files and survey prints; wrote {total} rows and {len(records)} records.')
    # Check the export against the source files and that regeneration is byte-identical.
    print(json.dumps(validate(), indent=2))


def squash(text):
    """Comparison key: ligatures expanded, all whitespace removed."""
    text = text.replace('ﬁ', 'fi').replace('ﬂ', 'fl')
    return re.sub(r'\s+', '', text)


def materials_key(path):
    pages = [p.extract_text() or '' for p in PdfReader(path).pages]
    text = '\n'.join(pages).replace('\x00', 'i')
    text = re.sub(r'(?m)^\d+\.\d+\.\d+ \d+:\d+ Qualtr ?cs Survey Software$', '', text)
    text = re.sub(r'(?m)^https://\S.*$', '', text)
    return squash(text)


def matches(paragraph, key, max_pieces=3):
    """True when the paragraph occurs in the print, possibly split by a page break or interleaved
    answer options into at most max_pieces consecutive pieces, in order."""
    rest, pos = squash(paragraph), 0
    if rest in key:
        return True
    for _ in range(max_pieces):
        if not rest:
            return True
        cut = len(rest)
        while cut >= 15 and key.find(rest[:cut], pos) < 0:
            cut -= 1
        if cut < 15:
            return False
        pos = key.find(rest[:cut], pos) + cut
        rest = rest[cut:]
    return not rest


EXTRA_FIELDS = []


def included(record, spec):
    return record['Q27'] == '1' and any(record[b[1]] != '' for b in spec['blocks'])


def clean_label(label):
    """Participant-facing wording of an SPSS question label: drops the Qualtrics spacer dots, the slider's
    item suffix (" - 1") and leaked page CSS (".Skin ..."). preprocess() checks the result against the print."""
    text = ' '.join(str(label).split())
    text = re.sub(r'^\.{3,}\s*', '', text)
    text = re.sub(r'\s*\.Skin .*$', '', text)
    return re.sub(r' - 1$', '', text)


def build_profile_rows(exp, source, meta, prefix, fields):
    spec = S.SPECS[exp]
    groups = spec['groups']
    rows = []
    for r in source:
        if not included(r, spec):
            continue
        pid = f"{prefix}_{int(r['source_row']):03d}"
        own_code = spec['own_groups'].get(r['Group'])
        own = groups.get(own_code, '')
        person = dict(participant_id=pid,
                      session_status='complete' if r['Finished'] == '1' else 'incomplete', participant_type=own,
                      duration=r['Duration (in seconds)'], age=r['age'])
        for dest, col in [('gender','gender'),('education','Education'),('country_of_residence','Residency')]:
            person[dest] = meta['value_labels'][col].get(r[col], '')
        events = []
        if r['Q62']:
            events.append(dict(stage='comprehension', question_id='Q62', question=S.CHECK_QUESTION,
                               response_set=' | '.join(S.CHECK_OPTIONS.values()), response=S.CHECK_OPTIONS[r['Q62']]))
            if r['Q62'] != S.CHECK_CORRECT:
                assert r['Q65'] in S.CHECK_OPTIONS
                events.append(dict(stage='comprehension_retry', question_id='Q65', question=S.CHECK_QUESTION,
                                   response_set=' | '.join(S.CHECK_OPTIONS.values()), response=S.CHECK_OPTIONS[r['Q65']]))
            else:
                assert not r['Q65']
        else:
            assert not r['Q65']
        observed = [b for b in spec['blocks'] if r[b[1]]]
        verified = all(r[f'FL_12_DO_{b[0]}_Decision'] for b in observed)
        if verified:
            positions = [int(r[f'FL_12_DO_{b[0]}_Decision']) for b in observed]
            assert len(set(positions)) == len(positions) and all(1 <= v <= 4 for v in positions)
            observed.sort(key=lambda b: int(r[f'FL_12_DO_{b[0]}_Decision']))
        else:
            assert len(observed) == 1, 'Cannot order multiple decisions without display data'
        for b in observed:
            block, col, partner, quoted, give_to = b
            code = col.split('_')[1]
            give = int(r[col]); assert 0 <= give <= 50
            events.append(dict(stage='decision', game=r[f'FL_12_DO_{block}_Decision'] if verified else 'unknown',
                question_id=col, question=S.decision_text(partner, quoted, give_to), response_set=S.DECISION_OPTIONS,
                response=str(give), partner_type=partner))
        # Questionnaire order below is storage order only; never rendered as a chronology.
        for phase, cols in [('expectations',[f'Belief_{c}_1' for c in groups]),
                            ('closeness',[f'Closeness_{c}' for c in groups]),
                            ('group_closeness',['political_closeness','ethnic_closness' if exp == 'exp2' else 'religious_closness'])]:
            for col in cols:
                if col not in r:
                    continue
                code = col.split('_')[1] if phase != 'group_closeness' else None
                events.append(dict(stage=phase, question_id=col,
                    question=clean_label(meta['labels'][col]), response=r[col], partner_type=groups.get(code,''),
                    response_set='0 to 50 cents' if phase == 'expectations' else 'source picture code; images not reconstructed'))
        game_responses = 0
        for e in events:
            row = dict.fromkeys(fields,''); row.update(person); row.update(e)
            if in_prompt_text(row):  # only game responses are ordered
                row['response_order'] = game_responses; game_responses += 1
            for field in ('participant_type', 'partner_type'):
                row[field] = S.type_value(row[field])
            rows.append(row)
    return rows


EXPECTED = {'exp3': (299,299,1192,50,0), 'exp2': (504,502,2004,93,1)}


def check_profile(exp, source, table, records):
    spec=S.SPECS[exp]
    assert list(table[0]) == FIELDS + EXTRA_FIELDS
    selected=[s for s in source if included(s,spec)]
    prefix='UG'+exp[-1]
    sources={f"{prefix}_{int(s['source_row']):03d}":s for s in selected}
    assert {r['participant_id'] for r in records} == set(sources)
    assert {r['participant_id'] for r in table} == set(sources)
    counts=Counter(); conditions=Counter(); own_counts=Counter(); lengths=[]
    for rec in records:
        pid=rec['participant_id']; s=sources[pid]; text=rec['text']
        rows=[r for r in table if r['participant_id']==pid]
        decisions=[r for r in rows if r['stage'] == 'decision']
        assert [r['response_order'] for r in decisions] == [str(i) for i in range(len(decisions))]
        assert not any(r['response_order'] for r in rows if r['stage'] != 'decision')
        observed=[b for b in spec['blocks'] if s[b[1]]]
        verified=all(s[f'FL_12_DO_{b[0]}_Decision'] for b in observed)
        if verified:
            observed.sort(key=lambda b:int(s[f'FL_12_DO_{b[0]}_Decision']))
            assert sorted(int(s[f'FL_12_DO_{b[0]}_Decision']) for b in spec['blocks'])==list(range(1,5))
        else:
            assert len(observed)==1 and not s['Q62'] and not s['Q65']
        assert [r['question_id'] for r in decisions] == [b[1] for b in observed]
        assert re.findall(r'You give <<(\d+)>> cents?\.',text)==[s[b[1]] for b in observed]
        positions=[text.index(S.shown_decision_text(*b[2:])) for b in observed]
        assert positions==sorted(positions)
        assert S.NEXT not in text and not any(n in text for n in S.NAVIGATION)
        answers=[]
        if s['Q62']:
            answers.append(S.CHECK_OPTIONS[s['Q62']])
            if s['Q62']!=S.CHECK_CORRECT:
                answers.append(S.CHECK_OPTIONS[s['Q65']]); counts['retries']+=1
        assert [c['answer'] for c in rec['comprehension']]==answers
        assert re.findall(r'<<([^<>]+)>>',text)==[s[b[1]] for b in observed]
        assert text.count('<<')==text.count('>>')==len(observed)
        assert S.CHECK_QUESTION not in text and S.RETRY_LEAD[0] not in text
        own_code=spec['own_groups'].get(s['Group']); own=spec['groups'].get(own_code)
        assert all(r['participant_type'] == S.type_value(own) for r in rows)
        assert rec['metadata']['participant_type']==(S.type_value(own) if own else None)
        own_counts[own or 'unknown']+=1
        if own:
            a,pol=own.split(' and ')
            assert {'1':'liberal','2':'conservative'}[s['own_political']]==pol
            amap={'1':'black','2':'white'} if exp=='exp2' else {'1':'Christian','2':'atheist'}
            assert amap[s['own_'+spec['dimension']]]==a
            assert s[f'Contribution_{own_code}_1']==s['ingroup']
            opposite=next(c for c,g in spec['groups'].items() if all(x!=y for x,y in zip(g.split(' and '),own.split(' and '))))
            assert s[f'Contribution_{opposite}_1']==s['outgroup']
        for d,b in zip(decisions,observed):
            assert d['response']==s[b[1]]
            assert d['partner_type']==S.type_value(b[2])
            shared=[dim for dim,x,y in zip((spec['dimension'],'politics'),own.split(' and '),b[2].split(' and ')) if x==y] if own else None
            conditions[{2:'ingroup',0:'outgroup'}.get(len(shared),'shares 1 of 2') if own else 'unknown']+=1
            assert decision_position(d)==(int(s[f'FL_12_DO_{b[0]}_Decision']) if verified else None)
        for phase,output in [('closeness','closeness'),('expectations','expected_amount_cents')]:
            for code,group in spec['groups'].items():
                col=f'Closeness_{code}' if phase=='closeness' else f'Belief_{code}_1'
                q=next(r for r in rows if r['question_id']==col)
                assert q['partner_type'] == S.type_value(group)
                got=rec[output][group]
                assert got['answer']==(int(s[col]) if s[col] else None)
                assert (got['question'],got['options'])==(q['question'],q['response_set'])
                assert q['response']==s[col] and not in_prompt_text(q)
                assert q['question'] not in text
        assert rec['questionnaire_text'].count('\n- ')==sum(r['stage'] in S.QUESTIONNAIRE_STAGES for r in rows)
        for col,got in rec['group_closeness_source_codes'].items():
            q=next(r for r in rows if r['question_id']==col)
            assert got['answer']==(s[col] or None) and (got['question'],got['options'])==(q['question'],q['response_set'])
        designation='fragment' if not verified else 'full session'
        assert rec['metadata']['session_designation']==designation
        assert rec['metadata']['training_allowed'] and rec['metadata']['publication_allowed']
        counts['fragments']+=not verified; counts['decisions']+=len(observed)
        lengths.append(len(text.encode('utf8'))+1)
    expected=EXPECTED[exp]
    assert (len(source),len(records),counts['decisions'],counts['retries'],counts['fragments'])==expected
    assert max(lengths)<32768
    return dict(source_rows=len(source),participants=len(records),excluded_without_decisions=len(source)-len(records),
                rows=len(table),**counts,participants_by_author_group=dict(own_counts),decisions_by_overlap=dict(conditions),
                token_upper_bound_max=max(lengths),source_values_order_and_conditions_checked=True)


def read_csv(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def check_experiment(exp, filename, stem, prefix, records):
    spec = S.SPECS[exp]
    source = read_csv(HERE/f'original_data/{stem}_source.csv')
    table = read_csv(HERE/'processed_data'/filename)
    if exp != 'exp1':
        return check_profile(exp, source, table, records)
    assert list(table[0]) == FIELDS
    included = [r for r in source if r['Q27'] == '1' and r[spec['blocks'][0][1]] != '']
    src = {f"{prefix}_{int(r['source_row']):03d}": r for r in included}
    assert {r['participant_id'] for r in records} == set(src)
    by_pid = {}
    for r in table:
        by_pid.setdefault(r['participant_id'], []).append(r)
    lengths, spans, retries = [], 0, 0
    for rec in records:
        pid, text = rec['participant_id'], rec['text']
        s, rows = src[pid], by_pid[pid]
        own = f"{S.COLORS[s['own_color']]} {S.SHAPES[s['own_shape']].title()}s"
        assert all(r['participant_type'] == S.type_value(own) for r in rows)
        for row in rows:
            if row['stage'] in ('decision', 'closeness'):
                group = GROUP_NAMES[row['question_id'].split('_')[1]]
                assert row['partner_type'] == S.type_value(group)
        decisions = [r for r in rows if r['stage'] == 'decision']
        blocks = {b[1]: b[0] for b in spec['blocks']}
        assert all(r['game'] == s[f"FL_12_DO_{blocks[r['question_id']]}_Decision"] for r in decisions)
        # Decisions: source values, in the recorded display order.
        order = sorted(spec['blocks'], key=lambda b: int(s[f'FL_12_DO_{b[0]}_Decision']))
        expected_gives = [s[b[1]] for b in order]
        assert re.findall(r'You give <<(\d+)>> cents?\.', text) == expected_gives
        positions = [text.index(S.shown_decision_text(*b[2:])) for b in order]
        assert positions == sorted(positions)
        assert all(S.decision_text(*b[2:]) in text for b in order)
        assert S.NEXT not in text and not any(n in text for n in S.NAVIGATION)
        # The two preference answers precede the group they produce, unmarked, with the options as displayed.
        prefs = [r for r in rows if r['stage'] == 'preferences']
        shown = [f"{r['question']} Options: {r['response_set'].replace(' | ', '; ')}. You chose {r['response']}."
                 for r in prefs]
        positions = [text.index(line) for line in shown] + [text.index(S.GROUP_LINE.format(group=own))]
        assert positions == sorted(positions)
        retry = s['Q62'] != S.CHECK_CORRECT
        assert rec['metadata']['comprehension_retry'] == retry
        assert S.CHECK_QUESTION not in text and S.RETRY_LEAD[0] not in text
        retries += retry
        answers = re.findall(r'<<([^<>]+)>>', text)
        expected = [S.CHECK_OPTIONS[s['Q62']]] + ([S.CHECK_OPTIONS[s['Q65']]] if retry else [])
        assert [c['answer'] for c in rec['comprehension']] == expected
        assert [c['answer'] for c in rec['preferences']] == [S.SHAPES[s['own_shape']], S.COLORS[s['own_color']]]
        assert answers == expected_gives
        game = [r for r in rows if in_prompt_text(r)]
        assert [r['response_order'] for r in game] == [str(i) for i in range(len(game))]
        assert not any(r['response_order'] for r in rows if r not in game)
        assert text.count('<<') == text.count('>>') == len(game)
        for code, group in GROUP_NAMES.items():
            raw = s[f'Closeness_{code}']
            got = rec['closeness'][group]
            q = next(r for r in rows if r['question_id'] == f'Closeness_{code}')
            assert got['answer'] == (int(raw) if raw else None)
            assert (got['question'], got['options']) == (q['question'], q['response_set'])
        assert rec['questionnaire_text'].count('\n- ') == sum(r['stage'] in S.QUESTIONNAIRE_STAGES for r in rows)
        for token in (pid, 'Q62', 'Contribution_', 'Closeness_', 'ingroup', 'outgroup'):
            assert token not in text
        spans += len(answers); lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < 32768
    return {'source_rows': len(source), 'participants': len(records), 'excluded_rows': len(source) - len(included),
            'rows': len(table), 'rows_by_stage': dict(Counter(r['stage'].split('_')[0] for r in table)),
            'participants_with_comprehension_retry': retries, 'marked_spans': spans,
            'token_upper_bound_max': max(lengths) + 1}


def validate():
    if not __debug__:
        raise RuntimeError('Assertions required')
    before = (HERE/'prompts.jsonl.zip').read_bytes()
    generate()
    assert (HERE/'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    records = [json.loads(l) for l in zipfile.ZipFile(HERE/'prompts.jsonl.zip').read('prompts.jsonl').decode().splitlines()]
    result = {'status': 'passed'}
    for exp, filename, stem, prefix in EXPERIMENTS:
        mine = [r for r in records if r['experiment'] == GENERATED[filename][0]]
        result[filename] = check_experiment(exp, filename, stem, prefix, mine)
    assert sum(v['participants'] for k, v in result.items() if k != 'status') == len(records)
    result['archive_reproduces_byte_identical'] = True
    result['jsonl_sha256'] = hashlib.sha256(zipfile.ZipFile(HERE/'prompts.jsonl.zip').read('prompts.jsonl')).hexdigest()
    return result


if __name__ == '__main__':
    preprocess()
