"""Columbus, Böhm, Thielmann & Zettler: personality correlates of out-group harm, Study 2: the study-specific part of
the prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never
trains a model.

Two-part online study on Prolific, in English. Part 1 held personality questionnaires only. Part 2 is an intergroup
game (IPD-MD) between two groups of three: 100 tokens split among a green (self), orange (own group) and purple (own
group, at the cost of the other group) pool, one decision. The screen texts are read from the authors' Qualtrics file
(original_data/materials_study_2_part_2.qsf) in the order of its survey flow and converted from HTML to plain text;
the comprehension questions and the unused-questions block are left out.
"""
import html
import json
from pathlib import Path
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'columbus2023_outgroup_harm'
FIELDS = standard_fields(['participant_id', 'session_status', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response'])
POOLS = ('Green pool', 'Orange pool', 'Purple pool')
EMAIL = 'simon@simoncolumbus.com'
SKIPPED_BLOCKS = ('COMPREHENSION_CHECKS',)


def plain(markup):
    """Qualtrics HTML -> the text on the screen: block tags become line breaks, pictures are dropped."""
    text = re.sub(r'<img[^>]*>', '', markup)
    text = re.sub(r'<br\s*/?>|</div>|</p>', '\n', text)
    text = html.unescape(re.sub(r'<[^>]+>', '', text)).replace('\xa0', ' ')
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in text.split('\n')]
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()


def pages():
    """The text pages before the decision, in survey-flow order, and the decision question."""
    survey = json.loads((HERE / 'original_data' / 'materials_study_2_part_2.qsf').read_text(encoding='utf-8'))
    elements = survey['SurveyElements']
    flow = next(e for e in elements if e['Element'] == 'FL')['Payload']['Flow']
    blocks = next(e for e in elements if e['Element'] == 'BL')['Payload']
    blocks = {b['ID']: b for b in (blocks.values() if isinstance(blocks, dict) else blocks)}
    payloads = {e['PrimaryAttribute']: e['Payload'] for e in elements if e['Element'] == 'SQ'}
    shown, decision = [], None
    for step in flow:
        block = blocks.get(step.get('ID'))
        if not block or block['Description'] in SKIPPED_BLOCKS:
            continue
        for entry in block.get('BlockElements', []):
            if entry['Type'] != 'Question':
                continue
            payload = payloads[entry['QuestionID']]
            if payload['DataExportTag'] == 'DECISION':
                decision = plain(payload['QuestionText'])
            elif payload['QuestionType'] == 'DB':
                shown.append(plain(payload['QuestionText']).replace(EMAIL, '[e-mail address]'))
    return shown, decision


PAGES, DECISION = pages()


def validate(rows):
    if len(rows) != 1 or sum(map(int, shared.parts(rows[0]['response']).values())) != 100:
        raise ValueError('One allocation of 100 tokens')


def metadata(rows):
    return {'session_designation': 'Study 2, part 2: the intergroup game',
            'text_contents': 'part-2 welcome, group formation, payment and game instructions, reminder and the '
                             'allocation', 'language': 'en', 'incentive_type': 'real (1 in 10 groups paid on Prolific)',
            'economic_choices': 1, 'supervised_targets': 'tokens allocated to the three pools',
            'omissions': ['part 1 (consent, HEXACO and dark-factor questionnaires)',
                          'the comprehension questions of part 2 (up to three tries each)'],
            'worded_by_us': ['"Green pool: <<...>>, Orange pool: <<...>>, Purple pool: <<...>>." for the sliders',
                             'the researcher\'s e-mail address on the welcome page is written "[e-mail address]"'],
            'data_redistribution_permission': 'OSF project 5d642 (public; no license stated)'}


def sentence(row):
    values = shared.parts(row['response']).values()
    return ', '.join(f'{pool}: {shared.mark(v)}' for pool, v in zip(POOLS, values)) + '.'


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=lambda rows: list(PAGES),
                        sentences={'allocation': sentence}, question_sep={'allocation': '\n\n'},
                        validate=validate, metadata=metadata)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study)


def generate():
    return shared.write_zip(HERE, build_records())
