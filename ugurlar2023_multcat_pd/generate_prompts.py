"""Uğurlar et al. 2020: the study-specific part of the prompts (wording, stage sentence, label names).
The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Participant-facing text is verbatim from the Qualtrics survey prints (original_data/Experiment N - Materials.pdf);
preprocess_data.py checks every paragraph against them.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields, type_value, type_label
from scripts import render_prompts as shared
from scripts.render_prompts import item, mark, questionnaire_text, read_csv, source_row

INSTRUCTIONS = [
    'The study consists of four rounds. In each round, you will be paired with a different person, who also '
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
FIRST_PART = ('The first part consists of four resource allocation rounds. In each round, you have been randomly '
              'assigned to interact with one other participant. Both of you receive this same set of instructions.')
DESCRIPTION = {
    'minimal': ('Before making allocation decisions, we will ask all participants two questions about color and '
                "geometrical shape preferences. On the decision screen, you will be given a brief description of your "
                "interaction partner's preferences. Likewise, the interaction partner will be informed about your "
                'preferences. Other than these explanations, your identities will remain completely anonymous during '
                'and after the study.'),
    'profile': ('On the decision screen, you will be shown an online profile that briefly describes the other '
                'participant. Likewise, the interaction partner will be given an online profile describing you. Other '
                'than these descriptions, your identities will remain completely anonymous during and after the study.'),
}
# The repeat screen after a wrong comprehension answer words the profile sentence slightly differently.
DESCRIPTION_REPEAT = {
    'minimal': DESCRIPTION['minimal'],
    'profile': DESCRIPTION['profile'].replace('Likewise, the interaction partner will be given',
                                              'Likewise, the other participant will be given'),
}
RULES = [
    'Each of you are given 50 cents for this interaction (in addition to the 1 dollar you will receive for '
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
RETRY_LEAD = ['Your response was not correct.',
              'Please read ALL of the instructions below carefully one more time. You will not be able to come back '
              'to this page after you start the decision task.']
NEXT = 'Get ready for the next.'  # screen between decisions; not in the text (navigation)
DECISION_OPTIONS = 'slider from 0 to 50 cents'

# Minimal-group experiment (Experiment 1): two preference questions assign one of four groups.
PREFERENCE_INTRO = ['Before making allocation decisions, we will ask you two questions about color and geometrical '
                    'shape preferences. You will be assigned to one of four groups in this study depending on your '
                    'preferences.',
                    "On the decision screen, you will be given a brief description of your interaction partner's "
                    'preferences and group. Likewise, the interaction partner will be notified of your group membership.']
SHAPE_QUESTION = 'Which of the following shapes would you prefer?'
COLOR_QUESTION = 'Which of the following colors would you prefer?'
SHAPES = {'1': 'square', '2': 'triangle'}      # shown as images; code meaning checked against the decisions
COLORS = {'1': 'Green', '2': 'Blue'}
GROUP_LINE = 'Your group is "{group}":'
GROUP_EXPLANATION = ('Based on the responses to two preference questions, we classify the participants in this study '
                     'into four groups: Green Triangels, Blue Trianles, Green Squares, and Blue Squares, which will be '
                     'represented by one of the images below:')

SPECS = {
    'exp3': dict(materials='Experiment 3 - Materials.pdf', kind='profile', dimension='religion',
        groups={'CL': 'Christian and liberal', 'CC': 'Christian and conservative', 'AL': 'atheist and liberal', 'AC': 'atheist and conservative'},
        own_groups={'1': 'CL', '2': 'CC', '3': 'AL', '4': 'AC'},
        blocks=[('CL', 'Contribution_CL_1', 'Christian and liberal', 'Christian and liberal', False),
                ('CC', 'Contribution_CC_1', 'Christian and conservative', 'Christian and conservative', False),
                ('NL', 'Contribution_AL_1', 'atheist and liberal', 'atheist and liberal', False),
                ('NC', 'Contribution_AC_1', 'atheist and conservative', 'atheist and conservative', True)]),
    'exp2': dict(materials='Experiment 2 - Materials.pdf', kind='profile', dimension='ethnicity',
        groups={'BL': 'black and liberal', 'BC': 'black and conservative', 'WL': 'white and liberal', 'WC': 'white and conservative'},
        own_groups={'1': 'WL', '2': 'WC', '3': 'BL', '4': 'BC'},
        blocks=[('BL', 'Contribution_BL_1', 'black and liberal', 'black and liberal', False),
                ('BC', 'Contribution_BC_1', 'black and conservative', 'black and conservative', False),
                ('WL', 'Contribution_WL_1', 'white and liberal', 'white and liberal', False),
                ('WC', 'Contribution_WC_1', 'white and conservative', 'white and conservative', True)]),
    # name: survey print, kind, decision blocks (display-order block -> source column, partner label, quoted label, "give to")
    'exp1': dict(materials='Experiment 1 - Materials.pdf', kind='minimal', blocks=[
        ('CL', 'Contribution_BT_1', 'a member of Blue Triangles', '"Blue Triangle"', False),
        ('CC', 'Contribution_GT_1', 'a member of Green Triangles', '"Green Triangle"', False),
        ('NL', 'Contribution_GS_1', 'a member of Green Squares', '"Green Square"', False),
        ('NC', 'Contribution_BS_1', 'a member of Blue Squares', '"Blue Square"', True)]),
}


def decision_text(partner, quoted, give_to):
    return (f'The allocation below is between you and your interaction partner who is {partner}. '
            f'How many cents do you wish to give {"to " if give_to else ""}the {quoted} interaction partner?')


def shown_decision_text(partner, quoted, give_to):
    """The decision question as printed in the text: verbatim, in full every time (rule 5)."""
    return decision_text(partner, quoted, give_to)


def shown_question(exp):
    blocks = {b[1]: b for b in SPECS[exp]['blocks']}
    def build(row):
        if row['stage'] != 'decision':
            return row['question']
        block = blocks[row['question_id']]
        if row['question'] != decision_text(*block[2:]):
            raise ValueError(f"Unexpected decision wording in {row['question_id']}")
        return shown_decision_text(*block[2:])
    return build


def options_text(options):
    return 'Options: ' + '; '.join(options).rstrip('.') + '.'


HERE = Path(__file__).resolve().parent
EXPERIMENTS = {'exp3.csv': ('ugurlar2023_multcat_pd_exp3_religion_politics', 'exp3'), 'exp2.csv': ('ugurlar2023_multcat_pd_exp2_race_politics', 'exp2'), 'exp1.csv': ('ugurlar2023_multcat_pd_exp1_minimal_groups', 'exp1')}
# Shared column names from the root CODEBOOK.csv only. No feedback was shown, so there is no feedback column.
FIELDS = standard_fields(['participant_id', 'session_status', 'response_order', 'stage', 'question_id', 'question', 'response_set', 'response', 'participant_type', 'partner_type', 'duration', 'gender', 'age', 'education', 'country_of_residence', 'game'])
# Only game responses (the allocation decisions) are marked in the text. Comprehension and preference answers,
# and the questionnaire after the game, are fields beside the text.
GAME_STAGES = ('decision',)
CHECK_STAGES = ('comprehension', 'comprehension_retry', 'preferences')
QUESTIONNAIRE_STAGES = ('closeness', 'expectations', 'group_closeness')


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


def order_verified(row):
    """Decision order is source-supported except for the explicitly unplaced decision."""
    return row['game'] != 'unknown'


PARTICIPANT_FIELDS = ['session_status', 'participant_type', 'duration', 'gender',
                      'age', 'education', 'country_of_residence']
OMISSIONS = ['consent form text', 'Prolific ID entry (identifier)', 'free-text feedback',
             'group symbol and shape images (options named instead)',
             'background questions (in participant fields, not text)',
             'comprehension check: in fields, not text',
             'page-navigation text: the "Important: Please take your time and read ALL of the instructions below before you click \"Continue\" ..." note and the "Get ready for the next." screen between decisions',
             'questionnaire after the decisions (in fields, not text)']
PROFILE_OMISSIONS = ['consent form text', 'Prolific ID entry (identifier)', 'free-text feedback',
                     'noninteractive final debriefing text', 'questionnaires and background (in fields, not text)',
                     'picture scales (source codes retained; image meanings not reconstructed)',
                     'page-navigation text: the "Important: Please take your time and read ALL of the instructions below before you click \"Continue\" ..." note and the "Get ready for the next." screen between decisions']
# Rule 10 (constructed text): participants in Experiments 2 and 3 knew their own ethnicity or religion and
# politics, and were told a profile described them to the partner, but no screen states it in words.
OWN_IDENTITY = 'You are {own}.'
OWN_IDENTITY_WHY = ("own social categories (the authors' coded Group); the instructions say an online profile "
                    'describes the participant to the partner, but the materials do not show that profile, '
                    'so the sentence is added, not quoted')


SHOWN_STAGES = ('preferences',)   # Experiment 1 only; the profile experiments have none


# ---- What the participant saw: instructions (and, in Experiment 1, the group assignment), then the decisions.
def preamble(exp):
    def build(rows):
        spec = SPECS[exp]
        parts = INSTRUCTIONS + [FIRST_PART, DESCRIPTION[spec['kind']]] + RULES
        if spec['kind'] == 'minimal':
            parts += PREFERENCE_INTRO
            # The two preference answers that produce the group, unmarked, in the order asked.
            parts += [shared.shown_answer(r, options_text) for r in rows if r['stage'] == 'preferences']
            parts += [GROUP_LINE.format(group=type_label(rows[0]['participant_type'])), GROUP_EXPLANATION]
        return parts
    return build


def own_identity(rows):
    own = type_label(rows[0]['participant_type'])
    return [(OWN_IDENTITY.format(own=own), OWN_IDENTITY_WHY)] if own else []


SENTENCES = {'decision': lambda r: f"{options_text([DECISION_OPTIONS])} You give {mark(r['response'])} cents."}


def validate(exp):
    def check(rows):
        for r in rows:
            in_prompt_text(r)
        decisions = [r for r in rows if r['stage'] == 'decision']
        for r in decisions:
            if not r['response'].isdigit() or not 0 <= int(r['response']) <= 50:
                raise ValueError('Decision response must be the amount given (0-50 cents)')
        if exp != 'exp1':
            return
        for f in PARTICIPANT_FIELDS:
            if len({r[f] for r in rows}) != 1:
                raise ValueError(f'{f} must be constant within a participant')
        if [decision_position(r) for r in decisions] != list(range(1, len(SPECS[exp]['blocks']) + 1)):
            raise ValueError('Decisions must be numbered in display order')
        if sorted(r['question_id'] for r in rows if r['stage'] == 'preferences') != ['own_color', 'own_shape']:
            raise ValueError('Both preference answers are required')
    return check


# ---- Fields beside the text, named as in this study's questionnaires.
def fields(exp):
    def build(rows):
        out = {'comprehension': [item(r) for r in rows if r['stage'].startswith('comprehension')]}
        if exp == 'exp1':
            out['preferences'] = [item(r) for r in rows if r['stage'] == 'preferences']
        out['closeness'] = {type_label(r['partner_type']): item(r, int(r['response']) if r['response'] else None)
                            for r in rows if r['stage'] == 'closeness'}
        out['questionnaire_text'] = questionnaire_text(
            [(r['question'], r['response_set'], r['response']) for r in rows if r['stage'] in QUESTIONNAIRE_STAGES],
            "After the game, the participant answered (in the export's order):")
        if exp != 'exp1':
            out['expected_amount_cents'] = {type_label(r['partner_type']): item(r, int(r['response']) if r['response'] else None)
                                            for r in rows if r['stage'] == 'expectations'}
            out['group_closeness_source_codes'] = {r['question_id']: item(r) for r in rows if r['stage'] == 'group_closeness'}
        return out
    return build


def metadata(exp):
    def build(rows):
        p = rows[0]
        m = {'participant_type': p['participant_type'] or None, 'session_designation': 'full session',
             'decision_order': 'recorded display order (randomized)',
             'comprehension_retry': any(r['stage'] == 'comprehension_retry' for r in rows),
             'incentive_type': 'real', 'economic_choices': len(SPECS[exp]['blocks']),
             'supervised_targets': 'game responses (the four decisions)', 'omissions': OMISSIONS,
             'data_redistribution_permission': "data owner's sharing agreement; license and conditions not specified"}
        if exp == 'exp1':
            return m
        decisions = [r for r in rows if r['stage'] == 'decision']
        fragment = any(not order_verified(r) for r in decisions)
        m.update(economic_choices=len(decisions),
                 session_designation='fragment' if fragment else ('full session' if p['session_status'] == 'complete' else 'incomplete session'),
                 category_basis='authors coded Group, cross-checked with own category codes; later self-reports retained separately',
                 decision_order='unavailable: single observed decision, position unknown' if fragment else 'recorded display order (randomized)',
                 questionnaire_order='storage order only; not a presentation chronology',
                 supervised_targets='game responses (the allocation decisions)')
        m['omissions'] = list(PROFILE_OMISSIONS)
        missing = [b[1] for b in SPECS[exp]['blocks'] if not any(r['question_id'] == b[1] for r in decisions)]
        m['unrecorded_allocation_columns'] = missing
        if missing:
            m['omissions'] += ['allocation answers not recorded: ' + ', '.join(missing)]
        if fragment:
            m['omissions'] += ['comprehension answers and decision position unavailable; introductory instructions are protocol context, exposure not established',
                               'remaining decisions and questionnaire answers not recorded']
        if not p['participant_type']:
            m['omissions'] += ['own category unavailable']
        return m
    return build


def study(experiment, exp):
    return shared.Study(before=shared.with_rounds(lambda e, p, r: [], 'Round {}', ('decision',)), experiment=experiment, sentences=SENTENCES, preamble=preamble(exp),
                        question=shown_question(exp), shown_stages=SHOWN_STAGES,
                        constructed=own_identity if SPECS[exp]['kind'] == 'profile' else (lambda rows: []),
                        validate=validate(exp), fields=fields(exp), metadata=metadata(exp))


def build_records():
    records = []
    for filename, (experiment, exp) in EXPERIMENTS.items():
        records += shared.build(HERE / 'processed_data' / filename, lambda rows: study(experiment, exp))
    return records


def generate():
    records = build_records()
    # The materials and the survey were in English, the only language participants saw.
    for record in records:
        record['metadata']['language'] = 'en'
    return shared.write_zip(HERE, records)


if __name__ == '__main__':
    print(f'Generated {len(generate())} records; training and publication remain disabled.')
