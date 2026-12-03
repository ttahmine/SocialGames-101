"""Verify the redistributed source files, produce processed CSVs for every supported participant
(exp1.csv: Study 2b; exp2.csv: Study 3; exp3.csv: Study 1; exp4.csv: Study 2a; exp5.csv: Study 4;
exp6.csv: Study 2b third-party punishers), generate the records and check them against the sources.
Reads only original_data/ in this study folder.
"""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
from pypdf import PdfReader
import re
import zipfile
from generate_prompts import (AUTHORITY, BLOCKS, CHECK_SCALE, EMOTIONS, EMOTION_ORDER, ESTIMATES, EXPERIMENT,
                             FEELINGS, FEELING_SCALE, FIELDS, FREE_ENTRY, TEXT_STAGES, INTRO_PARAGRAPHS,
                             MESSAGES, MESSAGE_LEAD, OPTIONS, POST_FIELDS, PREFACE, QUESTIONNAIRE_FIELDS,
                             QUESTIONS, REMINDER_PARAGRAPHS, ROUND_ONE_PARAGRAPHS, ROUND_TWO_DECISION,
                             ROUND_TWO_PARAGRAPHS, S3_ALLOCATION_OPTIONS, S3_BLOCKS, S3_COMPREHENSION_OPTIONS,
                             S3_DEDUCTION_OPTIONS, S3_DEMOGRAPHICS, S3_EXPERIMENT,
                             S3_FIELDS, S3_TEXT_STAGES, S3_LABELS, S3_read_conditions, S3_MESSAGES, S3_MESSAGE_LEAD,
                             S3_PREFIX, S3_PUNISHMENT, S3_PUNISHMENT_PARAGRAPHS, S3_ROUND_ONE_PARAGRAPHS,
                             S3_SHA256, S3_SOURCE, S3_SOURCE_ROWS, allocation, choice, generate, normalize, game_of, questionnaire_block,
                             participant_fields, read_csv, split_session,
                             S1_ALLOCATION_COLUMNS, S1_COMPREHENSION, S1_CONDITION_COLUMNS, S1_CONDITION_VALUES,
                             S1_DEMOGRAPHICS, S1_ESTIMATE_BLOCKS, S1_EXPERIMENT, S1_FEELING_ORDER, S1_FEELINGS,
                             S1_FIELDS, S1_LABELS, S1_MESSAGES, S1_PREFIX, S1_ROUND_ONE_PARAGRAPHS, S1_SAV,
                             S1_SHA256, S1_SOURCE, S1_SOURCE_ROWS, S1_TEXT_STAGES, S1_ESTIMATES, TRUST_SCALE,
                             SUFFICIENT_SCALE, S1_questionnaire_fields,
                             S2A_DEDUCTION_OPTIONS, S2A_EXPERIMENT, S2A_FIELDS, S2A_LABELS, S2A_MESSAGES, S2A_PREFIX,
                             S2A_PUNISHMENT, S2A_PUNISHMENT_PARAGRAPHS, S2A_ROUND_ONE_PARAGRAPHS, S2A_SAV,
                             S2A_SHA256, S2A_SOURCE, S2A_SOURCE_ROWS, S2A_TEXT_STAGES,
                             S4_ALLOCATION_COLUMNS, S4_CONDITION_COLUMNS, S4_EXPERIMENT, S4_FIELDS, S4_INTRO_PARAGRAPHS,
                             S4_LABELS, S4_MESSAGES, S4_PREFIX, S4_PUNISHMENT, S4_ROUND_THREE_DECISION,
                             S4_ROUND_THREE_LEAD, S4_ROUND_THREE_MESSAGES, S4_ROUND_THREE_PARAGRAPHS, S4_SHA256,
                             S4_SOURCE, S4_SOURCE_ROWS, S4_TEXT_STAGES, S4_DEDUCTION_OPTIONS, S4_ROUND_ONE_PARAGRAPHS,
                             S4_pages, label_page, INTRO_PARAGRAPHS as _INTRO,
                             S2BP_DEDUCTION_OPTIONS, S2BP_EXPERIMENT, S2BP_FIELDS, S2BP_KEEP, S2BP_LABELS,
                             S2BP_MESSAGE_SETS, S2BP_PREFIX, S2BP_PUNISHMENT, S2BP_ROLE_PARAGRAPHS,
                             S2BP_ROUND_ONE_PARAGRAPHS, S2BP_SHA256, S2BP_SOURCE, S2BP_SOURCE_ROWS, S2BP_TEXT_STAGES,
                             S2BP_pages)
from scripts.render_prompts import tidy as S_tidy

# Source files, hashes and column mappings (Study 2b).
MAPPING = {
    "source_csv": "original_data/study2b_source.csv",
    "source_csv_sha256": "2e73c30d2ba617503cd4fc2a72a7ee853edb8e23b71933d61b34ae69338cb6a6",
    "question_labels": "original_data/study2b_question_labels.json",
    "question_labels_sha256": "14ad2ab51af7dbd46316047192365dbebedf773a6b64e1613bbcd4660a041c7e",
    "materials_pdf": "original_data/Materials.pdf",
    "materials_pdf_sha256": "40b9f2661d770b3f0ef840fbc6fddd663c85b90066951e9eff0843f720468462",
    "source_rows": 450,
    "condition_column": "FL_43_DO",
    "condition_values": {
        "Controlcondition": "control",
        "TrustManipulation": "trust"
    },
    "allocation_columns": [
        [
            "Q56_1",
            "Q56_2"
        ],
        [
            "Q133_1",
            "Q133_2"
        ]
    ],
    "comprehension_columns": [
        "Q24",
        "Q25",
        "Q26",
        "Q35"
    ],
    "consent_column": "Q37"
}
HERE = Path(__file__).resolve().parent
ORIGINAL = HERE/'original_data'
P20_TRUST = ('I trust that most people invest sufficiently in the group investment, i.e. the BLUE investment. '
             'Therefore, I trust that people invest sufficiently in round 2. In this round, I will not monitor '
             'the decisions of the players and remove the punishment.')


COMPREHENSION_OPTIONS = '0, 10, 20, 30, 40, 50, 60, 70, 80, 90 or 100 pennies'
ALLOCATION_OPTIONS = 'whole pennies to RED and BLUE, summing to 10'
DEMOGRAPHICS = {'gender': 'gender', 'age': 'age', 'ethnicity': 'ethnicity', 'education': 'education',
                'income': 'income', 'political_party': 'pol2', 'political_orientation': 'pol1'}


def questionnaire_stage(block):
    """Retrospective estimates target a match; other questionnaire items are session-level."""
    if block in ('round1_estimates', 'round2_estimates'):
        return {'stage': 'estimates', 'game': block[5]}
    return {'stage': block}


def scale_values(scale):
    """Recorded values allowed for a response scale: middle points as numbers, endpoints as labels."""
    if scale == FREE_ENTRY:
        return None
    if scale in (FEELING_SCALE, CHECK_SCALE):
        return set(scale.split(', '))
    low, high = scale.split(' to ')
    lo, lo_label = low.split(' ', 1); hi, hi_label = high.split(' ', 1)
    return {lo_label.strip('()'), hi_label.strip('()')} | {str(v) for v in range(int(lo) + 1, int(hi))}


def post_choice_rows(pid, record, labels):
    out = []
    for block, qid, scale in BLOCKS:
        columns = record[EMOTION_ORDER].split('|') if qid == 'EMOTIONS' else [qid]
        if qid == 'EMOTIONS':
            assert sorted(columns) == sorted(EMOTIONS), 'Display order must list every emotion item once'
        for column in columns:
            answer, allowed = record[column], scale_values(scale)
            if allowed is None:
                assert answer == '' or answer.isdigit(), (pid, column, answer)
            else:
                assert answer == '' or answer in allowed, (pid, column, answer)
            out.append(dict(zip(POST_FIELDS, [pid, len(out) + 1, block, column,
                                              ' '.join(labels[column].split()), scale, answer])))
    return out


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=fields); w.writeheader(); w.writerows(rows)


def verify_materials(path):
    pdf = PdfReader(path)
    # Newer pypdf releases emit a space after an em dash at a line break; the PDF has none.
    pages = {i: ' '.join(pdf.pages[i-1].extract_text().split()).replace('\u2014 ', '\u2014')
             for i in range(1, 21)}
    checks = [
        (1, '4*3 = 12'), (1, '14 pennies'), (1, '28 pennies'), (1, 'other 3 members invest nothing'),
        (1, 'return of 3 pennies'), (1, 'return of 2 pennies'), (1, 'different from the participants'),
        (4, 'DECISION in ROUND 1'), (4, 'all of your 10'), (4, 'randomly assigned to a new group of 4 players'),
        (11, 'Study 2b: Round 1 Third-Party Punishment'), (11, 'a third party monitors the decisions of all players'),
        (11, 'maximum of 15'),
        # Round-2 manipulation with Study 2b substitutions, p.5.
        (5, 'Trust Condition Before you make your decision in round 2, we [Study 2b: the third party] want[s]'),
        (5, 'We [Study 2b:I] trust that most people invest sufficiently in the group investment, i.e. the BLUE investment.'),
        (5, 'Therefore, we [Study 2b: I] trust that people invest sufficiently in round 2.'),
        (5, 'In this round, we [Study 2b: I] will not monitor the decisions of the players and remove the punishment [Study 1: option;'),
        (5, 'No monitoring is needed anymore.'),
        (5, 'Distrust Condition [Study 1, 2a, 3]'),
        (5, 'Control Condition Before you make your decision in round 2, we [Study 2b: the third party] want[s]'),
        (5, 'In this round, we [Study 2b: I] will not monitor the decisions of the players and remove the punishment option'),
        (5, 'No monitoring is going on.'),
        # Study 2b punisher options: the exact first-person messages communicated to players.
        (20, P20_TRUST),
        (20, 'communicated to the players of that group before they make their decisions in round 2'),
        # Post-choice measures and their response scales, listed after the round-2 decision form.
        (6, 'DECISION in ROUND 2'), (6, 'Please think again about round 1'),
        (6, 'The other players could not be trusted (1)'), (6, 'The other players could be fully trusted (7)'),
        (6, 'The other players did not invest sufficiently (1)'),
        (7, 'The other players invested sufficiently (7)'), (7, 'Please think again about round 2'),
        (8, 'Not at all (1) A little (2) A moderate amount (3) Much (4) Very much (5)'),
        (8, "Strong distrust (1) o Distrust (2) o Neutral / don't know (3) o Trust (4) o Strong trust (5)"),
        (11, 'Study 2b: Authority Measure'), (11, 'Not at all (1) o (2) o (3) o (4) o Very much (5)'),
    ]
    for page, phrase in checks:
        assert phrase in pages[page], (page, phrase)
    # Each rendered message must be assembled only from verified condition wording.
    assert MESSAGES['trust'] == P20_TRUST + ' No monitoring is needed anymore.'
    assert MESSAGES['control'] == ('In this round, I will not monitor the decisions of the players and remove '
                                   'the punishment option. No monitoring is going on.')
    # Every fixed instruction paragraph must appear verbatim in the Study 2b materials
    # (Study 4 alternatives in brackets removed; the p.5 lead-in carries the Study 2b substitution).
    study2b = re.sub(r'\s*\[Study 4:[^\]]*\]', '', ' '.join(pages[i] for i in (1, 2, 4, 5, 6, 11)))
    fixed = (INTRO_PARAGRAPHS + REMINDER_PARAGRAPHS + ROUND_ONE_PARAGRAPHS + ROUND_TWO_PARAGRAPHS
             + ROUND_TWO_DECISION + [PREFACE])
    for paragraph in fixed:
        assert paragraph in study2b, paragraph
    assert 'Before you make your decision in round 2, we [Study 2b: the third party] want[s] you to know the following:' in pages[5]
    assert MESSAGE_LEAD == 'Before you make your decision in round 2, the third party wants you to know the following:'
    return pages


