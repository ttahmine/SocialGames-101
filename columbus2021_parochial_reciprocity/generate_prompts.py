"""Columbus, Thielmann, Zettler & Böhm: parochial reciprocity: the study-specific part of the prompts. The shared rules
and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Two-part online study on Prolific with US Democrats, in English. Every screen text is read from the authors' Qualtrics
files (original_data/Survey 1.qsf, Survey 2.qsf) and converted from HTML to plain text: tags removed, line breaks
kept, pictures left out. Part 1: the SVO Slider Measure, six items with a Democrat and six with a Republican. Part 2
(the next day): an intergroup game (IPD-MD) between an all-Democrat and an all-Republican group of three: 100 tokens
split among a green (self), orange (own group) and purple (own group, at the cost of the other group) pool, once for
each case of a random draw; beliefs about both groups' allocations came first and are marked as guesses.

Qualtrics randomized the order of the two SVO blocks, of the six items within each block, of the two belief questions
and of the two allocation decisions. The text follows each person's recorded order (original_data/display_order.csv,
from the display-order columns Simon Columbus sent).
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
EXPERIMENT = 'columbus2021_parochial_reciprocity'
FIELDS = standard_fields(['participant_id', 'session_status', 'role', 'game', 'stage', 'round', 'response_order',
                          'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'political_party'])
POOLS = ('Green pool', 'Orange pool', 'Purple pool')
SHOWN = ('belief_other', 'belief_own')


def plain(markup):
    """Qualtrics HTML -> the text on the screen: block tags become line breaks, pictures are dropped."""
    text = re.sub(r'<img[^>]*>', '', markup)
    text = re.sub(r'<br\s*/?>|</div>|</p>', '\n', text)
    text = html.unescape(re.sub(r'<[^>]+>', '', text)).replace('\xa0', ' ')
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in text.split('\n')]
    out = '\n'.join(lines)
    return re.sub(r'\n{3,}', '\n\n', out).strip()


def questions(name):
    survey = json.loads((HERE / 'original_data' / name).read_text(encoding='utf-8'))
    found = {}
    for element in survey['SurveyElements']:
        if element['Element'] == 'SQ':
            found.setdefault(element['Payload']['DataExportTag'], []).append(element['Payload'])
    return found


PART1, PART2 = questions('Survey 1.qsf'), questions('Survey 2.qsf')


def screen(survey, tag, k=0):
    return plain(survey[tag][k]['QuestionText'])


def svo_options(tag):
    """The nine allocations of an SVO item as 'you/other' pairs, in the order shown."""
    payload = PART1[tag][0]
    answers = next(iter(payload['Answers'].values()))
    pairs = []
    for key in payload['AnswerOrder']:
        you, other = re.findall(r'\d+', answers[str(key)]['Display'])
        pairs.append(f'{you}/{other}')
    return pairs


SVO_INSTRUCTIONS = screen(PART1, 'SVO_Instruction')
SVO_PAIRED = {'DEM': screen(PART1, 'Q21'), 'REP': screen(PART1, 'Q22')}
SVO_QUESTION = {'DEM': screen(PART1, 'SVO_DEM_1'), 'REP': screen(PART1, 'SVO_REP_1')}
SVO_OPTIONS = {f'SVO_{g}_{i}': svo_options(f'SVO_{g}_{i}') for g in ('DEM', 'REP') for i in range(1, 7)}
PART1_END = screen(PART1, 'End')
EMAIL = 'simon@simoncolumbus.com'
PART2_PAGES = [screen(PART2, 'INTRO').replace(EMAIL, '[e-mail address]'), screen(PART2, 'DEMOCRAT'),
               screen(PART2, 'PAYMENTS'),
               screen(PART2, 'INSTRUCTION', 0), screen(PART2, 'INSTRUCTION', 1)]
BELIEF_INSTRUCTIONS = screen(PART2, 'BELIEF_INSTRUCTIONS')
IPD_PAGES = [screen(PART2, 'REMINDER', 1), screen(PART2, 'RANDOM_INSTRUCTIONS')]
DECISION = {'DECISION_IMP': screen(PART2, 'DECISION_IMP'), 'DECISION_NOTIMP': screen(PART2, 'DECISION_NOTIMP'),
            'BELIEFS_OTHER': screen(PART2, 'BELIEFS_OTHER'), 'BELIEFS_OWN': screen(PART2, 'BELIEFS_OWN')}


def pools_text(value):
    values = shared.parts(value)
    return ', '.join(f"{pool}: {shared.mark(v)}" for pool, v in zip(POOLS, values.values())) + '.'


def belief_text(row):
    """A belief about a group's allocation: one marked guess per pool."""
    labels = shared.parts(row['response'])
    return ', '.join(f"{pool}: {shared.guess(row, label)}" for pool, label in zip(POOLS, labels)) + '.'


