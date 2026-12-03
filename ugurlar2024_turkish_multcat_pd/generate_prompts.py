"""Uğurlar (2024), Turkish replication of the two-category minimal-group prisoner's dilemma: the study-specific part
of the prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only;
never trains a model.

Participants answered the survey in Turkish. Every paragraph of the text is read from the Qualtrics survey
(original_data/materials/CSEB_3_280920 - Turkish.qsf), HTML and images removed, except four short pieces worded by
us and listed in metadata['worded_by_us']: the names of the two shapes the participant chose between (shown as
pictures), the "Seçenekler" and "Seçiminiz" lead words of the two preference answers, and the response sentence.

ORDER ASSUMED. The four decisions were shown in random order (Qualtrics block randomizer, 4 of 4, evenly
presented), and the export has no display-order columns. The text uses the order of the survey flow: Blue
Triangles, Green Triangles, Green Squares, Blue Squares. The survey ran on Pınar Uğurlar's current Qualtrics
account, so a re-export with the viewing order may replace this guess.
"""
from functools import lru_cache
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
from scripts.render_prompts import item, mark, questionnaire_text

HERE = Path(__file__).resolve().parent
SURVEY = HERE / 'original_data' / 'materials' / 'CSEB_3_280920 - Turkish.qsf'
EXPERIMENT = 'ugurlar2024_turkish_multcat_pd'
FIELDS = standard_fields(['participant_id', 'participant_type', 'session_status', 'duration', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'rt', 'age', 'gender'])
GAME_STAGES = ('decision',)
OTHER_STAGES = ('comprehension', 'comprehension_retry', 'preferences', 'closeness', 'self_concept')
SHOWN_STAGES = ('preferences',)

# Survey questions (QIDs in the .qsf).
OVERVIEW, INSTRUCTIONS, PREFERENCE_INTRO, GROUPS_EXPLAINED = 'QID4', 'QID6', 'QID115', 'QID88'
NAVIGATION_PREFIX = 'ÖNEMLİ: Lütfen “Devam”'   # first paragraph of the instructions page: left out (navigation)
NEXT_SCREEN = 'Diğer soruya hazırlanın.'          # screen between decisions: left out (navigation)
GROUP_SCREEN = {'Mavi Üçgenler': 'QID90', 'Yeşil Kareler': 'QID91', 'Mavi Kareler': 'QID92',
                'Yeşil Üçgenler': 'QID93'}
# The four decision blocks in survey-flow order (the ASSUMED order): data column, group (Turkish), codes.
DECISIONS = [('Contribution_BT', 'Mavi Üçgenler', 'Blue', 'Triangle'),
             ('Contribution_GT', 'Yeşil Üçgenler', 'Green', 'Triangle'),
             ('Contribution_GS', 'Yeşil Kareler', 'Green', 'Square'),
             ('Contribution_BS', 'Mavi Kareler', 'Blue', 'Square')]
COLORS = {'Yeşil': 'Green', 'Mavi': 'Blue'}
# own_shape is answered by clicking one of two pictures, labelled a and b in the export; a is the square and b the
# triangle (the group the survey then shows follows from this answer by its display logic).
SHAPES = {'a': ('kare', 'Square', 'Kareler'), 'b': ('üçgen', 'Triangle', 'Üçgenler')}
OPTIONS_LEAD, CHOICE_LEAD = 'Seçenekler:', 'Seçiminiz:'
DECISION_OPTIONS = '0-1000 TL arası kaydırma çubuğu'


def to_paragraphs(markup):
    """Qualtrics HTML -> paragraphs: images and tags removed, line breaks inside a paragraph joined."""
    markup = re.sub(r'(?i)<img[^>]*>', '', markup)
    markup = re.sub(r'(?i)<br\s*/?>\s*(\n\s*)?<br\s*/?>', '\n\n', markup)
    markup = re.sub(r'(?i)</div>|</p>', '\n\n', markup)
    markup = re.sub(r'(?i)<br\s*/?>', '\n', markup)
    text = html.unescape(re.sub(r'<[^>]+>', '', markup)).replace('\xa0', ' ')
    return [' '.join(p.split()) for p in re.split(r'\n\s*\n', text) if p.strip()]


@lru_cache(maxsize=None)
def survey():
    data = json.loads(SURVEY.read_text(encoding='utf-8-sig'))
    return {e['PrimaryAttribute']: e['Payload'] for e in data['SurveyElements'] if e['Element'] == 'SQ'}


def question_text(qid):
    return to_paragraphs(survey()[qid]['QuestionText'])


def tagged(tag, kind):
    (qid,) = [k for k, q in survey().items() if q.get('DataExportTag') == tag and q['QuestionType'] == kind]
    return qid


def decision_question(column):
    return '\n\n'.join(question_text(tagged(column, 'Slider')))


def own_group(rows):
    """('Mavi Üçgenler', 'type_1=Blue; type_2=Triangle') from the participant_type code."""
    pairs = dict(p.split('=') for p in rows[0]['participant_type'].split('; '))
    color = next(k for k, v in COLORS.items() if v == pairs['type_1'])
    shape = next(v[2] for v in SHAPES.values() if v[1] == pairs['type_2'])
    return f'{color} {shape}'