def verify_article(path=None):
    """Optional: the article is not redistributed; pass its path to check the p.2 statements."""
    if path is None:
        return 'skipped_article_not_redistributed'
    paper = ' '.join(PdfReader(path).pages[1].extract_text().split())
    assert 'At the beginning, all participants were informed about the total number of rounds' in paper
    assert 'Players did not receive any feedback on payoffs before the very end of the study.' in paper
    return 'verified_article_copy'


def preprocess(article=None):
    if not __debug__:
        raise RuntimeError('Verification assertions must remain enabled')
    m = MAPPING
    for key in ('source_csv', 'question_labels', 'materials_pdf'):
        path = HERE/m[key]
        if not path.exists():
            raise FileNotFoundError(f'{m[key]} missing; see original_data/README.md')
        assert sha(path) == m[key+'_sha256'], f'Unexpected contents: {m[key]}'
    labels = json.loads((HERE/m['question_labels']).read_text(encoding='utf-8'))
    pages = verify_materials(HERE/m['materials_pdf'])
    article = verify_article(article)
    with (HERE/m['source_csv']).open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    assert len(source) == m['source_rows']
    for i, (red, blue) in enumerate(m['allocation_columns'], 1):
        assert f'ROUND {i}' in labels[red] and 'RED' in labels[red] and 'BLUE' in labels[blue]
    for qid, question in QUESTIONS.items():
        assert normalize(question) in normalize(labels[qid])
        assert normalize(question) in normalize(pages[2]+' '+pages[3])
    rows = []
    for record in source:
        if record['Q56_1'] == '' and record['Q56_2'] == '':
            continue  # no economic choice recorded
        assert record[m['consent_column']].startswith('Yes')
        condition = m['condition_values'][record[m['condition_column']]]
        pid = f"PG2B_{int(record['source_row']):03d}"
        complete = record['Q133_1'] != ''
        person = dict(participant_id=pid,
                      treatment=condition, session_status='complete' if complete else 'left_after_round_1',
                      duration=record['Duration (in seconds)'],
                      **{k: record[c] for k, c in DEMOGRAPHICS.items()})
        events = []
        for qid, question in QUESTIONS.items():
            assert record[qid], 'Never infer missing comprehension answers'
            events.append(dict(stage='comprehension', question_id=qid, question=question,
                               response_set=COMPREHENSION_OPTIONS, response=record[qid]))
        for i, (redcol, bluecol) in enumerate(m['allocation_columns'], 1):
            if record[redcol] == '' and record[bluecol] == '':
                assert i == 2, 'A later allocation without an earlier one is unsupported'
                continue
            red, blue = int(record[redcol]), int(record[bluecol])
            assert 0 <= red <= 10 and 0 <= blue <= 10 and red + blue == 10
            events.append(dict(stage='contribution', game=str(i), question_id=redcol.split('_')[0],
                question=ROUND_ONE_PARAGRAPHS[-1] if i == 1 else ROUND_TWO_DECISION[-1], response_set=ALLOCATION_OPTIONS, response=f'account_1={red}; account_2={blue}'))
        if complete:
            for item in post_choice_rows(pid, record, labels):
                events.append(dict(**questionnaire_stage(item['block']), question_id=item['question_id'],
                                   question=item['question_text'], response_set=item['response_scale'],
                                   response=item['answer_text']))
        else:
            assert not any(record[c] for _, q, _ in BLOCKS for c in (EMOTIONS if q == 'EMOTIONS' else [q]))
        game_responses = 0
        for event in events:
            row = {k: '' for k in FIELDS}
            row.update(person); row.update(event)
            if row['stage'] in TEXT_STAGES:  # only game responses are ordered
                row['response_order'] = game_responses; game_responses += 1
            assert list(row) == FIELDS
            rows.append(row)
    out = HERE/'processed_data'; out.mkdir(exist_ok=True)
    write_csv(out/'exp1.csv', FIELDS, rows)
    # Study 3 (exp2.csv): same materials, its own export; condition recorded in the OSF file.
    for path, digest in S3_SHA256.items():
        assert sha(path) == digest, f'Unexpected contents: {path.name}'
    labels3 = json.loads(S3_LABELS.read_text(encoding='utf-8'))
    S3_verify_materials(pages); S3_verify_labels(labels3)
    with S3_SOURCE.open(encoding='utf-8', newline='') as stream:
        source3 = list(csv.DictReader(stream))
    assert len(source3) == S3_SOURCE_ROWS
    rows3 = S3_build_rows(source3, labels3)
    S3_write(rows3)
    # Study 1 (exp3.csv): same materials; the authors' SPSS file, converted (original_data/convert_spss.py).
    for path, digest in S1_SHA256.items():
        assert sha(path) == digest, f'Unexpected contents: {path.name}'
    conversion = S1_check_conversion()
    labels1 = json.loads(S1_LABELS.read_text(encoding='utf-8'))
    S1_verify_materials(pages); S1_verify_labels(labels1)
    source1 = read_csv(S1_SOURCE)
    assert len(source1) == S1_SOURCE_ROWS
    rows1, left_out1 = S1_build_rows(source1, labels1)
    write_csv(HERE/'processed_data/exp3.csv', S1_FIELDS, rows1)
    # Study 2a (exp4.csv): same materials; the authors' SPSS file, converted the same way.
    for path, digest in S2A_SHA256.items():
        assert sha(path) == digest, f'Unexpected contents: {path.name}'
    conversion2a = S1_check_conversion('study2a', S2A_SOURCE, S2A_LABELS)
    labels2a = json.loads(S2A_LABELS.read_text(encoding='utf-8'))
    S2A_verify_materials(pages); S1_verify_labels(labels2a); S2A_verify_labels(labels2a)
    source2a = read_csv(S2A_SOURCE)
    assert len(source2a) == S2A_SOURCE_ROWS
    rows2a = S2A_build_rows(source2a, labels2a)
    write_csv(HERE/'processed_data/exp4.csv', S2A_FIELDS, rows2a)
    # Study 4 (exp5.csv) and the Study 2b punishers (exp6.csv): same materials; SPSS files, converted the same way.
    for path, digest in {**S4_SHA256, **S2BP_SHA256}.items():
        assert sha(path) == digest, f'Unexpected contents: {path.name}'
    conversion4 = S1_check_conversion('study4', S4_SOURCE, S4_LABELS)
    conversion2bp = S1_check_conversion('study2b_punisher', S2BP_SOURCE, S2BP_LABELS)
    labels4 = json.loads(S4_LABELS.read_text(encoding='utf-8'))
    labels2bp = json.loads(S2BP_LABELS.read_text(encoding='utf-8'))
    S4_verify_materials(pages, labels4); S2BP_verify_materials(pages, labels2bp)
    source4, source2bp = read_csv(S4_SOURCE), read_csv(S2BP_SOURCE)
    assert len(source4) == S4_SOURCE_ROWS and len(source2bp) == S2BP_SOURCE_ROWS
    rows4 = S4_build_rows(source4, labels4)
    write_csv(HERE/'processed_data/exp5.csv', S4_FIELDS, rows4)
    rows2bp = S2BP_build_rows(source2bp, labels2bp)
    write_csv(HERE/'processed_data/exp6.csv', S2BP_FIELDS, rows2bp)
    assert {conversion4, conversion2bp} <= {conversion2a, 'verified_against_sav'}
    records = generate()
    phases = {}
    for r in rows:
        phases[r['stage']] = phases.get(r['stage'], 0) + 1
    print(f'Verified source files (article check: {article}); wrote {len(rows)} rows to exp1.csv '
          f'({phases}), {len(rows3)} rows to exp2.csv, {len(rows1)} rows to exp3.csv ({left_out1} Study 1 '
          f'participant without a recorded condition left out; SPSS conversion check: {conversion}), '
          f'{len(rows2a)} rows to exp4.csv (SPSS conversion check: {conversion2a}), {len(rows4)} rows to exp5.csv, '
          f'{len(rows2bp)} rows to exp6.csv and '
          f'{len(records)} participant records.')
    # Check the export against the source files and that regeneration is byte-identical.
    print(json.dumps(validate(), indent=2))



# ---- Study 3 (exp2.csv): source checks and rows
def S3_squash(text):
    return re.sub(r'\s+', '', text)


