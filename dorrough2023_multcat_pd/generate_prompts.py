"""Dorrough et al. 2023: the study-specific part of the prompts (wording, stage sentence, label names).
The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Participant-facing text is verbatim from the Qualtrics survey export (original_data/survey.docx);
preprocess_data.py checks every paragraph against it.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields, type_value, type_label
from scripts import render_prompts as shared
from scripts.render_prompts import item, mark, questionnaire_text, read_csv, source_row

GROUPS = ['Green Dot Triangles', 'Green Line Triangles', 'Blue Dot Triangles', 'Blue Line Triangles',
          'Green Dot Squares', 'Green Line Squares', 'Blue Dot Squares', 'Blue Line Squares']
# Decision blocks in survey-flow order (fixed; not under a randomizer), with their source columns.
DECISIONS = list(zip(GROUPS, ['Contribution_BT_2', 'Q144_1', 'Q149_1', 'Q154_1',
                              'Q203_1', 'Q216_1', 'Q229_1', 'Q242_1']))
SHAPES = {'1': 'Square', '2': 'Triangle'}
COLORS = {'1': 'Green', '2': 'Blue'}
TEXTURES = {'1': 'Dot', '2': 'Line'}          # options shown as images dots_new.png / lines_new.png
TEXTURE_OPTIONS = {'1': 'dots', '2': 'lines'}

INSTRUCTIONS = [
    'The study consists of eight rounds. In each round, you will be paired with the other person, who also '
    'participates in this study.',
    'After you complete the study, one of the rounds will be randomly selected to determine your additional '
    'earnings. Your potential earnings from the selected round will not depend on your decisions in the other rounds.',
    'You will be asked additional questions about your interaction partners and yourself, and complete a brief '
    'questionnaire.',
]
# Page-navigation text left out of the record text (listed in omissions); kept here for the materials check.
NAVIGATION = ['Important:',
              'Please take your time and read ALL of the instructions below before you click "Continue" (the "Continue" '
              'button will appear after some time). You will not be able to come back to this page afterwards.']
RULES = [
    'The first part consists of eight resource allocation rounds. In each round, you have been randomly assigned to '
    'interact with one other participant. Both of you receive this same set of instructions.',
    '{preferences}',
    'Each of you are given 50 cents for this interaction (in addition to the amount you will receive for '
    'participating in this study).',
    'You will each decide how much of your 50 cents to keep for yourself, and how much (if any) to give to the '
    'other person.',
    'Any money you give to the other person will be doubled. Thus, for every 1 cent you give to the other person, '
    'he or she will receive 2 cents.',
    'For example, if both of you choose to keep all of your 50 cents, then you will each earn 50 cents.',
    'However, if both of you choose to give away all of your 50 cents, then all of the money will be doubled and '
    'each of you will earn 100 cents.',
    'But if the other person sends all of his or her 50 cents to you, while you keep all of your 50 cents for '
    'yourself, you will earn 150 cents, while the other person will earn 0 cents.',
    'Thus, no matter what the other person chooses, one personally loses money by giving money to the other person.',
    'The other participants in this study will actually make decisions. Once you and the other person have chosen '
    'how much to give, this interaction is over. After all participants complete the study, one of the rounds will '
    'be randomly chosen to determine your additional earnings.',
]
# The first screen names three preference dimensions, the repeat screen two (both verbatim).
PREFERENCES_FIRST = ('Before making allocation decisions, we will ask all participants two questions about color, '
                     'geometrical shape and texture preferences. On the decision screen, you will be given a brief '
                     "description of your interaction partner's preferences. Likewise, the interaction partner will "
                     'be informed about your preferences. Other than these explanations, your identities will remain '
                     'completely anonymous during and after the study.')
PREFERENCES_REPEAT = PREFERENCES_FIRST.replace('color, geometrical shape and texture', 'color and geometrical shape')
RETRY_LEAD = ['Your response was not correct.',
              'Please read ALL of the instructions below carefully one more time. You will not be able to come back '
              'to this page after you start the decision task.']
CHECK_QUESTION = ('The question below aims to check whether you have understood the instructions. How much will you '
                  'earn if both of you choose to: (a) give away all of your 50 cents; (b) keep all of your 50 cents? '
                  'Please select the option that gives the correct answer both for (a) AND (b).')
CHECK_OPTIONS = {
    '1': '(a) I will earn 50 cents, if both of us give away all of your 50 cents. (b) I will earn 50 cents, if both of us keep all of your 50 cents.',
    '2': '(a) I will earn 50 cents, if both of us give away all of your 50 cents. (b) I will earn 100 cents, if both of us keep all of your 50 cents.',
    '4': '(a) I will earn 100 cents, if both of us give away all of your 50 cents. (b) I will earn 50 cents, if both of us keep all of your 50 cents.',
    '5': '(a) I will earn 100 cents, if both of us give away all of your 50 cents. (b) I will earn 100 cents, if both of us keep all of your 50 cents.',
}
CHECK_CORRECT = '4'
PREFERENCE_INTRO = ['Before making allocation decisions, we will ask you three questions about color, geometrical '
                    'shape, and texture preferences. You will be assigned to one of eight groups in this study '
                    'depending on your preferences.',
                    "On the decision screen, you will be given a brief description of your interaction partner's "
                    'preferences and group. Likewise, the interaction partner will be notified of your group membership.']
PREFERENCE_QUESTIONS = [('own_shape', 'Which of the following shapes would you prefer?', SHAPES),
                        ('own_color', 'Which of the following colors would you prefer?', COLORS),
                        ('own_texture', 'Which of the following textures would you prefer?', TEXTURE_OPTIONS)]
GROUP_LINE = 'Your group is "{group}":'
GROUP_EXPLANATION = ('Based on the responses to three preference questions, we classify the participants in this study '
                     'into eight groups: Green Dot Triangles, Blue Dot Triangles, Green Line Triangles, Blue Line '
                     'Triangles, Green Dot Squares, Blue Dot Squares, Green Line Squares, Blue Line Squares, which will '
                     'be represented by one of the images below:')
DECISION = ('The allocation below is between you and your interaction partner who is a member of {group}. '
            'How many cents do you wish to give the "{singular}" interaction partner?')
DECISION_OPTIONS = 'slider from 0 to 50 cents'


def decision_text(group):
    # Verbatim quirk: triangle partners are quoted in the singular, square partners in the plural.
    return DECISION.format(group=group, singular=group[:-1] if group.endswith('Triangles') else group)


def shown_decision_text(group):
    """The decision question as printed in the text: verbatim, in full every time (rule 5)."""
    return decision_text(group)


def shown_question(row):
    if row['stage'] != 'decision':
        return row['question']
    group = type_label(row['partner_type'])
    if row['question'] != decision_text(group):
        raise ValueError(f"Unexpected decision wording in {row['question_id']}")
    return shown_decision_text(group)
NEXT = 'Get ready for the next.'  # screen between decisions; not in the text (navigation)


# Questionnaire after the decisions (not part of the game): answers go to JSONL fields.
# Blocks: closeness and expectations were counterbalanced, the eight expectation questions
# randomized, and the export records neither order; norm ratings come last.
CLOSENESS_QUESTION = ('Please select one of the seven pictures below that best describes the relationship between '
                      'you and the other partcipants who are from the following groups.')
CLOSENESS_OPTIONS = 'pictures 1 to 7 (overlapping circles; images not available)'
EXPECTATION_COLUMNS = ['Q294_4', 'Q456_4', 'Q466_4', 'Q476_4', 'Q486_4', 'Q496_4', 'Q506_4', 'Q516_4']
EXPECTATION_OPTIONS = 'slider from 0 to 50 cents'
NORM_QUESTION = 'To what extent do you agree that you should give money to the other participants from following groups?'
NORM_SCALE = {'1': 'Strongly disagree', '2': 'Disagree', '3': 'Somewhat disagree', '4': 'Neither agree nor disagree',
              '5': 'Somewhat agree', '6': 'Agree', '7': 'Strongly agree'}
# (stage, field, column, group, question, options, value labels or None)
QUESTIONNAIRE = (
    [('closeness', 'closeness', f'Q858_{i}', g, f'{CLOSENESS_QUESTION} - {g}', CLOSENESS_OPTIONS, None)
     for i, g in enumerate(GROUPS, 1)]
    + [('expectations', 'expected_amount_cents', c, g, None, EXPECTATION_OPTIONS, None)
       for c, g in zip(EXPECTATION_COLUMNS, GROUPS)]
    + [('norm', 'norm_agreement', f'Q870_{i}', g, f'{NORM_QUESTION} - {g}', ' | '.join(NORM_SCALE.values()), NORM_SCALE)
       for i, g in enumerate(GROUPS, 1)])
QUESTIONNAIRE_FIELDS = ['closeness', 'expected_amount_cents', 'norm_agreement']


def options_text(options):
    return 'Options: ' + '; '.join(options).rstrip('.') + '.'


HERE = Path(__file__).resolve().parent
EXPERIMENTS = {'exp1.csv': 'dorrough2023_multcat_pd_study1b', 'exp2.csv': 'dorrough2023_multcat_pd_study1a'}
# Shared column names from the root CODEBOOK.csv only. No feedback was shown, so there is no feedback column.
FIELDS = standard_fields(['participant_id', 'session_status', 'response_order', 'stage', 'question_id', 'question', 'response_set', 'response', 'participant_type', 'partner_type', 'duration', 'gender', 'age', 'education', 'country_of_residence', 'game'])
# Only game responses (the eight decisions) are marked in the text. Comprehension and preference answers,
# and the questionnaire after the game, are fields beside the text.
GAME_STAGES = ('decision',)
CHECK_STAGES = ('comprehension', 'comprehension_retry', 'preferences')
QUESTIONNAIRE_STAGES = ('closeness', 'expectations', 'norm')


def in_prompt_text(row):
    """True for game responses, which are ordered and marked in the text; False for every other answer."""
    phase = row['stage']
    if phase in GAME_STAGES:
        return True
    if phase in CHECK_STAGES or phase in QUESTIONNAIRE_STAGES:
        return False
    raise ValueError(f'Unmapped stage {phase}')


def decision_position(row):
    """Source-supported match position; unknown stays unknown, never renumbered."""
    return int(row['game']) if row['stage'] == 'decision' and row['game'].isdigit() else None


PARTICIPANT_FIELDS = ['session_status', 'participant_type', 'duration', 'gender',
                      'age', 'education', 'country_of_residence']
OMISSIONS = ['consent form text', 'Prolific ID entry (identifier)',
             'group symbol images on the preference and decision screens (texture options shown by name)',
             'free-text feedback', 'background questions (in participant fields, not text)',
             'comprehension check: in fields, not text',
             'page-navigation text: the "Important: Please take your time and read ALL of the instructions below before you click \"Continue\" ..." note and the "Get ready for the next." screen between decisions',
             'questionnaire after the decisions (closeness, expectations, norm ratings): in fields, not text; '
             'closeness and expectation blocks were counterbalanced and the expectation questions randomized, '
             'and the export records neither order']


# ---- What the participant saw: instructions, the three preference questions and their answers (unmarked;
# they produce the group), the group assignment, then the eight decisions.
SHOWN_STAGES = ('preferences',)


def preamble(rows):
    answers = [shared.shown_answer(r, options_text) for r in rows if r['stage'] == 'preferences']
    return (INSTRUCTIONS + [p.format(preferences=PREFERENCES_FIRST) for p in RULES] + PREFERENCE_INTRO + answers
            + [GROUP_LINE.format(group=type_label(rows[0]['participant_type'])), GROUP_EXPLANATION])


SENTENCES = {'decision': lambda r: f"{options_text([DECISION_OPTIONS])} You give {mark(r['response'])} cents."}


def validate(rows):
    for f in PARTICIPANT_FIELDS:
        if len({r[f] for r in rows}) != 1:
            raise ValueError(f'{f} must be constant within a participant')
    for r in rows:
        in_prompt_text(r)
    game = [r for r in rows if r['stage'] in GAME_STAGES]
    if any(rows.index(q) < rows.index(game[-1]) for q in rows if q['stage'] in QUESTIONNAIRE_STAGES):
        raise ValueError('The questionnaire comes after the game')
    if [decision_position(r) for r in game] != list(range(1, 9)) or [type_label(r['partner_type']) for r in game] != GROUPS:
        raise ValueError('Eight decisions in survey-flow order required')
    if [r['question_id'] for r in rows if r['stage'] == 'preferences'] != [q for q, _, _ in PREFERENCE_QUESTIONS]:
        raise ValueError('The three preference answers, in survey order, are required')
    for r in game:
        if not r['response'].isdigit() or not 0 <= int(r['response']) <= 50:
            raise ValueError('Decision response must be the amount given (0-50 cents)')


# ---- Fields beside the text, named as in this study's questionnaire.
def fields(rows):
    named = {name: {} for name in QUESTIONNAIRE_FIELDS}
    for r in rows:
        if r['stage'] in QUESTIONNAIRE_STAGES:
            value = r['response'] or None
            if value is not None and r['stage'] != 'norm':
                value = int(value)
            named[next(f for ph, f, *_ in QUESTIONNAIRE if ph == r['stage'])][type_label(r['partner_type'])] = item(r, value)
    return {'comprehension': [item(r) for r in rows if r['stage'].startswith('comprehension')],
            'preferences': [item(r) for r in rows if r['stage'] == 'preferences'], **named,
            'questionnaire_text': questionnaire_text([(r['question'], r['response_set'], r['response'])
                                                      for r in rows if r['stage'] in QUESTIONNAIRE_STAGES])}


def metadata(rows):
    return {'session_designation': 'full session',
            'text_contents': 'instructions, preference questions and answers (unmarked), group assignment and '
                             'eight decisions',
            'comprehension_retry': any(r['stage'] == 'comprehension_retry' for r in rows),
            'incentive_type': 'real', 'economic_choices': 8,
            'supervised_targets': 'game responses (the eight decisions)', 'omissions': OMISSIONS,
            'data_redistribution_permission': 'confirmed by data owner; license and conditions not specified'}


def study(experiment):
    return shared.Study(before=shared.with_rounds(lambda e, p, r: [], 'Round {}', ('decision',)), experiment=experiment, sentences=SENTENCES, preamble=preamble, question=shown_question,
                        shown_stages=SHOWN_STAGES,
                        validate=validate, fields=fields, metadata=metadata)


def build_records():
    records = []
    for filename, experiment in EXPERIMENTS.items():
        records += shared.build(HERE / 'processed_data' / filename, lambda rows: study(experiment))
    return records


def generate():
    records = build_records()
    # The materials and the survey were in English, the only language participants saw.
    for record in records:
        record['metadata']['language'] = 'en'
    return shared.write_zip(HERE, records)


if __name__ == '__main__':
    print(f'Generated {len(generate())} records; training and publication remain disabled.')
