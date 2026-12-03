"""Nielsen, Thielmann, Zettler & Pfattheicher: sharing money with humans versus computers: the study-specific part of
the prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never
trains a model.

Three online studies on Prolific in English. The text is typed from the authors' verbatim materials
(original_data/Study Materials (Study k).pdf: "we provide the verbatim instructions used in Study k"). Notes in
italics, which participants did not see, are left out; the bullet glyphs are written as "* ". Each person played the
same game twice, once with a real person (or group) and once with a computer (or computers), in random order.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'nielsen2020_humans_computers'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response', 'age', 'gender'])

# ---- Study 1: dictator game, 10 MU --------------------------------------------------------------------------------
S1_RULES = (
    'You have been assigned the role of the “allocator”. The other person is in the role of the “recipient”.',
    'You are endowed with 10 MU, the recipient is endowed with 0 MU.',
    'You can decide how much of your 10 MU endowment to transfer to the recipient. You can choose any amount between '
    '0 MU and 10 MU. The recipient receives the amount that you decide to transfer; you receive the amount that you '
    'decide not to transfer and thus to keep.')
S1_MATCH = ('This task is about dividing money between yourself and another person to whom you are randomly matched. '
            'You do not know this other person and you will not knowingly meet him/her. This other person is a real '
            'Prolific user you are randomly paired with. We assure you that there is no deception involved in this '
            'study.')
S1_COMPUTER = (
    'This task is about dividing money between yourself and the computer.',
    'You have been assigned the role of the “allocator”. The computer is in the role of the “recipient”.',
    'You are endowed with 10 MU, the recipient is endowed with 0 MU.',
    S1_RULES[2])
S1 = {
    'preamble': [
        'In the following, we want you to take part in a decision making game including money. You can rule out any '
        'financial loss in this study. In addition to your basic payment, you will receive a bonus depending on your '
        'decisions made in the game.',
        'During the survey your entire earnings will be calculated in MU (Monetary Units).',
        'At the end of the survey the total amount of MU you have earned will be converted to US dollar cents at the '
        'following rate:\n1 MU = 3 US dollar cents',
        'The instructions for the game are shown on the next page. The full instructions will also be visible while '
        'you play the game.',
        S1_MATCH, *S1_RULES,
        'When you play the game, you have to decide how much of your 10 MU endowment you want to transfer to the '
        'recipient.',
        'You will play the game two times. One time, you will play with a real person. The other time, you will play '
        'with a computer.',
        'The order of the games is random for each participant.'],
    'human': ['You will now be playing the game with a real person.',
              'No one will receive any information about your decision except for the experimenter after the '
              'experiment.',
              'You understand that you are now playing with a real person.',
              S1_MATCH, *S1_RULES],
    'computer': ['You will now be playing the game with a computer.',
                 'You are the only real person in the game, and only you will receive any money.',
                 'You understand that you are now only playing with a computer.',
                 *S1_COMPUTER],
    'question': 'How much of your 10 MU endowment do you want to transfer to the recipient?',
    'sentence': 'You transfer {} MU.', 'max': 10, 'game': 'dictator game (allocator)', 'role': 'dictator',
}

# ---- Study 2: two-person public goods game, 20 MU -----------------------------------------------------------------
S2_PAY = (
    '* The amount you keep simply remains in your possession: For every 1 MU you keep, you will receive 1 MU in '
    'payment.\n'
    '* The amount you and the other person contribute to the shared account is summed up to a total amount. This '
    'total amount is multiplied by 1.6 (by the experimenter) and then equally split among you and the other person. '
    'Thus, for every 1 MU contributed to the shared account by either you or the other person, both of you receive '
    '0.8 MU.')
S2_RULES = (
    'You and the other person are both endowed with 20 MU.',
    'You are asked to decide how much of your endowment you want to keep for yourself and how much you want to '
    'contribute to a shared account. You can choose to contribute any amount between 0 MU and 20 MU. The other person '
    'has the same choice to make. All decisions are made in private and no one will learn about each other’s '
    'decision.',
    'Your choice influences your own and the other person\'s payment. Likewise, the other person\'s choices influence '
    'your payment. That is:\n' + S2_PAY,
    'Your payment is the sum of the amount you keep + 0.8 * the total amount contributed to the shared account.')
S2_MATCH_END = ('You do not know this other person and you will not knowingly meet him/her. This other person is a '
                'real Prolific user you are randomly paired with. We assure you that there is no deception involved '
                'in this study.')
S2 = {
    'preamble': [
        'In the following, we want you to take part in a decision-making task including money. You can rule out any '
        'financial loss in this study. In addition to your basic payment, you will receive a bonus depending on your '
        'decisions made in the task. The bonus will be transferred to your Prolific account after the study is '
        'completed.',
        'During the survey your entire earnings will be calculated in MU (Monetary Units).',
        'At the end of the survey the total amount of MU you have earned will be converted to US dollar cents at the '
        'following rate:\n1 MU = 1 US dollar cents',
        'The instructions for the task are shown on the next page. The full instructions will also be visible during '
        'the task.',
        'This task is about dividing money between yourself and another person to whom you are randomly matched. '
        + S2_MATCH_END, *S2_RULES,
        'To complete the task, you have to decide how much of your 20 MU endowment you want to contribute to the '
        'shared account.',
        'You will complete the task twice. One time, you will interact with a real person. The other time, you will '
        'interact with a computer.',
        'The order of the games is random for each participant.'],
    'human': ['You will now be completing the task with a real person.',
              'No one will receive any information about your decision except for the experimenter after the '
              'experiment.',
              'You understand that you are now playing with a real person.',
              'This task is about exchanging money between yourself and another person to whom you are randomly '
              'matched. ' + S2_MATCH_END, *S2_RULES],
    'computer': [
        'You will now be completing the task with a computer.',
        'The computer will pick their decision randomly. That is, the computer will randomly select a number between 0 '
        'and 20 MU and contribute this amount to the shared account. Your income will be determined in the same way '
        'as explained in the instructions.',
        'You are the only real person involved in the task, and only you will receive any money.',
        'You understand that you are now only playing with a computer.',
        'This task is about exchanging money between yourself and the computer.',
        'You and the computer are both endowed with 20 MU.',
        'You are asked to decide how much of your endowment you want to keep for yourself and how much you want to '
        'contribute to a shared account. You can choose to contribute any amount between 0 MU and 20 MU. Your decision '
        'is made in private and no one will learn about it.',
        'The computer will contribute a random number between 0 and 20 MU to the shared account.',
        'Your choice influences your own payment. Likewise, the computers contribution influences your payment. That '
        'is:\n'
        '* The amount you keep simply remains in your possession: For every 1 MU you keep, you will receive 1 MU in '
        'payment.\n'
        '* The amount you and the computer contribute to the shared account is summed up to a total amount. This total '
        'amount is multiplied by 1.6 (by the experimenter) and then equally split among you and the computer. Thus, '
        'for every 1 MU contributed to the shared account by either you or the computer, both of you receive 0.8 MU.',
        S2_RULES[3]],
    'question': 'How much of your 20 MU endowment do you want to contribute to the shared account?',
    'sentence': 'You contribute {} MU.', 'max': 20, 'game': 'public goods game, two players', 'role': 'contributor',
}

# ---- Study 3: four-person public goods game, 20 MU ----------------------------------------------------------------
S3 = {
    'preamble': [
        'On the following page, you will read the instructions for a task. Please read these instructions carefully, '
        'as you will be tested on them later.',
        'It is possible to earn a bonus payment in this study. The size of the bonus payment will depend on the '
        'outcome of the task. Please keep this in mind.',
        'This task is about an exchange within a group. You are randomly assigned to a group with three other members. '
        'You will be paid out your earnings in this task as a bonus at the end of the study.',
        'Each group member is endowed with 20 Monetary Units (MU), where 1 MU = 5 cent ($0.05).',
        'You are asked to decide how much of your 20 MU endowment you want to keep for yourself and how much you want '
        'to contribute to a group account. You can choose to contribute any amount between 0 MU and 20 MU. Each group '
        'member has the same choice to make. All decisions are made in private and no one will learn about each '
        'other’s decisions.',
        'Your choice influences your own and the other group members’ payments. Likewise, the group members’ choices '
        'influence your payment. That is:\n'
        '* The amount you keep simply remains in your possession: For every 1 MU you keep, you will receive 1 MU in '
        'payment.\n'
        '* The amount you and the other group members contribute to the group account is summed up to a total amount. '
        'This total amount is multiplied by 1.6 (by the experimenter) and then equally split among all group members, '
        'including you. That means that a contributing group member bears the cost of contributing to the group '
        'account but benefits all four group members.',
        'Your final payment is the sum of the amount you keep from your initial 20 MU endowment PLUS one fourth of the '
        'total amount in the group account (that was multiplied by 1.6 by the experimenter).',
        'When completing the task, you have to decide how much of your 20 MU endowment you want to contribute to the '
        'group account.',
        'Thank you for reading the instructions carefully. For the rest of the survey, you can always review them by '
        'clicking the button below.',
        'You have now completed all the comprehension questions. Next, you will complete the actual task.',
        'You will complete the task twice. One time, your group will consist of three real people. The other time, '
        'your group will consist of three computers.',
        'The order of the games is random for each participant.'],
    'human': ['You will now be completing the task with three real people in your group. None of the group members '
              '(you and the other three) know the identity of each other and none of you will knowingly meet each '
              'other. The three group members are real Prolific users you are randomly paired with. We assure you '
              'that there is no deception involved in this study.',
              'No one will receive any information about your decision except for the experimenter after the '
              'experiment.',
              'You understand that you are now playing with real people.'],
    'computer': ['You will now be completing the task with three computers in your group.',
                 'The computers will pick their decisions randomly. That is, the computers will randomly select a '
                 'number between 0 and 20 MU and contribute this amount to the shared account. Your income will be '
                 'determined in the same way as explained in the instructions.',
                 'You are the only real person involved in the task, and only you will receive any money.',
                 'You understand that you are now only playing with computers.'],
    'question': 'How much of your 20 MU endowment do you want to contribute to the shared account?',
    'sentence': 'You contribute {} MU.', 'max': 20, 'game': 'public goods game, groups of four', 'role': 'contributor',
}
STUDIES = {'exp1': dict(S1, source='data_1.csv', prefix='HC1', label='Study 1'),
           'exp2': dict(S2, source='data_2.csv', prefix='HC2', label='Study 2'),
           'exp3': dict(S3, source='data_3.csv', prefix='HC3', label='Study 3')}


def study_of(rows):
    return STUDIES['exp' + rows[0]['participant_id'][2]]


def before(event, previous, rows):
    return list(study_of(rows)[event['stage']])


def validate(rows):
    if sorted(r['stage'] for r in rows) != ['computer', 'human']:
        raise ValueError('One decision with a person and one with a computer')
    first = 'hum_first' if rows[0]['stage'] == 'human' else 'com_first'
    if rows[0]['treatment'] != first or [r['response_order'] for r in rows] != ['0', '1']:
        raise ValueError('Rows follow the recorded game order')


def metadata(rows):
    spec = study_of(rows)
    omissions = ['welcome, consent and HEXACO-60 pages', 'the comprehension questions (everyone kept answered them '
                 'correctly)', 'demographic and debriefing pages',
                 'notes in italics in the materials (not shown to participants)']
    if spec['label'] != 'Study 1':
        omissions.append('the three "acting as if" ratings after the games')
    if spec['label'] == 'Study 1':
        omissions[1] = 'the two comprehension questions and the page "Perfect! The answers were correct."'
    if spec['label'] == 'Study 2':
        omissions[1] = 'the three comprehension questions and the page "Perfect! The answers were correct."'
    if spec['label'] == 'Study 3':
        omissions[1] = ('the two pages of comprehension questions with payoff sliders (the answers are in the source '
                        'file); the instructions pop-up button')
    return {'session_designation': f"{spec['label']}: the two games of the online study",
            'text_contents': 'game instructions, the game with a human and the game with a computer, in the order '
                             'played', 'language': 'en', 'incentive_type': 'real (bonus paid on Prolific)',
            'economic_choices': 2, 'supervised_targets': 'the amount transferred or contributed in each game',
            'omissions': omissions,
            'worded_by_us': [f"the response sentence \"{spec['sentence'].format('<<...>>')}\""],
            'shown_as_text': ['the label of the "next" button on the page before each game, in the second person '
                              '(on screen: "I understand I am now playing with ..."; text: "You understand that you '
                              'are now playing with ...")'],
            'corrected_text': ['"in the same was as explained" -> "in the same way as explained"'],
            'data_redistribution_permission': 'OSF project hav5c, CC BY 4.0'}


def study(rows):
    spec = study_of(rows)
    return shared.Study(experiment=EXPERIMENT, preamble=lambda rows: list(spec['preamble']),
                        before=shared.with_parts(before, 'Part {}'),   # rule 5: the game with each partner is a part
                        sentences={s: (lambda r: spec['sentence'].format(shared.mark(r['response'])))
                                   for s in ('human', 'computer')},
                        question_sep={'human': '\n\n', 'computer': '\n\n'}, validate=validate, metadata=metadata,
                        private_values=lambda rows: [rows[0]['treatment']])


def build_records():
    records = []
    for exp in STUDIES:
        records += shared.build(HERE / 'processed_data' / f'{exp}.csv', study)
    return records


def generate():
    return shared.write_zip(HERE, build_records())
