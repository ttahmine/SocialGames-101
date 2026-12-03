"""Verify the source files, write processed_data/exp1.csv (Study 1b) and exp2.csv (Study 1a), one row per
recorded response, generate the records and check them against the sources.
Standard library only; reads only original_data/ in this study folder.
"""
from collections import Counter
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
SHA256 = {'study1a_source.csv': '54fa7768247775e894114819123b3373ff2f44434f92127990b12ada702e5a82',
          'study1a_question_labels.json': '5579db9b5ca72585ae6abed3cb1236839ab5a18cf0ecad0d9bbec78afeaab6e3',
          'study1b_source.csv': '3fea77cf02ad87e7260d9ceba04ccc17084d41a25a51bba8f2de2e789c487d10', 'study1b_question_labels.json': '1454eca1b9dc3f722377e72f7e42f448f590fbe030cd88752800197919250c64',
          'survey.docx': 'de4968dd7303692a6dbc4bb07372b708251f5bb55509c5700005c4cbaa51b0e1'}
GENDER = {'1': 'Female', '2': 'Male', '3': 'Other'}
RESIDENCY = {'1': 'United States', '2': 'Other'}


def verify_text():
    survey = survey_text(ORIGINAL/'survey.docx')
    fixed = (S.INSTRUCTIONS + S.NAVIGATION + [p for p in S.RULES if p != '{preferences}'] + [S.PREFERENCES_FIRST,
             S.PREFERENCES_REPEAT, S.CHECK_QUESTION, S.GROUP_EXPLANATION, S.NEXT] + S.RETRY_LEAD
             + S.PREFERENCE_INTRO + list(S.CHECK_OPTIONS.values()) + [q for _, q, _ in S.PREFERENCE_QUESTIONS])
    fixed += [S.GROUP_LINE.format(group=g) for g in S.GROUPS]
    fixed += [S.decision_text(g) for g in S.GROUPS] + [S.CLOSENESS_QUESTION, S.NORM_QUESTION]
    fixed += list(S.NORM_SCALE.values())
    for paragraph in fixed:
        assert paragraph in survey, paragraph
    # Decision blocks follow the consent branch in this fixed order; the later randomizer
    # (BlockRandomizer: 2) holds the closeness and expectation branches.
    flow = survey[:survey.index('Start of Block: Informed Consent')]
    positions = [flow.index(f'Standard: {g.replace(" ", "")[:-1]}_Decision') for g in S.GROUPS]
    assert positions == sorted(positions)
    assert flow.index('BlockRandomizer: 2') > positions[-1] and 'BlockRandomizer: 8' in flow


EXPERIMENTS = [('exp1.csv', 'study1b', 'MC1B'), ('exp2.csv', 'study1a', 'MC1A')]