def svo_sentence(row):
    return f"You choose {shared.mark(row['response'])}."


def before(event, previous, rows):
    out = []
    if event['stage'] == 'svo' and (previous is None or previous['partner_type'] != event['partner_type']):
        out.append(SVO_PAIRED[event['partner_type'][:3].upper()])
    if event['stage'] == 'allocation' and previous is not None and previous['stage'] == 'svo':
        out += [PART1_END, 'Part 2'] + PART2_PAGES + [BELIEF_INSTRUCTIONS]
        for row in rows:
            if row['stage'] in SHOWN:
                out += [row['question'], 'Your answer: ' + belief_text(row)]
        out += IPD_PAGES
    return out


def validate(rows):
    stages = [r['stage'] for r in rows if r['response_order']]
    if stages != ['svo'] * 12 + ['allocation'] * 2:
        raise ValueError('Twelve SVO items, then two allocations')
    for row in rows:
        if row['stage'] == 'allocation' and sum(map(int, shared.parts(row['response']).values())) != 100:
            raise ValueError('Allocations sum to 100')


def fields(rows):
    return {'beliefs': {r['question_id']: shared.parts(r['response']) for r in rows if r['stage'] in SHOWN}}


def metadata(rows):
    return {'session_designation': 'both parts of the study (SVO with a Democrat and a Republican; intergroup game)',
            'text_contents': 'SVO instructions and twelve items; the next day, group formation, the intergroup game '
                             'instructions, the beliefs (marked as guesses) and the two allocations',
            'language': 'en', 'incentive_type': 'real (bonuses on Prolific; 1 in 10 paid in part 2)',
            'economic_choices': 14,
            'supervised_targets': 'the twelve SVO choices, the two beliefs (guesses, three pools each) and the two '
                                  'allocations',
            'omissions': ['consent, party affiliation, HEXACO and morality questionnaires of part 1',
                          'the comprehension questions of part 2 (up to three tries each)',
                          'the pictures (SVO example, belief examples)'],
            'worded_by_us': ['"You choose <<you/other>>." for the SVO choices, with each item\'s nine allocations '
                             'written "For you/For other: 85/85, 85/76, ..."',
                             '"Your answer: ..." and "Green pool: <<40>>, ..." for the sliders',
                             '"Part 1" at the start and "Part 2" between the two parts',
                             'the researcher\'s e-mail address in the part-2 welcome page is written "[e-mail address]"'],
            'decision_order': 'as recorded by Qualtrics for each person: SVO block order, item order, belief '
                              'order and decision order (display-order columns sent by the first author)',
            'data_redistribution_permission': 'OSF project f74be (public; no license stated)'}


def question(row):
    if row['stage'] == 'svo':
        return f"{row['question']}\nFor you/For other: {', '.join(SVO_OPTIONS[row['question_id']])}."
    return row['question']


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=lambda rows: ['Part 1', SVO_INSTRUCTIONS], before=before,
                        sentences={'svo': svo_sentence, 'allocation': lambda r: pools_text(r['response'])},
                        question=question, question_sep={'svo': ' ', 'allocation': '\n\n'}, validate=validate,
                        fields=fields, metadata=metadata, shown_stages=SHOWN)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study)


def generate():
    return shared.write_zip(HERE, build_records())