def preference_answer(row):
    """The preference question and answer, unmarked (rule 3 exception: the answers assign the group)."""
    if row['question_id'] == 'own_shape':
        options, answer = [s[0] for s in SHAPES.values()], SHAPES[row['response']][0]
    else:
        options, answer = list(COLORS), row['response']
    return f"{row['question']} {OPTIONS_LEAD} {'; '.join(options)}. {CHOICE_LEAD} {answer}."


def preamble(rows):
    instructions = question_text(INSTRUCTIONS)
    assert instructions[0].startswith(NAVIGATION_PREFIX), instructions[0]
    paragraphs = question_text(OVERVIEW) + instructions[1:] + question_text(PREFERENCE_INTRO)
    paragraphs += [preference_answer(r) for r in rows if r['stage'] == 'preferences']
    paragraphs += question_text(GROUP_SCREEN[own_group(rows)]) + question_text(GROUPS_EXPLAINED)
    return paragraphs


def decision_sentence(row):
    return f"{OPTIONS_LEAD} {DECISION_OPTIONS}. Partnerinize {mark(row['response'])} lira gönderiyorsunuz."


def rt_text(ms):
    seconds = f'{ms / 1000:.1f}'.removesuffix('.0').replace('.', ',')
    return f'({seconds} saniye)'


def in_prompt_text(row):
    if row['stage'] in GAME_STAGES:
        return True
    if row['stage'] in OTHER_STAGES:
        return False
    raise ValueError(f"Unmapped stage {row['stage']}")


def validate(rows):
    for r in rows:
        in_prompt_text(r)
    games = [int(r['game']) for r in rows if r['stage'] == 'decision']
    if games != sorted(games) or len(set(games)) != len(games):
        raise ValueError('Decisions are numbered in the assumed survey-flow order')
    if sorted(r['question_id'] for r in rows if r['stage'] == 'preferences') != ['own_color', 'own_shape']:
        raise ValueError('Both preference answers are required')


def fields(rows):
    numbers = lambda r: int(r['response']) if r['response'] else None
    return {'comprehension': [item(r) for r in rows if r['stage'].startswith('comprehension')],
            'preferences': [item(r) for r in rows if r['stage'] == 'preferences'],
            'closeness': {r['question_id']: item(r, numbers(r)) for r in rows if r['stage'] == 'closeness'},
            'questionnaire_text': questionnaire_text(
                [(r['question'], r['response_set'], r['response']) for r in rows
                 if r['stage'] in ('closeness', 'self_concept')], heading=None)}


OMISSIONS = [
    'the consent page (everyone included consented)',
    'page navigation: the note "ÖNEMLİ: Lütfen “Devam” seçeneğine basmadan önce ..." at the top of the instructions '
    'and the "Diğer soruya hazırlanın." screen after each decision',
    'pictures: the two shapes of the preference question (named instead), the group symbol under "Grubunuz ...", '
    'the four group symbols under the group explanation, and the symbols of the participant ("Siz:") and the '
    'partner ("Diğer katılımcı:") at the top of each decision page (the partner\'s group is named in the question)',
    'the comprehension question, and for wrong answers the repeated instructions and the second try: in the field '
    '"comprehension", not in the text',
    'the questionnaire after the decisions (closeness to the four groups, in random order, and the self-concept '
    'clarity scale): in the fields "closeness" and "questionnaire_text"',
    'age and gender: in the background fields',
]


def metadata(rows):
    status = rows[0]['session_status']
    decisions = [r for r in rows if r['stage'] == 'decision']
    return {'session_designation': 'full session' if status == 'complete' else 'incomplete session',
            'text_contents': 'instructions, the two preference questions that assign the participant\'s group, the '
                             'group, and the four give-some decisions with a member of each group',
            'language': 'tr', 'incentive_type': 'hypothetical', 'economic_choices': len(decisions),
            'supervised_targets': 'the give-some decisions (0-1000 TL)',
            'decision_order': 'ORDER ASSUMED: the four decision blocks were shown in random order and the export has '
                              'no display-order columns; the text uses the survey-flow order (Mavi Üçgenler, Yeşil '
                              'Üçgenler, Yeşil Kareler, Mavi Kareler)',
            'comprehension_retry': any(r['stage'] == 'comprehension_retry' for r in rows),
            'worded_by_us': ['the shape names "kare" and "üçgen" for the two pictures of the shape question',
                             'the lead words "Seçenekler:" and "Seçiminiz:" before the options and the answer',
                             'the response sentence "Seçenekler: 0-1000 TL arası kaydırma çubuğu. Partnerinize ... '
                             'lira gönderiyorsunuz." and its response time "(... saniye)"'],
            'omissions': list(OMISSIONS),
            'data_redistribution_permission': 'unpublished study shared by the author; licence not yet agreed'}


STUDY = shared.Study(before=shared.with_rounds(lambda e, p, r: [], 'Tur {}', ('decision',)), experiment=EXPERIMENT, preamble=preamble, sentences={'decision': decision_sentence},
                     question_sep={'decision': '\n\n'}, validate=validate, fields=fields, metadata=metadata,
                     shown_stages=SHOWN_STAGES, rt_text=rt_text)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', lambda rows: STUDY)


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    print(f'Generated {len(generate())} records; training and publication remain disabled.')