def build_rows(source, meta, prefix):
    residency = meta.get('residency_labels', RESIDENCY)
    rows = []
    for record in source:
        decisions = [record[c] for _, c in S.DECISIONS]
        if record['Q27'] != '1' or not any(decisions):
            continue  # declined consent or left before the decisions
        assert all(decisions), 'Partial decision sequences are not expected in this export'
        pid = f"{prefix}_{int(record['source_row']):03d}"
        shape, color, texture = (record['own_shape'], record['own_color'], record['own_texture'])
        own = f'{S.COLORS[color]} {S.TEXTURES[texture]} {S.SHAPES[shape]}s'
        person = dict(participant_id=pid,
                      session_status='complete' if record['Finished'] == '1' else 'incomplete',
                      participant_type=own, duration=record['Duration (in seconds)'], age=record['age'],
                      gender=GENDER.get(record['gender'], ''),
                      education=meta['education_labels'].get(record['Education'], ''),
                      country_of_residence=residency.get(record['Residency'], ''))
        events = [dict(stage='comprehension', question_id='Q62', question=S.CHECK_QUESTION,
                       response_set=' | '.join(S.CHECK_OPTIONS.values()), response=S.CHECK_OPTIONS[record['Q62']])]
        if record['Q62'] != S.CHECK_CORRECT:
            assert record['Q65'] in S.CHECK_OPTIONS, 'The repeat question is shown after an incorrect answer'
            events.append(dict(stage='comprehension_retry', question_id='Q65', question=S.CHECK_QUESTION,
                               response_set=' | '.join(S.CHECK_OPTIONS.values()),
                               response=S.CHECK_OPTIONS[record['Q65']]))
        else:
            assert record['Q65'] == ''
        for qid, question, options in S.PREFERENCE_QUESTIONS:
            events.append(dict(stage='preferences', question_id=qid, question=question,
                               response_set=' | '.join(options.values()), response=options[record[qid]]))
        for i, (group, column) in enumerate(S.DECISIONS, 1):
            give = int(record[column]); assert 0 <= give <= 50
            events.append(dict(stage='decision', game=str(i), question_id=column,
                               question=S.decision_text(group),
                               response_set=S.DECISION_OPTIONS, response=str(give),
                               partner_type=group))
        # Questionnaire rows in survey-export order (their presentation order is not recorded).
        for phase, _, column, group, question, options, labels in S.QUESTIONNAIRE:
            value = record[column]
            if question is None:
                question = ' '.join(meta['labels'][column].split())
                assert f'from "{group[:-1]}"' in question, column
            else:
                assert ' '.join(meta['labels'][column].split()).startswith(question.rsplit(' - ', 1)[0]), column
            if labels is not None:
                assert value == '' or value in labels; value = labels.get(value, '')
            else:
                assert value == '' or (value.isdigit() and 0 <= int(value) <= 50), (column, value)
            events.append(dict(stage=phase, question_id=column, question=question,
                               response_set=options, response=value, partner_type=group))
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
    verify_text()
    out = HERE/'processed_data'; out.mkdir(exist_ok=True)
    total = 0
    for filename, study, prefix in EXPERIMENTS:
        meta = json.loads((ORIGINAL/f'{study}_question_labels.json').read_text(encoding='utf-8'))
        for group, column in S.DECISIONS:
            assert f'member of {group}' in ' '.join(meta['labels'][column].split()), column
        with (ORIGINAL/f'{study}_source.csv').open(encoding='utf-8', newline='') as stream:
            source = list(csv.DictReader(stream))
        rows = build_rows(source, meta, prefix)
        with (out/filename).open('w', encoding='utf-8', newline='') as stream:
            w = csv.DictWriter(stream, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
        total += len(rows)
    records = generate()
    print(f'Verified source files and survey text; wrote {total} rows and {len(records)} records.')
    # Check the export against the source files and that regeneration is byte-identical.
    print(json.dumps(validate(), indent=2))


def survey_text(path):
    """Normalized survey export text, with Word-markup fragments that leaked into the export removed."""
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
    paras = [html.unescape(''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', p, flags=re.S)))
             for p in re.findall(r'<w:p[ >].*?</w:p>', xml, flags=re.S)]
    text = ' '.join(paras)
    text = re.sub(r'</w:r>.*?<w:t[^>]*>', ' ', text)
    text = re.sub(r'\(\d\)', ' ', text)        # option codes such as "(1)"
    return ' '.join(text.split())


def read_csv(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def check_experiment(filename, study, prefix, records):
    source = read_csv(HERE/f'original_data/{study}_source.csv')
    table = read_csv(HERE/'processed_data'/filename)
    assert list(table[0]) == FIELDS
    included = [r for r in source if r['Q27'] == '1' and r['Contribution_BT_2'] != '']
    src = {f"{prefix}_{int(r['source_row']):03d}": r for r in included}
    assert {r['participant_id'] for r in records} == set(src)
    by_pid = {}
    for r in table:
        by_pid.setdefault(r['participant_id'], []).append(r)
    lengths, spans, retries, q_values, q_blank = [], 0, 0, 0, 0
    for rec in records:
        pid, text = rec['participant_id'], rec['text']
        s, rows = src[pid], by_pid[pid]
        own = f"{S.COLORS[s['own_color']]} {S.TEXTURES[s['own_texture']]} {S.SHAPES[s['own_shape']]}s"
        assert all(r['participant_type'] == S.type_value(own) for r in rows)
        partners = {column: group for group, column in S.DECISIONS}
        partners.update({column: group for _, _, column, group, *_ in S.QUESTIONNAIRE})
        for row in rows:
            assert row['partner_type'] == S.type_value(partners.get(row['question_id'], ''))
        assert [(r['question_id'], int(r['game'])) for r in rows if r['stage'] == 'decision'] == [
            (column, position) for position, (_, column) in enumerate(S.DECISIONS, 1)]
        decisions = [r for r in rows if r['stage'] == 'decision']
        assert [r['response_order'] for r in decisions] == [str(i) for i in range(8)]
        assert all(r['response_order'] == '' for r in rows if r['stage'] != 'decision')
        gives = [int(r['response']) for r in decisions]
        assert gives == [int(s[c]) for _, c in S.DECISIONS]
        assert re.findall(r'You give <<(\d+)>> cents?\.', text) == [str(g) for g in gives]
        retry = s['Q62'] != S.CHECK_CORRECT
        assert rec['metadata']['comprehension_retry'] == retry
        retries += retry
        # Comprehension and preference answers are fields, not game responses in the text.
        checks = [S.CHECK_OPTIONS[s['Q62']]] + ([S.CHECK_OPTIONS[s['Q65']]] if retry else [])
        assert [c['answer'] for c in rec['comprehension']] == checks
        assert [p['answer'] for p in rec['preferences']] == [opts[s[q]] for q, _, opts in S.PREFERENCE_QUESTIONS]
        assert S.CHECK_QUESTION not in text and S.RETRY_LEAD[0] not in text
        answers = re.findall(r'<<([^<>]+)>>', text)
        assert answers == [str(g) for g in gives]
        game = [r for r in rows if in_prompt_text(r)]
        assert text.count('<<') == text.count('>>') == len(game)
        # Questionnaire answers: fields only, verbatim (labels for the norm scale), one per group.
        for phase, field, column, group, *_ , labels in S.QUESTIONNAIRE:
            raw = s[column]
            want = None if raw == '' else (labels[raw] if labels else int(raw))
            got = rec[field][group]
            assert got['answer'] == want, (pid, column)
            row = next(r for r in rows if r['question_id'] == column)
            assert (got['question'], got['options']) == (row['question'], row['response_set']), (pid, column)
            q_values += 1; q_blank += raw == ''
        # The readable summary lists every questionnaire item once, outside the text.
        assert rec['questionnaire_text'].count('\n- ') == sum(r['stage'] in S.QUESTIONNAIRE_STAGES for r in rows)
        assert rec['questionnaire_text'] not in text
        assert rec['metadata']['session_designation'] == 'full session'
        for r in rows:
            if not in_prompt_text(r) and r['stage'] not in S.SHOWN_STAGES:
                assert r['question'] not in text
        # The three preference answers precede the group they produce, unmarked, in survey order.
        group_line = S.GROUP_LINE.format(group=S.type_label(rows[0]['participant_type']))
        shown = [f"{q} Options: {' | '.join(opts.values()).replace(' | ', '; ')}. You chose {opts[s[c]]}."
                 for c, q, opts in S.PREFERENCE_QUESTIONS]
        positions = [text.index(line) for line in shown] + [text.index(group_line)]
        assert positions == sorted(positions)
        # Decisions: the verbatim question, in full each time; no "next" screen after the last one.
        positions = [text.index(S.shown_decision_text(g)) for g in S.GROUPS]
        assert positions == sorted(positions)
        assert all(text.count(S.decision_text(g)) == 1 for g in S.GROUPS)
        assert S.NEXT not in text and not any(n in text for n in S.NAVIGATION)
        for token in (pid, 'Q62', 'Contribution_BT', 'ingroup', 'outgroup'):
            assert token not in text
        spans += len(answers); lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < 32768
    return {'source_rows': len(source), 'participants': len(records),
            'excluded_rows': len(source) - len(included), 'rows': len(table),
            'rows_by_stage': dict(Counter(r['stage'].split('_')[0] for r in table)),
            'participants_with_comprehension_retry': retries, 'marked_spans': spans,
            'questionnaire_values_in_fields': q_values, 'questionnaire_values_not_answered': q_blank,
            'questionnaire_values_in_text': 0, 'token_upper_bound_max': max(lengths) + 1}


def validate():
    if not __debug__:
        raise RuntimeError('Assertions required')
    before = (HERE/'prompts.jsonl.zip').read_bytes()
    generate()
    assert (HERE/'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    records = [json.loads(l) for l in zipfile.ZipFile(HERE/'prompts.jsonl.zip').read('prompts.jsonl').decode().splitlines()]
    result = {'status': 'passed'}
    for filename, study, prefix in EXPERIMENTS:
        mine = [r for r in records if r['experiment'] == GENERATED[filename]]
        result[filename] = check_experiment(filename, study, prefix, mine)
    assert sum(v['participants'] for k, v in result.items() if k != 'status') == len(records)
    result['archive_reproduces_byte_identical'] = True
    result['jsonl_sha256'] = hashlib.sha256(zipfile.ZipFile(HERE/'prompts.jsonl.zip').read('prompts.jsonl')).hexdigest()
    return result


if __name__ == '__main__':
    preprocess()