def S3_verify_materials(pages):
    """pages: Materials.pdf page texts with whitespace collapsed (from preprocess_data.verify_materials)."""
    key = {p: S3_squash(t) for p, t in pages.items()}
    for paragraph in S3_ROUND_ONE_PARAGRAPHS[:3]:
        assert S3_squash(paragraph) in key[12], paragraph
    for paragraph in S3_ROUND_ONE_PARAGRAPHS[3:]:
        assert S3_squash(paragraph) in key[4], paragraph
    assert S3_squash('Study 3: Round 1 Peer (Second-Party) Punishment Instructions') in key[12]
    # p.5: the lead-in and each sentence of the three messages, with the Study 3 brackets.
    p5 = pages[5]
    for phrase in ['Before you make your decision in round 2, we want you to know the following:',
                   'We do not trust that most people invest sufficiently in the group investment, i.e. the BLUE investment.',
                   'Therefore, we do not trust that people invest sufficiently in round 2.',
                   'Distrust Condition [Study 1, 2a, 3]',
                   'remove the punishment option [Study 2a: by a player from a different group; Study 3: by a co-player].',
                   'Study 3: option by a co-player]', 'No monitoring is needed anymore.', 'No monitoring is going on.',
                   'We [Study 2b:I] trust that most people invest sufficiently in the group investment, i.e. the BLUE investment.',
                   'Therefore, we [Study 2b: I] trust that people invest sufficiently in round 2.',
                   'Study 1-3: Round 2 Experimental Manipulation (Trust, Distrust, Control)']:
        assert phrase in p5, phrase
    for paragraph in S3_PUNISHMENT_PARAGRAPHS[:-1]:
        assert S3_squash(paragraph) in key[12], paragraph
    assert S3_squash(S3_PUNISHMENT_PARAGRAPHS[-1].replace('amount of', 'number of')) in key[12]
    for band in S3_PUNISHMENT.values():
        assert S3_squash(band) in key[13], band
    assert S3_squash("Strong distrust (1) o Distrust (2) o Neutral / don't know (3) o Trust (4) o Strong trust (5)") in key[8]


def S3_verify_labels(labels):
    for qid, question in QUESTIONS.items():
        assert normalize(question) in normalize(labels[qid])
    for column, item in S3_PUNISHMENT.items():
        assert normalize(labels[column]) == normalize(' '.join(S3_PUNISHMENT_PARAGRAPHS) + f' - {item} - I would deduct ___ pennies')
    assert 'ROUND 1' in labels['Q56_1'] and 'RED' in labels['Q56_1'] and 'BLUE' in labels['Q56_2']
    assert 'ROUND 2' in labels['Q133_1'] and 'RED' in labels['Q133_1'] and 'BLUE' in labels['Q133_2']


def S3_check_alignment(source):
    """The OSF file has the export's rows in the same order: all four contributions agree on every row."""
    osf, conditions = S3_read_conditions()
    assert [r['source_row'] for r in osf] == [r['source_row'] for r in source]
    for o, r in zip(osf, source):
        assert (o['R1_IndInv'], o['R1_GroupInv'], o['R2_IndInv'], o['R2_GroupInv']) == (
            r['Q56_1'], r['Q56_2'], r['Q133_1'], r['Q133_2']), r['source_row']
    return conditions


def S3_build_rows(source, labels):
    conditions = S3_check_alignment(source)
    rows = []
    for record in source:
        if record['Q56_1'] == '' and record['Q56_2'] == '':
            continue  # no economic choice recorded
        assert record['Q37'].startswith('Yes') and record['Q133_1'] != ''
        condition = conditions[record['source_row']]  # recorded for everyone who played
        pid = f"{S3_PREFIX}_{int(record['source_row']):03d}"
        person = dict(participant_id=pid, treatment=condition,
                      session_status='complete' if record['Finished'] == 'True' else 'incomplete',
                      duration=record['Duration (in seconds)'],
                      **{k: record[c] for k, c in S3_DEMOGRAPHICS.items()})
        events = []
        for qid, question in QUESTIONS.items():
            assert record[qid], 'Never infer missing comprehension answers'
            events.append(dict(stage='comprehension', question_id=qid, question=question,
                               response_set=S3_COMPREHENSION_OPTIONS, response=record[qid]))
        for i, (red_col, blue_col) in enumerate([('Q56_1', 'Q56_2'), ('Q133_1', 'Q133_2')], 1):
            red, blue = int(record[red_col]), int(record[blue_col])
            assert 0 <= red <= 10 and 0 <= blue <= 10 and red + blue == 10
            events.append(dict(stage='contribution', game=str(i), question_id=red_col.split('_')[0],
                               question=S3_ROUND_ONE_PARAGRAPHS[-1] if i == 1 else ROUND_TWO_DECISION[-1],
                               response_set=S3_ALLOCATION_OPTIONS, response=f'account_1={red}; account_2={blue}'))
        # The page was reached when any item is answered; unanswered items stay blank (never filled in).
        reached = any(record[c] != '' for c in S3_PUNISHMENT)
        for column in S3_PUNISHMENT if reached else []:
            assert record[column] == '' or int(record[column]) >= 0  # two people entered more than 15; kept verbatim
            events.append(dict(stage='punishment', game='1', question_id=column, question=S3_PUNISHMENT[column],
                               response_set=S3_DEDUCTION_OPTIONS, response=record[column]))
        for block, column, scale in S3_BLOCKS:
            events.append(dict(**questionnaire_stage(block), question_id=column, question=' '.join(labels[column].split()),
                               response_set=scale, response=record[column]))
        game_responses = 0
        for event in events:
            row = {k: '' for k in S3_FIELDS}
            row.update(person); row.update(event)
            if row['stage'] in S3_TEXT_STAGES:  # only game responses are ordered
                row['response_order'] = game_responses; game_responses += 1
            rows.append(row)
    return rows


def S3_write(rows):
    out = HERE/'processed_data'; out.mkdir(exist_ok=True)
    with (out/'exp2.csv').open('w', encoding='utf-8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=S3_FIELDS); w.writeheader(); w.writerows(rows)


# ---- Study 1 (exp3.csv): source checks and rows
def S1_check_conversion(study='study1', source=S1_SOURCE, labels_path=S1_LABELS):
    """Optional: rerun the SPSS conversion (needs pyreadstat) and compare with the committed CSV and labels."""
    try:
        import pyreadstat  # noqa: F401
    except ImportError:
        return 'skipped_pyreadstat_not_installed'
    import importlib.util
    spec = importlib.util.spec_from_file_location('convert_spss', HERE/'original_data/convert_spss.py')
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    fields, rows, labels = module.convert(study)
    assert read_csv(source) == rows and list(rows[0]) == fields
    assert json.loads(labels_path.read_text(encoding='utf-8')) == labels
    return 'verified_against_sav'


def S1_verify_materials(pages):
    """Study 1 round-1 instructions (p.4) and the p.5 messages with the Study 1 substitutions."""
    p4 = S3_squash(pages[4])
    assert S3_squash('Study 1: Round 1 Centralized Punishment Instructions') in p4
    for paragraph in S1_ROUND_ONE_PARAGRAPHS:
        assert S3_squash(paragraph) in p4, paragraph
    p5 = pages[5]
    for phrase in ['Before you make your decision in round 2, we [Study 2b: the third party] want[s] you to know the following:',
                   'We [Study 2b:I] trust that most people invest sufficiently in the group investment, i.e. the BLUE investment.',
                   'Therefore, we [Study 2b: I] trust that people invest sufficiently in round 2.',
                   'In this round, we [Study 2b: I] will not monitor the decisions of the players and remove the punishment [Study 1: option;',
                   'Distrust Condition [Study 1, 2a, 3]',
                   'We do not trust that most people invest sufficiently in the group investment, i.e. the BLUE investment.',
                   'Therefore, we do not trust that people invest sufficiently in round 2.',
                   'In this round, we will not monitor the decisions of the players and remove the punishment option [Study 2a:',
                   'remove the punishment option [Study 1: option;',
                   'No monitoring is needed anymore.', 'No monitoring is going on.']:
        assert phrase in p5, phrase
    # The distrust bracket names only Studies 2a and 3, so Study 1 keeps "the punishment option."
    assert S1_MESSAGES['control'] == 'In this round, we will not monitor the decisions of the players and remove the punishment option. No monitoring is going on.'


def S1_verify_labels(labels):
    """The question wording stored in the SPSS file matches the materials used for the other studies."""
    for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
        assert normalize(question) in normalize(labels[column]), column
    assert normalize(PREFACE) in normalize(labels['compr1'])
    for i, (red, blue) in enumerate(S1_ALLOCATION_COLUMNS, 1):
        assert f'ROUND {i}' in labels[red] and 'RED' in labels[red] and 'BLUE' in labels[blue]
    assert normalize(S1_ROUND_ONE_PARAGRAPHS[-1]) in normalize(labels['R1_IndInv'])
    assert normalize(ROUND_TWO_DECISION[-1]) in normalize(labels['R2_IndInv'])
    for column in S1_FEELINGS:
        assert labels[column].endswith(f' - {column}'), column
    for column, order in S1_FEELING_ORDER.items():
        assert labels[order].endswith(f"Display Order {order.rsplit('_DO_', 1)[1]}"), order
    assert 'Did we express trust or distrust?' in labels['manipulationcheck']


def S1_post_rows(record, labels):
    """Estimates in column order, feelings in the participant's display order, then the manipulation check."""
    out = []
    for block, column, scale in S1_ESTIMATE_BLOCKS:
        out.append((questionnaire_stage(block), column, scale))
    positions = {c: record[o] for c, o in S1_FEELING_ORDER.items()}
    assert sorted(positions.values(), key=int) == [str(k) for k in range(1, len(S1_FEELINGS) + 1)], positions
    for column in sorted(S1_FEELINGS, key=lambda c: int(positions[c])):
        out.append(({'stage': 'feelings'}, column, FEELING_SCALE))
    out.append(({'stage': 'manipulation_check'}, 'manipulationcheck', CHECK_SCALE))
    events = []
    for stage, column, scale in out:
        answer, allowed = record[column], scale_values(scale)
        if allowed is None:  # free entry; one participant entered 2.5
            assert answer == '' or re.fullmatch(r'\d+(\.\d+)?', answer), (column, answer)
        else:
            assert answer == '' or answer in allowed, (column, answer)
        events.append(dict(**stage, question_id=column, question=' '.join(labels[column].split()),
                           response_set=scale, response=answer))
    return events


def S1_build_rows(source, labels):
    rows, left_out = [], 0
    for record in source:
        if record['R1_IndInv'] == '' and record['R1_GroupInv'] == '':
            assert record['R2_IndInv'] == '' and record['manipulationcheck'] == ''
            continue  # no economic choice recorded
        assert record['consent'].startswith('Yes')
        flags = [c for c in S1_CONDITION_COLUMNS.values() if record[c]]
        if record['cond'] == '':
            assert not flags and record['R2_IndInv'] == ''
            left_out += 1
            continue  # left after round 1 before the condition was recorded; not guessed
        condition = S1_CONDITION_VALUES[record['cond']]
        assert flags == [S1_CONDITION_COLUMNS[condition]]
        complete = record['R2_IndInv'] != ''
        person = dict(participant_id=f"{S1_PREFIX}_{int(record['source_row']):03d}", treatment=condition,
                      session_status='complete' if complete else 'left_after_round_1',
                      **{k: record[c] for k, c in S1_DEMOGRAPHICS.items()})
        events = []
        for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
            assert record[column], 'Never infer missing comprehension answers'
            events.append(dict(stage='comprehension', question_id=column, question=question,
                               response_set=COMPREHENSION_OPTIONS, response=record[column]))
        for i, (red_col, blue_col) in enumerate(S1_ALLOCATION_COLUMNS, 1):
            if record[red_col] == '' and record[blue_col] == '':
                assert i == 2
                continue
            red, blue = int(record[red_col]), int(record[blue_col])
            assert 0 <= red <= 10 and 0 <= blue <= 10 and red + blue == 10
            events.append(dict(stage='contribution', game=str(i), question_id=f'R{i}_IndInv/R{i}_GroupInv',
                               question=S1_ROUND_ONE_PARAGRAPHS[-1] if i == 1 else ROUND_TWO_DECISION[-1],
                               response_set=ALLOCATION_OPTIONS, response=f'account_1={red}; account_2={blue}'))
        if complete:
            events += S1_post_rows(record, labels)
        else:
            later = [c for _, c, _ in S1_ESTIMATE_BLOCKS] + list(S1_FEELINGS) + ['manipulationcheck', 'gender', 'age']
            assert not any(record[c] for c in later)
        game_responses = 0
        for event in events:
            row = {k: '' for k in S1_FIELDS}
            row.update(person); row.update(event)
            if row['stage'] in S1_TEXT_STAGES:
                row['response_order'] = game_responses; game_responses += 1
            assert list(row) == S1_FIELDS
            rows.append(row)
    return rows, left_out


# ---- Study 2a (exp4.csv): source checks and rows
def S2A_verify_materials(pages):
    """Study 2a round-1 instructions and punishment decision (p.9), item rows (pp.10-11), p.5 substitutions."""
    p9 = S3_squash(pages[9])
    assert S3_squash('Study 2a: Round 1 Third-Party Punishment Instructions') in p9
    assert S3_squash('Study 2a: Round 1 Third-Party Punishment Decision') in p9
    for paragraph in S2A_ROUND_ONE_PARAGRAPHS[:4]:
        assert S3_squash(paragraph) in p9, paragraph
    for paragraph in S2A_ROUND_ONE_PARAGRAPHS[4:]:
        assert S3_squash(paragraph) in S3_squash(pages[4]), paragraph
    for paragraph in S2A_PUNISHMENT_PARAGRAPHS[:-1]:
        assert S3_squash(paragraph) in p9, paragraph
    assert S3_squash(S2A_PUNISHMENT_PARAGRAPHS[-1].replace('amount of', 'number of').replace('(op', '(up')) in p9
    rows = S3_squash(pages[10] + pages[11])
    for k, band in enumerate(S2A_PUNISHMENT.values()):
        assert S3_squash(band) in rows, band
    assert S3_squash('I would deduct ___ pennies') in S3_squash(pages[10])
    p5 = pages[5]
    for phrase in ['Study 2a: option by a player from a different group;',
                   'remove the punishment option [Study 2a: by a player from a different group; Study 3: by a co-player].',
                   'Distrust Condition [Study 1, 2a, 3]',
                   'Before you make your decision in round 2, we want you to know the following:',
                   'No monitoring is needed anymore.', 'No monitoring is going on.']:
        assert phrase in p5, phrase


def S2A_verify_labels(labels):
    """The deployed punishment page: every item carries the same page text (the item rows are not stored)."""
    for column in S2A_PUNISHMENT:
        assert normalize(labels[column]) == normalize(' '.join(S2A_PUNISHMENT_PARAGRAPHS) + ' -'), column


def S2A_build_rows(source, labels):
    rows = []
    for record in source:
        if record['R1_IndInv'] == '' and record['R1_GroupInv'] == '':
            assert record['cond'] == '' and record['R2_IndInv'] == '' and record['manipulationcheck'] == ''
            continue  # no economic choice recorded
        assert record['consent'].startswith('Yes') and record['R2_IndInv'] != ''
        condition = S1_CONDITION_VALUES[record['cond']]
        assert [c for c in S1_CONDITION_COLUMNS.values() if record[c]] == [S1_CONDITION_COLUMNS[condition]]
        reached = any(record[c] != '' for c in S2A_PUNISHMENT)
        person = dict(participant_id=f"{S2A_PREFIX}_{int(record['source_row']):03d}", treatment=condition,
                      session_status='complete' if reached else 'left_after_round_2',
                      **{k: record[c] for k, c in S1_DEMOGRAPHICS.items()})
        events = []
        for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
            assert record[column], 'Never infer missing comprehension answers'
            events.append(dict(stage='comprehension', question_id=column, question=question,
                               response_set=COMPREHENSION_OPTIONS, response=record[column]))
        for i, (red_col, blue_col) in enumerate(S1_ALLOCATION_COLUMNS, 1):
            red, blue = int(record[red_col]), int(record[blue_col])
            assert 0 <= red <= 10 and 0 <= blue <= 10 and red + blue == 10
            events.append(dict(stage='contribution', game=str(i), question_id=f'R{i}_IndInv/R{i}_GroupInv',
                               question=S2A_ROUND_ONE_PARAGRAPHS[-1] if i == 1 else ROUND_TWO_DECISION[-1],
                               response_set=ALLOCATION_OPTIONS, response=f'account_1={red}; account_2={blue}'))
        if reached:
            # Unanswered items stay blank (never filled in); one participant entered half pennies, kept as recorded.
            for column, band in S2A_PUNISHMENT.items():
                assert record[column] == '' or 0 <= float(record[column]) <= 15, (column, record[column])
                events.append(dict(stage='punishment', game='1', question_id=column, question=band,
                                   response_set=S2A_DEDUCTION_OPTIONS, response=record[column]))
            events += S1_post_rows(record, labels)
        else:
            later = [c for _, c, _ in S1_ESTIMATE_BLOCKS] + list(S1_FEELINGS) + ['manipulationcheck', 'gender', 'age']
            assert not any(record[c] for c in later)
        game_responses = 0
        for event in events:
            row = {k: '' for k in S2A_FIELDS}
            row.update(person); row.update(event)
            if row['stage'] in S2A_TEXT_STAGES:
                row['response_order'] = game_responses; game_responses += 1
            assert list(row) == S2A_FIELDS
            rows.append(row)
    return rows


# ---- Study 4 (exp5.csv) and Study 2b punishers (exp6.csv): source checks and rows
def S4_verify_materials(pages, labels):
    """Study 4 text against Materials pp.1, 13-19; the punishment pages against the SPSS labels and pp.15-19."""
    p1 = pages[1]
    for phrase in ['You will engage in two [Study 4: three] rounds of economic decisions.',
                   'In each of the two [Study 4: three] rounds', 'rounds [Study 4: again in the three rounds].']:
        assert phrase in p1, phrase
    assert sum(a != b for a, b in zip(S4_INTRO_PARAGRAPHS, _INTRO)) == 1
    body = S3_squash(' '.join(pages[i] for i in range(13, 20)).replace('VERTICAL TRUST MAINTAINS COOPERATION', ''))
    for text in [*S4_MESSAGES.values(), *S4_ROUND_THREE_MESSAGES.values(), S4_ROUND_THREE_LEAD,
                 *S4_ROUND_THREE_PARAGRAPHS[1:], *S4_ROUND_THREE_DECISION, S3_MESSAGE_LEAD]:
        assert S3_squash(text) in body, text
    assert S3_squash('Next, you will engage in a third round of the economic decision.') in body
    assert S3_squash('Study 4: Round 2 Peer Punishment Instructions (displayed only to participants in the control condition)') in body
    page = S4_pages()
    for r in (1, 2):
        for paragraph in page[r]:
            assert S3_squash(paragraph.replace('amount of', 'number of')) in body, paragraph
        for k, column in enumerate(S4_PUNISHMENT[r]):
            row = label_page(labels[column])[1]
            assert row == f"If someone invested {k} {'penny' if k == 1 else 'pennies'} in the BLUE (group) investment", row
            assert S3_squash(row) in body
    for i, (red, blue) in enumerate(S4_ALLOCATION_COLUMNS, 1):
        assert f'ROUND {i}' in labels[red] and 'RED' in labels[red] and 'BLUE' in labels[blue]
    for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
        assert normalize(question) in normalize(labels[column]), column
    assert labels['Trusted'].startswith('How did you feel in in round 3 (the last round)?')


def S2BP_verify_materials(pages, labels):
    p20 = S3_squash(pages[20])
    for paragraph in S2BP_ROLE_PARAGRAPHS:
        assert S3_squash(paragraph) in p20, paragraph
    pagetext, message = S2BP_pages()
    for paragraph in pagetext[1]:
        assert S3_squash(paragraph) in p20 or paragraph == "Reaction to the other's investments in round 1", paragraph
    assert [p.replace('round 1', 'round 2') for p in pagetext[1]] == pagetext[2]
    for paragraph in message:
        assert S3_squash(paragraph.replace('in round.', 'in round 2.')) in p20, paragraph
    for column in ('Q52', 'Q53'):
        for option in S2BP_OPTION_SETS[column]:
            assert S3_squash(option) in p20, option
    for r in (1, 2):
        for k, column in enumerate(S2BP_PUNISHMENT[r]):
            assert label_page(labels[column])[1] == f'If someone invested {k} pennies in the BLUE (group) investment'
    for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
        assert normalize(question) in normalize(labels[column]), column


# Option texts of the two message sets (Materials p.20; the same wording is stored as SPSS value labels).
S2BP_OPTION_SETS = {
    'Q52': ['I trust that most people invest sufficiently in the group investment, i.e. the BLUE investment. '
            'Therefore, I trust that people invest sufficiently in round 2. In this round, I will not monitor the '
            'decisions of the players and remove the punishment.', S2BP_KEEP],
    'Q53': ['In this round, I will not monitor the decisions of the players and remove the punishment.', S2BP_KEEP],
}


def S4_build_rows(source, labels):
    rows = []
    for record in source:
        if record['R1_IndInv'] == '' and record['R1_GroupInv'] == '':
            assert record['cond'] == '' and record['R2_IndInv'] == ''
            continue  # no economic choice recorded
        if record['cond'] == '':
            assert record['R2_IndInv'] == ''
            continue  # left after round 1 before the condition was recorded; not guessed
        assert record['consent'].startswith('Yes')
        condition = S1_CONDITION_VALUES[record['cond']]
        assert [c for c in S4_CONDITION_COLUMNS.values() if record[c]] == [S4_CONDITION_COLUMNS[condition]]
        rounds = [i for i, (a, b) in enumerate(S4_ALLOCATION_COLUMNS, 1) if record[a] != '']
        assert rounds in ([1], [1, 2, 3])
        pages = [r for r in (1, 2) if any(record[c] for c in S4_PUNISHMENT[r])]
        assert 2 not in pages or condition == 'control'
        feelings = any(record[c] for c in S1_FEELINGS)
        if rounds == [1]:
            status = 'left_after_round_1'
        elif not pages:
            status = 'left_after_round_3'
        elif not feelings:
            status = 'left_during_punishment'
        else:
            status = 'complete'
        assert feelings == (status == 'complete') and bool(record['gender']) == feelings
        person = dict(participant_id=f"{S4_PREFIX}_{int(record['source_row']):03d}", treatment=condition,
                      session_status=status, **{k: record[c] for k, c in S1_DEMOGRAPHICS.items()})
        events = []
        for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
            assert record[column], 'Never infer missing comprehension answers'
            events.append(dict(stage='comprehension', question_id=column, question=question,
                               response_set=COMPREHENSION_OPTIONS, response=record[column]))
        decisions = {1: S4_ROUND_ONE_PARAGRAPHS[-1], 2: ROUND_TWO_DECISION[-1], 3: S4_ROUND_THREE_DECISION[-1]}
        for i in rounds:
            red_col, blue_col = S4_ALLOCATION_COLUMNS[i - 1]
            red, blue = int(record[red_col]), int(record[blue_col])
            assert 0 <= red <= 10 and 0 <= blue <= 10 and red + blue == 10
            events.append(dict(stage='contribution', game=str(i), question_id=f'R{i}_IndInv/R{i}_GroupInv',
                               question=decisions[i], response_set=ALLOCATION_OPTIONS,
                               response=f'account_1={red}; account_2={blue}'))
        for r in pages:
            for column in S4_PUNISHMENT[r]:
                assert record[column] == '' or int(record[column]) >= 0  # a few entered more than 15; kept verbatim
                events.append(dict(stage='punishment', game=str(r), question_id=column,
                                   question=label_page(labels[column])[1], response_set=S4_DEDUCTION_OPTIONS,
                                   response=record[column]))
        if feelings:
            positions = {c: record[o] for c, o in S1_FEELING_ORDER.items()}
            assert sorted(positions.values(), key=int) == [str(k) for k in range(1, 9)]
            for column in sorted(S1_FEELINGS, key=lambda c: int(positions[c])):
                assert record[column] in scale_values(FEELING_SCALE)
                events.append(dict(stage='feelings', question_id=column, question=' '.join(labels[column].split()),
                                   response_set=FEELING_SCALE, response=record[column]))
        game_responses = 0
        for event in events:
            row = {k: '' for k in S4_FIELDS}
            row.update(person); row.update(event)
            if row['stage'] in S4_TEXT_STAGES:
                row['response_order'] = game_responses; game_responses += 1
            assert list(row) == S4_FIELDS
            rows.append(row)
    return rows


def S2BP_build_rows(source, labels):
    rows = []
    for record in source:
        if record['R1_IndInv'] == '' and record['R1_GroupInv'] == '':
            assert not any(record[c] for c in ('Q52', 'Q53', 'R2_IndInv', 'manipulationcheck'))
            continue  # no economic choice recorded
        assert record['consent'].startswith('Yes') and record['R2_IndInv'] != ''
        (set_column,) = [c for c in S2BP_MESSAGE_SETS if record[c]]
        assert [c for c in S2BP_MESSAGE_SETS if record[S2BP_MESSAGE_SETS[c]]] == [set_column]
        choice = record[set_column]
        assert choice in S2BP_OPTION_SETS[set_column]
        kept = choice == S2BP_KEEP
        assert any(record[c] for c in S2BP_PUNISHMENT[2]) == kept
        person = dict(participant_id=f"{S2BP_PREFIX}_{int(record['source_row']):03d}",
                      treatment=f"factor_1={'trust_or_keep' if set_column == 'Q52' else 'remove_or_keep'}",
                      session_status='complete', **{k: record[c] for k, c in S1_DEMOGRAPHICS.items()})
        events = []
        for column, question in zip(S1_COMPREHENSION, QUESTIONS.values()):
            assert record[column], 'Never infer missing comprehension answers'
            events.append(dict(stage='comprehension', question_id=column, question=question,
                               response_set=COMPREHENSION_OPTIONS, response=record[column]))

        def contribution(i):
            red, blue = int(record[f'R{i}_IndInv']), int(record[f'R{i}_GroupInv'])
            assert 0 <= red <= 10 and 0 <= blue <= 10 and red + blue == 10
            return dict(stage='contribution', game=str(i), question_id=f'R{i}_IndInv/R{i}_GroupInv',
                        question=S2BP_ROUND_ONE_PARAGRAPHS[-1] if i == 1 else ROUND_TWO_DECISION[-1],
                        response_set=ALLOCATION_OPTIONS, response=f'account_1={red}; account_2={blue}')

        def punishment(r):
            out = []
            for column in S2BP_PUNISHMENT[r]:
                assert record[column] == '' or 0 <= int(record[column]) <= 15
                out.append(dict(stage='punishment', game=str(r), question_id=column,
                                question=label_page(labels[column])[1], response_set=S2BP_DEDUCTION_OPTIONS,
                                response=record[column]))
            return out
        events += [contribution(1)] + punishment(1)
        options = S2BP_OPTION_SETS[set_column]
        events.append(dict(stage='message_choice', game='2', question_id=set_column,
                           question='Options: ' + ' | '.join(options), response_set=' | '.join(options),
                           response=choice))
        events += [contribution(2)] + (punishment(2) if kept else [])
        if any(record[c] for c in S1_FEELINGS):
            events += S1_post_rows(record, labels)
        else:  # left during the questionnaire: the estimates only, as recorded
            assert not any(record[c] for c in ('manipulationcheck', 'gender', 'age'))
            person['session_status'] = 'left_during_questionnaire'
            for block, column, scale in S1_ESTIMATE_BLOCKS:
                events.append(dict(**questionnaire_stage(block), question_id=column,
                                   question=' '.join(labels[column].split()), response_set=scale,
                                   response=record[column]))
        game_responses = 0
        for event in events:
            row = {k: '' for k in S2BP_FIELDS}
            row.update(person); row.update(event)
            if row['stage'] in S2BP_TEXT_STAGES:
                row['response_order'] = game_responses; game_responses += 1
            assert list(row) == S2BP_FIELDS
            rows.append(row)
    return rows


# ---- Validation
POST_ITEMS = len(BLOCKS) - 1 + len(EMOTIONS)
PARTICIPANT_COLUMNS = {'age': 'age', 'gender': 'gender', 'ethnicity': 'ethnicity', 'education': 'education',
                       'income': 'income', 'political_party': 'pol2', 'political_orientation': 'pol1',
                       'duration': 'Duration (in seconds)'}

TOKEN_LIMIT = 32768
SPAN = re.compile(r'You invest <<(\d+)>> (?:pennies|penny) in RED and <<(\d+)>> (?:pennies|penny) in BLUE\.')




def load_jsonl():
    with zipfile.ZipFile(HERE/'prompts.jsonl.zip') as archive:
        assert archive.namelist() == ['prompts.jsonl']
        payload = archive.read('prompts.jsonl')
    return payload, [json.loads(line) for line in payload.decode('utf-8').splitlines()]


def validate():
    if not __debug__:
        raise RuntimeError('Assertions required')
    m = MAPPING
    source = read_csv(HERE/m['source_csv'])
    table = read_csv(HERE/'processed_data/exp1.csv')
    assert list(table[0]) == FIELDS
    sessions = {}
    for r in table:
        sessions.setdefault(r['participant_id'], []).append(r)
    exp1, hist, post, people = [], [], [], []
    for rows in sessions.values():
        allocations, history, items, person = split_session(rows)
        exp1 += allocations; hist += history; post += items; people.append(person)
    archive_before = (HERE/'prompts.jsonl.zip').read_bytes()
    payload, all_records = load_jsonl()
    records = [r for r in all_records if r['experiment'] == EXPERIMENT]
    assert all_records[:len(records)] == records

    # Reproduction: regenerating from the processed CSVs is byte-identical.
    generate()
    assert (HERE/'prompts.jsonl.zip').read_bytes() == archive_before, 'Archive does not reproduce'

    # Source coverage: every recorded allocation is exported; nothing else is.
    supported = [r for r in source if r['Q56_1'] != '' or r['Q56_2'] != '']
    expected_alloc = {(f"PG2B_{int(r['source_row']):03d}", i): (int(r[a]), int(r[b]))
                      for r in supported for i, (a, b) in enumerate(m['allocation_columns'], 1)
                      if r[a] != '' or r[b] != ''}
    exported_alloc = {(r['participant_id'], game_of(r)): allocation(r['response']) for r in exp1}
    assert len(exported_alloc) == len(exp1), 'Duplicate allocation rows'
    assert exported_alloc == expected_alloc
    excluded = [r for r in source if r not in supported]
    assert all(r['FL_43_DO'] == '' and r['Q133_1'] == '' for r in excluded)

    # Missing values in exp1.csv, by row type.
    optional = set()  # every allocation-row column is filled
    background = set(PARTICIPANT_COLUMNS) - {'duration'}
    blanks = Counter(k for r in exp1 for k, v in r.items() if v == '' and k not in background)
    assert all(k in optional for k in blanks)
    # Background columns are blank only for the participant who left after round 1.
    assert {r['participant_id'] for r in table if any(r[k] == '' for k in background)} <= {'PG2B_438'}
    assert not any(v == '' for r in hist for v in r.values())
    assert all(k == 'answer_text' for r in post for k, v in r.items() if v == '')
    assert set(questionnaire_block(r) for r in table if r['stage'] not in TEXT_STAGES + ('comprehension',)) == {block for block, _, _ in BLOCKS}
    response_blank = sum(r['response'] == '' for r in table)
    assert len(people) == len(sessions)
    assert len(table) == len(exp1) + len(hist) + len(post)
    # Records: one per participant, required keys, condition-specific instructions.
    assert len(records) == len({r['participant_id'] for r in records}) == len(supported)
    by_pid = {}
    for r in exp1:
        by_pid.setdefault(r['participant_id'], []).append(r)
    hist_by_pid = {}
    for r in hist:
        hist_by_pid.setdefault(r['participant_id'], []).append(r)
    source_by_pid = {f"PG2B_{int(r['source_row']):03d}": r for r in supported}
    post_by_pid = {}
    for r in post:
        post_by_pid.setdefault(r['participant_id'], []).append(r)
    lengths, spans_total, answers_in_context = [], 0, 0
    post_answers = post_blank = participant_fields = 0
    message_use = Counter()
    for rec in records:
        assert {'text', 'experiment', 'participant_id', 'metadata'} <= set(rec)
        assert rec['experiment'] == EXPERIMENT
        meta, text, pid = rec['metadata'], rec['text'], rec['participant_id']
        assert meta['training_allowed'] is True and meta['publication_allowed'] is True
        cond = m['condition_values'][source_by_pid[pid]['FL_43_DO']]
        assert meta['treatment'] == cond
        rows = sorted(by_pid[pid], key=game_of)
        assert {r['treatment'] for r in rows} == {cond}
        n = len(rows)
        assert meta['prepared_rounds'] == list(range(1, n + 1))
        assert meta['session_designation'] == ('full session' if n == 2 else 'incomplete session')
        # Participant fields: every background answer and the duration, unchanged from the source.
        src = source_by_pid[pid]
        for field, column in PARTICIPANT_COLUMNS.items():
            value = rec[field]
            assert (str(value) if value is not None else '') == src[column], (pid, field)
        participant_fields += 1
        # Response marking: allocations in order with the CSV values; every other answer checked below.
        found = [(int(a), int(b)) for a, b in SPAN.findall(text)]
        assert found == [allocation(r['response']) for r in rows]
        assert [r['response'] for r in rows] == [f'account_1={a}; account_2={b}' for a, b in found]
        # Comprehension answers: participant-specific and verbatim, in the comprehension field, not the text.
        assert [h['question_id'] for h in hist_by_pid[pid]] == list(QUESTIONS)
        assert [(c['question'], c['answer']) for c in rec['comprehension']] == [
            (h['question_text'], source_by_pid[pid][h['question_id']]) for h in hist_by_pid[pid]]
        for h in hist_by_pid[pid]:
            assert h['question_text'] not in text
            answers_in_context += 1
        assert text.index(REMINDER_PARAGRAPHS[0]) < text.index('\n\nRound 1\n\n')
        # Post-choice questionnaire: in fields, verbatim, feelings in recorded order; never in text.
        items = sorted(post_by_pid.get(pid, []), key=lambda r: int(r['item_order']))
        assert len(items) == (POST_ITEMS if n == 2 else 0)
        if items:
            emotion_order = src['Emot React_DO'].split('|')
            assert [r['question_id'] for r in items if r['block'] == 'feelings'] == emotion_order
            assert rec['feelings_display_order'] == [FEELINGS[q] for q in emotion_order]
            wording = {r['question_id']: (r['question_text'], r['response_scale']) for r in items}
            fielded = {**{q: rec['estimates'][n] for q, n in ESTIMATES.items()},
                       **{q: rec['feelings'][n] for q, n in FEELINGS.items()},
                       **{q: rec['authority'][n] for q, n in AUTHORITY.items()},
                       'manipulationcheck': rec['manipulation_check']}
            assert set(fielded) == set(wording)
            for q, got in fielded.items():
                assert got['answer'] == (src[q] or None) and (got['question'], got['options']) == wording[q], (pid, q)
            # The readable summary lists every item once, outside the text.
            assert rec['questionnaire_text'].count('\n- ') == len(items)
            assert rec['questionnaire_text'] not in text
            for r in items:
                assert r['answer_text'] == src[r['question_id']]
                assert r['question_text'] not in text
                post_answers += 1
                post_blank += r['answer_text'] == ''
        else:
            assert all(rec[k] is None for k in QUESTIONNAIRE_FIELDS) and rec['questionnaire_text'] is None
        # Only the game is marked: the allocations.
        assert 'You answer:' not in text and PREFACE not in text
        assert text.count('<<') == text.count('>>') == len(re.findall(r'<<[^<>]+>>', text)) == 2 * n
        assert [r['response_order'] for r in rows] == [str(i) for i in range(n)]
        spans_total += n
        assert meta['post_choice_items_in_fields'] == len(items)
        assert all('You answer' not in s for s in re.findall(r'<<[^>]*>>', text))
        # Condition-specific round-2 message; never the other condition's text.
        other = {c: msg for c, msg in MESSAGES.items() if c != cond}
        if n == 2:
            assert f'{MESSAGE_LEAD} {MESSAGES[cond]}' in text
            message_use[cond] += 1
        else:
            assert 'ROUND 2' not in text and 'Round 2' not in text
        assert not any(msg in text for msg in other.values())
        # Identifiers and source labels stay outside text.
        for token in (pid, 'Controlcondition', 'TrustManipulation', 'Q56', 'Q133', 'FL_43'):
            assert token not in text
        lengths.append(len(text.encode('utf-8')))

    # Token limit: byte-level BPE emits at least one byte per token, so
    # UTF-8 bytes + 1 (BOS) is a strict upper bound on Llama-3 token counts.
    upper_bound = max(lengths) + 1
    assert upper_bound < TOKEN_LIMIT

    # Mapping sanity check (never used in text): the trust message should raise
    # reported trust on the manipulation check relative to control.
    trusting = {}
    for value, cond in m['condition_values'].items():
        answers = [r['manipulationcheck'] for r in supported if r['FL_43_DO'] == value and r['manipulationcheck']]
        trusting[cond] = round(sum(a in ('Trust', 'Strong trust') for a in answers) / len(answers), 3)
    assert trusting['trust'] > trusting['control']

    conditions = Counter(r['metadata']['treatment'] for r in records)
    sessions = Counter(r['metadata']['session_designation'] for r in records)
    alloc_by_cond = Counter(r['treatment'] for r in exp1)
    result = {
        'status': 'passed',
        'model_loaded': False, 'trainer_created': False, 'training_allowed': True,
        'source_rows': len(source),
        'source_rows_without_allocation': len(excluded),
        'participants': len(records),
        'participants_by_condition': dict(sorted(conditions.items())),
        'participants_by_session': dict(sorted(sessions.items())),
        'allocations': len(exp1),
        'allocations_by_condition': dict(sorted(alloc_by_cond.items())),
        'allocations_match_source_exactly': True,
        'comprehension_answers_in_fields': answers_in_context,
        'post_choice_items_in_fields': post_answers,
        'post_choice_items_not_answered': post_blank,
        'post_choice_items_in_text': 0,
        'records_with_participant_fields': participant_fields,
        'round2_messages_by_condition': dict(sorted(message_use.items())),
        'cross_condition_text_found': False,
        'manipulation_check_trust_share_by_condition': trusting,
        'supervised_spans': spans_total,
        'supervised_spans_equal_game_responses': spans_total == len(exp1),
        'missing_values_exp1': {k: blanks[k] for k in sorted(optional)},
        'exp1_rows': len(table),
        'exp1_rows_by_stage': dict(Counter(r['stage'] for r in table)),
        'exp1_blank_responses': response_blank,
        'text_bytes_max': max(lengths), 'text_bytes_min': min(lengths),
        'token_upper_bound_max': upper_bound, 'token_limit': TOKEN_LIMIT,
        'token_bound_method': 'UTF-8 bytes + BOS; strict upper bound for byte-level BPE',
        'instructions_verbatim_from_materials': 'checked by preprocess_data.py',
        'archive_reproduces_byte_identical': True,
        'jsonl_sha256': hashlib.sha256(payload).hexdigest(),
        'archive_sha256': hashlib.sha256(archive_before).hexdigest()}
    result['study3'] = check_study3([r for r in all_records if r['experiment'] == S3_EXPERIMENT])
    result['study1'] = check_study1([r for r in all_records if r['experiment'] == S1_EXPERIMENT])
    result['study2a'] = check_study2a([r for r in all_records if r['experiment'] == S2A_EXPERIMENT])
    result['study4'] = check_study4([r for r in all_records if r['experiment'] == S4_EXPERIMENT])
    result['study2b_punisher'] = check_study2bp([r for r in all_records if r['experiment'] == S2BP_EXPERIMENT])
    assert len(all_records) == len(records) + sum(result[s]['participants'] for s in
                                                  ('study3', 'study1', 'study2a', 'study4', 'study2b_punisher'))
    return result


def check_study3(records):
    """Study 3 (exp2.csv): every allocation and punishment answer once, with the recorded condition."""
    source = read_csv(S3_SOURCE)
    table = read_csv(HERE/'processed_data/exp2.csv')
    assert list(table[0]) == S3_FIELDS
    played = [r for r in source if r['Q56_1'] != '' or r['Q56_2'] != '']
    conditions = S3_check_alignment(source)
    placed = {f"PG3_{int(r['source_row']):03d}": r for r in played}
    assert [r['participant_id'] for r in records] == list(placed)
    by_pid = {}
    for r in table:
        by_pid.setdefault(r['participant_id'], []).append(r)
    lengths, spans, punish, blank_punish, over_max = [], 0, 0, 0, 0
    by_condition, sessions = Counter(), Counter()
    for rec in records:
        pid, text, meta, src = rec['participant_id'], rec['text'], rec['metadata'], placed[rec['participant_id']]
        cond = conditions[src['source_row']]
        assert meta['treatment'] == cond and 'treatment_source' not in meta
        assert {r['treatment'] for r in by_pid[pid]} == {cond}
        assert meta['training_allowed'] is True and meta['publication_allowed'] is True
        by_condition[cond] += 1; sessions[meta['session_designation']] += 1
        assert meta['session_designation'] == ('full session' if src['Finished'] == 'True' else 'incomplete session')
        # Allocations in order, then punishment answers in band order; nothing else marked.
        assert [(int(a), int(b)) for a, b in SPAN.findall(text)] == [
            (int(src['Q56_1']), int(src['Q56_2'])), (int(src['Q133_1']), int(src['Q133_2']))]
        answers = re.findall(r'<<([^<>]+)>>', text)
        expected = [src['Q56_1'], src['Q56_2'], src['Q133_1'], src['Q133_2']]
        assert [c['answer'] for c in rec['comprehension']] == [src[q] for q in QUESTIONS]
        assert not any(c['question'] in text for c in rec['comprehension'])
        game = [r for r in by_pid[pid] if r['stage'] in S3_TEXT_STAGES]
        assert [r['response_order'] for r in game] == [str(i) for i in range(len(game))]
        assert not any(r['response_order'] for r in by_pid[pid] if r['stage'] not in S3_TEXT_STAGES)
        reached = any(src[c] for c in S3_PUNISHMENT)
        expected += [src[c] for c in S3_PUNISHMENT if src[c]] if reached else []
        assert answers == expected, pid
        punish += sum(bool(src[c]) for c in S3_PUNISHMENT)
        blank_punish += sum(not src[c] for c in S3_PUNISHMENT) if reached else 0
        over_max += any(src[c] and int(src[c]) > 15 for c in S3_PUNISHMENT)
        assert text.count('<<') == text.count('>>') == len(answers)
        assert (S3_PUNISHMENT_PARAGRAPHS[0] in text) == reached
        assert text.index('\n\nRound 2\n\n') < (text.index(S3_PUNISHMENT_PARAGRAPHS[0]) if reached else len(text))
        # Exactly one round-2 message: the recorded condition's.
        assert f'{S3_MESSAGE_LEAD} {S3_MESSAGES[cond]}' in text
        assert not any(m in text for c, m in S3_MESSAGES.items() if c != cond)
        # Questionnaire and background in fields, verbatim; none of the questionnaire wording in text.
        wording = {r['question_id']: (r['question'], r['response_set']) for r in by_pid[pid]
                   if r['stage'] not in S3_TEXT_STAGES + ('comprehension',)}
        fielded = {**{q: rec['estimates'][n] for q, n in ESTIMATES.items()},
                   **{q: rec['feelings'][n] for q, n in FEELINGS.items()}, 'manipulationcheck': rec['manipulation_check']}
        assert set(fielded) == set(wording)
        for q, got in fielded.items():
            assert got['answer'] == (src[q] or None) and (got['question'], got['options']) == wording[q], (pid, q)
            assert got['question'] not in text
        assert rec['questionnaire_text'].count('\n- ') == len(wording)
        for field, column in PARTICIPANT_COLUMNS.items():
            assert (str(rec[field]) if rec[field] is not None else '') == src[column], (pid, field)
        for token in (pid, 'Q56', 'Q133', 'Q134', 'manipulation', 'Did we express trust'):
            assert token not in text
        spans += len(answers); lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < TOKEN_LIMIT
    # Sanity check on the recorded condition (never used in text): the trust message should raise reported
    # trust on the manipulation check, and the distrust message lower it, relative to control.
    trusting = {}
    for cond in sorted(by_condition):
        answers = [placed[p]['manipulationcheck'] for p in placed
                   if conditions[placed[p]['source_row']] == cond and placed[p]['manipulationcheck']]
        trusting[cond] = round(sum(a in ('Trust', 'Strong trust') for a in answers) / len(answers), 3)
    assert trusting['trust'] > trusting['control'] > trusting['distrust']
    allocations = sum(r['stage'] == 'contribution' for r in table)
    return {'source_rows': len(source), 'source_rows_without_allocation': len(source) - len(played),
            'participants': len(records), 'participants_by_condition': dict(sorted(by_condition.items())),
            'participants_by_session': dict(sorted(sessions.items())),
            'manipulation_check_trust_share_by_condition': trusting,
            'allocations': allocations, 'punishment_answers': punish, 'punishment_items_unanswered': blank_punish,
            'participants_entering_more_than_15': over_max,
            'economic_choices': allocations, 'supervised_spans': spans,
            'exp2_rows': len(table), 'exp2_rows_by_stage': dict(Counter(r['stage'] for r in table)),
            'token_upper_bound_max': max(lengths) + 1}

def check_study1(records):
    """Study 1 (exp3.csv): every allocation once, the recorded condition's message only, answers verbatim."""
    source = read_csv(S1_SOURCE)
    table = read_csv(HERE/'processed_data/exp3.csv')
    assert list(table[0]) == S1_FIELDS
    placed = {f"{S1_PREFIX}_{int(r['source_row']):03d}": r for r in source if r['R1_IndInv'] != '' and r['cond'] != ''}
    assert [r['participant_id'] for r in records] == list(placed)
    by_pid = {}
    for r in table:
        by_pid.setdefault(r['participant_id'], []).append(r)
    by_condition, sessions, lengths, spans = Counter(), Counter(), [], 0
    for rec in records:
        pid, text, meta, src = rec['participant_id'], rec['text'], rec['metadata'], placed[rec['participant_id']]
        cond = S1_CONDITION_VALUES[src['cond']]
        assert meta['treatment'] == cond and {r['treatment'] for r in by_pid[pid]} == {cond}
        assert meta['training_allowed'] is True and meta['publication_allowed'] is True
        by_condition[cond] += 1; sessions[meta['session_designation']] += 1
        expected = [(int(src[a]), int(src[b])) for a, b in S1_ALLOCATION_COLUMNS if src[a] != '']
        assert [(int(a), int(b)) for a, b in SPAN.findall(text)] == expected
        assert re.findall(r'<<([^<>]+)>>', text) == [str(v) for pair in expected for v in pair]
        assert [c['answer'] for c in rec['comprehension']] == [src[q] for q in S1_COMPREHENSION]
        assert not any(c['question'] in text for c in rec['comprehension'])
        assert all(S_tidy(p) in text for p in S1_ROUND_ONE_PARAGRAPHS if not p.startswith('DECISION in ROUND'))
        if len(expected) == 2:
            assert f'{S3_MESSAGE_LEAD} {S1_MESSAGES[cond]}' in text
            assert not any(m in text for c, m in S1_MESSAGES.items() if c != cond)
            assert rec['manipulation_check']['answer'] == (src['manipulationcheck'] or None)
            for q, name in S1_ESTIMATES.items():
                assert rec['estimates'][name]['answer'] == (src[q] or None)
                assert rec['estimates'][name]['question'] not in text
            for q, name in S1_FEELINGS.items():
                assert rec['feelings'][name]['answer'] == (src[q] or None)
            order = sorted(S1_FEELINGS, key=lambda c: int(src[S1_FEELING_ORDER[c]]))
            assert rec['feelings_display_order'] == [S1_FEELINGS[c] for c in order]
        else:
            assert '\n\nRound 2\n\n' not in text and rec['manipulation_check'] is None
        for field in ('gender', 'age'):
            assert (str(rec[field]) if rec[field] is not None else '') == src[field], (pid, field)
        for token in (pid, 'compr', 'R1_', 'R2_', 'manipulation', 'Did we express trust', 'FL_43'):
            assert token not in text
        spans += len(expected) * 2; lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < TOKEN_LIMIT
    trusting = {}
    for cond in sorted(by_condition):
        answers = [r['manipulationcheck'] for r in placed.values()
                   if S1_CONDITION_VALUES[r['cond']] == cond and r['manipulationcheck']]
        trusting[cond] = round(sum(a in ('Trust', 'Strong trust') for a in answers) / len(answers), 3)
    assert trusting['trust'] > trusting['control'] > trusting['distrust']
    allocations = sum(r['stage'] == 'contribution' for r in table)
    return {'source_rows': len(source),
            'source_rows_without_allocation': sum(r['R1_IndInv'] == '' for r in source),
            'participants_without_recorded_condition_left_out': sum(r['R1_IndInv'] != '' and r['cond'] == '' for r in source),
            'participants': len(records), 'participants_by_condition': dict(sorted(by_condition.items())),
            'participants_by_session': dict(sorted(sessions.items())),
            'manipulation_check_trust_share_by_condition': trusting,
            'allocations': allocations, 'supervised_spans': spans,
            'exp3_rows': len(table), 'exp3_rows_by_stage': dict(Counter(r['stage'] for r in table)),
            'token_upper_bound_max': max(lengths) + 1}


def check_study2a(records):
    """Study 2a (exp4.csv): both allocations, then every punishment answer once, the recorded condition's message."""
    source = read_csv(S2A_SOURCE)
    table = read_csv(HERE/'processed_data/exp4.csv')
    assert list(table[0]) == S2A_FIELDS
    placed = {f"{S2A_PREFIX}_{int(r['source_row']):03d}": r for r in source if r['R1_IndInv'] != ''}
    assert [r['participant_id'] for r in records] == list(placed)
    by_pid = {}
    for r in table:
        by_pid.setdefault(r['participant_id'], []).append(r)
    by_condition, sessions, lengths, spans = Counter(), Counter(), [], 0
    punish = blank_punish = 0
    for rec in records:
        pid, text, meta, src = rec['participant_id'], rec['text'], rec['metadata'], placed[rec['participant_id']]
        cond = S1_CONDITION_VALUES[src['cond']]
        assert meta['treatment'] == cond and {r['treatment'] for r in by_pid[pid]} == {cond}
        assert meta['training_allowed'] is True and meta['publication_allowed'] is True
        by_condition[cond] += 1; sessions[meta['session_designation']] += 1
        expected = [(int(src[a]), int(src[b])) for a, b in S1_ALLOCATION_COLUMNS]
        assert [(int(a), int(b)) for a, b in SPAN.findall(text)] == expected
        reached = any(src[c] for c in S2A_PUNISHMENT)
        answers = [str(v) for pair in expected for v in pair] + ([src[c] for c in S2A_PUNISHMENT if src[c]] if reached else [])
        assert re.findall(r'<<([^<>]+)>>', text) == answers, pid
        assert text.count('<<') == text.count('>>') == len(answers)
        assert text.count('you would deduct ___ pennies.') == (sum(not src[c] for c in S2A_PUNISHMENT) if reached else 0)
        punish += sum(bool(src[c]) for c in S2A_PUNISHMENT)
        blank_punish += sum(not src[c] for c in S2A_PUNISHMENT) if reached else 0
        game = [r for r in by_pid[pid] if r['stage'] in S2A_TEXT_STAGES]
        assert [r['response_order'] for r in game] == [str(i) for i in range(len(game))]
        assert [c['answer'] for c in rec['comprehension']] == [src[q] for q in S1_COMPREHENSION]
        assert not any(c['question'] in text for c in rec['comprehension'])
        assert all(S_tidy(p) in text for p in S2A_ROUND_ONE_PARAGRAPHS if not p.startswith('DECISION in ROUND'))
        assert (S2A_PUNISHMENT_PARAGRAPHS[0] in text) == reached
        assert text.index('\n\nRound 2\n\n') < (text.index(S2A_PUNISHMENT_PARAGRAPHS[0]) if reached else len(text))
        assert f'{S3_MESSAGE_LEAD} {S2A_MESSAGES[cond]}' in text
        assert not any(m in text for c, m in S2A_MESSAGES.items() if c != cond)
        assert meta['session_designation'] == ('full session' if reached else 'incomplete session')
        if reached:
            assert rec['manipulation_check']['answer'] == (src['manipulationcheck'] or None)
            for q, name in S1_ESTIMATES.items():
                assert rec['estimates'][name]['answer'] == (src[q] or None)
                assert rec['estimates'][name]['question'] not in text
            for q, name in S1_FEELINGS.items():
                assert rec['feelings'][name]['answer'] == (src[q] or None)
            order = sorted(S1_FEELINGS, key=lambda c: int(src[S1_FEELING_ORDER[c]]))
            assert rec['feelings_display_order'] == [S1_FEELINGS[c] for c in order]
        else:
            assert rec['manipulation_check'] is None and rec['estimates'] is None
        for field in ('gender', 'age'):
            assert (str(rec[field]) if rec[field] is not None else '') == src[field], (pid, field)
        for token in (pid, 'compr', 'R1_', 'R2_', 'Punish_', 'manipulation', 'Did we express trust', 'FL_43'):
            assert token not in text
        spans += len(answers); lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < TOKEN_LIMIT
    trusting = {}
    for cond in sorted(by_condition):
        answers = [r['manipulationcheck'] for r in placed.values()
                   if S1_CONDITION_VALUES[r['cond']] == cond and r['manipulationcheck']]
        trusting[cond] = round(sum(a in ('Trust', 'Strong trust') for a in answers) / len(answers), 3)
    assert trusting['trust'] > trusting['control'] > trusting['distrust']
    return {'source_rows': len(source),
            'source_rows_without_allocation': sum(r['R1_IndInv'] == '' for r in source),
            'participants': len(records), 'participants_by_condition': dict(sorted(by_condition.items())),
            'participants_by_session': dict(sorted(sessions.items())),
            'manipulation_check_trust_share_by_condition': trusting,
            'allocations': sum(r['stage'] == 'contribution' for r in table),
            'punishment_answers': punish, 'punishment_items_unanswered': blank_punish,
            'supervised_spans': spans,
            'exp4_rows': len(table), 'exp4_rows_by_stage': dict(Counter(r['stage'] for r in table)),
            'token_upper_bound_max': max(lengths) + 1}


def _marked(text):
    return re.findall(r'<<([^<>]+)>>', text)


def check_study4(records):
    """Study 4 (exp5.csv): each round's message for the recorded condition, every answer once, in order."""
    source = read_csv(S4_SOURCE)
    table = read_csv(HERE/'processed_data/exp5.csv')
    assert list(table[0]) == S4_FIELDS
    placed = {f"{S4_PREFIX}_{int(r['source_row']):03d}": r for r in source if r['R1_IndInv'] != '' and r['cond'] != ''}
    assert [r['participant_id'] for r in records] == list(placed)
    by_condition, sessions, lengths, punish, over_max = Counter(), Counter(), [], 0, 0
    for rec in records:
        pid, text, meta, src = rec['participant_id'], rec['text'], rec['metadata'], placed[rec['participant_id']]
        cond = S1_CONDITION_VALUES[src['cond']]
        assert meta['treatment'] == cond and meta['training_allowed'] is True and meta['publication_allowed'] is True
        by_condition[cond] += 1; sessions[meta['session_designation']] += 1
        expected = [(int(src[a]), int(src[b])) for a, b in S4_ALLOCATION_COLUMNS if src[a] != '']
        assert [(int(a), int(b)) for a, b in SPAN.findall(text)] == expected
        answers = [str(v) for pair in expected for v in pair]
        for r in (1, 2):
            if any(src[c] for c in S4_PUNISHMENT[r]):
                answers += [src[c] for c in S4_PUNISHMENT[r] if src[c]]
                assert S4_pages()[r][0] in text
                assert text.index('\n\nRound 3\n\n') < text.index(S4_pages()[r][0])
            else:
                assert S4_pages()[r][0] not in text
            punish += sum(bool(src[c]) for c in S4_PUNISHMENT[r])
            over_max += any(src[c] and int(src[c]) > 15 for c in S4_PUNISHMENT[r])
        assert _marked(text) == answers, pid
        assert all(S_tidy(p) in text for p in S4_INTRO_PARAGRAPHS + S4_ROUND_ONE_PARAGRAPHS if not p.startswith('DECISION in ROUND'))
        if len(expected) == 3:
            assert f'{S3_MESSAGE_LEAD} {S4_MESSAGES[cond]}' in text
            assert f'{S4_ROUND_THREE_LEAD} {S4_ROUND_THREE_MESSAGES[cond]}' in text
            assert not any(m in text for c, m in S4_MESSAGES.items() if c != cond)
        else:
            assert '\n\nRound 2\n\n' not in text
        if meta['session_designation'] == 'full session':
            for q, name in S1_FEELINGS.items():
                assert rec['feelings'][name]['answer'] == src[q]
            assert rec['feelings_display_order'] == [S1_FEELINGS[c] for c in
                                                     sorted(S1_FEELINGS, key=lambda c: int(src[S1_FEELING_ORDER[c]]))]
        assert [c['answer'] for c in rec['comprehension']] == [src[q] for q in S1_COMPREHENSION]
        for field in ('gender', 'age'):
            assert (str(rec[field]) if rec[field] is not None else '') == src[field], (pid, field)
        for token in (pid, 'compr', 'R1_', 'R2_', 'R3_', 'Punish_', 'FL_43', 'Next, you will engage', 'I would'):
            assert token not in text
        lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < TOKEN_LIMIT
    return {'source_rows': len(source),
            'source_rows_without_allocation': sum(r['R1_IndInv'] == '' for r in source),
            'participants_without_recorded_condition_left_out': sum(r['R1_IndInv'] != '' and r['cond'] == '' for r in source),
            'participants': len(records), 'participants_by_condition': dict(sorted(by_condition.items())),
            'participants_by_session': dict(sorted(sessions.items())),
            'session_status': dict(Counter(r['session_status'] for r in table if r['stage'] == 'comprehension' and r['question_id'] == 'compr1')),
            'allocations': sum(r['stage'] == 'contribution' for r in table), 'punishment_answers': punish,
            'participants_entering_more_than_15': over_max,
            'exp5_rows': len(table), 'exp5_rows_by_stage': dict(Counter(r['stage'] for r in table)),
            'token_upper_bound_max': max(lengths) + 1}


def check_study2bp(records):
    """Study 2b punishers (exp6.csv): allocations, deductions and the message choice, in order, once."""
    source = read_csv(S2BP_SOURCE)
    table = read_csv(HERE/'processed_data/exp6.csv')
    assert list(table[0]) == S2BP_FIELDS
    placed = {f"{S2BP_PREFIX}_{int(r['source_row']):03d}": r for r in source if r['R1_IndInv'] != ''}
    assert [r['participant_id'] for r in records] == list(placed)
    choices, sessions, lengths, punish = Counter(), Counter(), [], 0
    for rec in records:
        pid, text, meta, src = rec['participant_id'], rec['text'], rec['metadata'], placed[rec['participant_id']]
        (set_column,) = [c for c in S2BP_MESSAGE_SETS if src[c]]
        choice = src[set_column]
        choices[(set_column, choice == S2BP_KEEP)] += 1; sessions[meta['session_designation']] += 1
        answers = [src['R1_IndInv'], src['R1_GroupInv']] + [src[c] for c in S2BP_PUNISHMENT[1] if src[c]] + [choice]
        answers += [src['R2_IndInv'], src['R2_GroupInv']]
        if choice == S2BP_KEEP:
            answers += [src[c] for c in S2BP_PUNISHMENT[2] if src[c]]
        assert _marked(text) == answers, pid
        punish += sum(bool(src[c]) for c in S2BP_PUNISHMENT[1] + S2BP_PUNISHMENT[2])
        assert all(S_tidy(p) in text for p in S2BP_ROUND_ONE_PARAGRAPHS if not p.startswith('DECISION in ROUND'))
        assert text.index(S2BP_ROLE_PARAGRAPHS[0]) < text.index('\n\nRound 1\n\n')
        assert MESSAGE_LEAD not in text and not any(m in text for m in MESSAGES.values())
        assert [c['answer'] for c in rec['comprehension']] == [src[q] for q in S1_COMPREHENSION]
        for q, name in S1_ESTIMATES.items():
            assert rec['estimates'][name]['answer'] == (src[q] or None)
        for token in (pid, 'compr', 'Q51', 'Q52', 'Q53', 'Punish_', 'Next, you will engage', 'I would'):
            assert token not in text
        lengths.append(len(text.encode('utf-8')))
    return {'source_rows': len(source),
            'source_rows_without_allocation': sum(r['R1_IndInv'] == '' for r in source),
            'participants': len(records), 'participants_by_session': dict(sorted(sessions.items())),
            'message_choices': {f"{s} {'keep' if k else 'remove'}": n for (s, k), n in sorted(choices.items())},
            'punishment_answers': punish,
            'exp6_rows': len(table), 'exp6_rows_by_stage': dict(Counter(r['stage'] for r in table)),
            'token_upper_bound_max': max(lengths) + 1}


if __name__ == '__main__':
    import sys
    preprocess(sys.argv[1] if len(sys.argv) > 1 else None)
