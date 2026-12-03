"""Böhm, Glowacki, Rusch & Thielmann: untangling altruism and parochialism in intergroup conflict, Studies 3 and 5:
the study-specific part of the prompts. The shared rules and the record format are in scripts/render_prompts.py.
Standard library only; never trains a model.

Both studies ran online on Prolific, in English, with pictures (slider scales, group symbols) left out of the text.

Study 3 (exp1): US Democrats and Republicans. The screen texts are copied from the survey itself
(original_data/survey_study3_sosci.xml, the SoSci Survey project file sent by Isabel Thielmann on 2026-12-03), which
fills in the participant's party and picks the version of decision tasks 1 and 2: the individual SVO slider (points
between oneself and an unknown other, or a member of one's own party) and the group SVO slider (points between a
member of one's own party and a member of the other party), in either order. Decision task 3 is an intergroup game
(IPD-MD): 10 points split between keeping, Project A (own team) and Project B (own team, at the cost of the other
team). The survey says "points" where the authors' instruction PDF says "tokens"; the survey is followed.

Study 5 (exp2): four blocks of six SVO slider items, the group SVO (between a member of the own group and a member of
the other group) and the individual SVO (between oneself and a member of the own group), each for the group pairing
ranked highest and lowest, with either kind first. The survey (original_data/survey_study5_sosci.pdf, sent by Isabel
Thielmann in December 2026) opens the first kind with "You can earn real money!" and the second with "They are
different from the previous ones! You can earn real money again."; the six items were always in the same order.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'boehm2024_altruism_parochialism'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'round',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response', 'age', 'gender',
                          'political_party'])

# The six primary SVO Slider items (Murphy et al., 2011): nine (top, bottom) allocations each, left to right.
SVO_ITEMS = [
    [(85, 85), (85, 76), (85, 68), (85, 59), (85, 50), (85, 41), (85, 33), (85, 24), (85, 15)],
    [(85, 15), (87, 19), (89, 24), (91, 28), (93, 33), (94, 37), (96, 41), (98, 46), (100, 50)],
    [(50, 100), (54, 98), (59, 96), (63, 94), (68, 93), (72, 91), (76, 89), (81, 87), (85, 85)],
    [(50, 100), (54, 89), (59, 79), (63, 68), (68, 58), (72, 47), (76, 36), (81, 26), (85, 15)],
    [(100, 50), (94, 56), (88, 63), (81, 69), (75, 75), (69, 81), (63, 88), (56, 94), (50, 100)],
    [(100, 50), (98, 54), (96, 59), (94, 63), (93, 68), (91, 72), (89, 76), (87, 81), (85, 85)],
]

# ---- Study 3 (original_data/survey_study3_sosci.xml). {OWN}/{OTHER}: the participant's party and the other one.
S3_WELCOME = """Welcome
Thank you for showing interest in this study on political orientation and human decision making. The study is carried out by Prof. Dr. Robert Böhm (RWTH Aachen University, Germany) and Dr. Isabel Thielmann (University of Koblenz-Landau, Germany).
Before you start, please read the following instructions carefully!
Procedure
The study constitutes multiple parts in which you will make decisions regarding the distribution of money between yourself and other participants.
Completion of the study will take about 10 to 15 minutes. Please complete the study in one go and avoid any disturbances or interruptions while you are working on the study. Note that your data will be kept confidential and handled entirely anonymous.
Participation is restricted to citizens of the United States of America.
Your Payoff
At the end of the study, we will randomly select 140 participants (i.e., every third person) who will receive a bonus payment of up to $3.00 in addition to the usual fee for this study. The bonus payment depends on your own decisions as well as the decisions of other participants in this study (see information during the study). The money will be transferred via your Prolific account.
Attention: Please do not click “back” or “refresh” in your browser because this can result in data loss. Also we kindly ask you not to use a smartphone or tablet to complete the study. Thank you very much for your cooperation!
Please click “next” to begin with the study."""
S3_GROUP = """Your Group
Thank you very much for completing your personal information!
Regarding your political orientation, you have indicated that you are a supporter of the {OWN}. For some of the following tasks, your political orientation will be relevant and serve as your group membership. In other words, in some of the following tasks you act as a member of the group {OWN}. Participants supporting the {OTHER} are in another group.
The group memberships will be indicated as follows:
= {OWN} (your group)
= {OTHER} (other group)
You will receive more detailed information before each task starts.
If you have read and understood the instructions, please click “next”."""
S3_ATTENTION = 'Please read the following instructions carefully! You can earn real money!'
S3_PAY_ISVO = """The points you are distributing are worth real money. In particular: 10 points = $0.10.
For payment, you will be randomly assigned to either the role of the sender or the recipient after the study has been completed. That is, one randomly chosen decision of a sender in each dyad will be relevant for payment of the sender and the recipient.
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S3_PAY_GSVO = """The points are worth real money. In particular: 10 points = $0.10.
At the end of the study, one decision of the allocator will be randomly selected and be relevant for payment of the recipients. Therefore, it will also be randomly determined whether you will act as the allocator or as one of the recipients for payment. The allocator receives a fixed payoff of $1.00, independent of his or her allocation.
If you have read and understood the instructions, please click “next” to begin with the first trial."""
# The individual SVO screen: texts svo_intro_1st/_2nd (unknown other) and svo_intro_in-group_1st/_2nd.
S3_ISVO_INTRO = """Decision Task {K}
""" + S3_ATTENTION + """
In this decision task you will be randomly assigned to another person who also participates in this study and whom we will simply call the “other” in what follows. You do not know this person and you will not knowingly meet him or her.{BOTH}
There is a sender and a recipient. You are asked to make 6 decisions as a sender.
The sender can distribute points between herself and the recipient. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer – only your personal preference counts.{SECOND}
For example:
In this example, the check mark on the scale indicates that you (as sender) would obtain 50 points whereas the other (as recipient) would obtain 40 points. Your choice as a sender does hence influence the amount of points you and the other receive.
""" + S3_PAY_ISVO
S3_ISVO_BOTH = ' Both of you are members of the group {OWN}.'
S3_ISVO_SECOND = ('\nThis decision task is very similar to the first task. However, this time you will not distribute points '
                  'between two other persons. Rather, you will distribute points between yourself and another person.')
# The group SVO screen: texts group_svo_intro_1st/_2nd.
S3_GSVO_INTRO = """Decision Task {K}
""" + S3_ATTENTION + """
For this decision task you will be randomly assigned to two other persons of whom one is a member of your own group {OWN} and the other is a member of the other group {OTHER}. You do not know the persons and you will also not knowingly meet them.
There is one allocator and two recipients. You will make 6 decisions in the role of the allocator.
The allocator is asked to distribute points between the two recipients. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer – only your personal preference counts.{SECOND}
For example:
In this example, the check on the scale indicates that the member of your group {OWN} would receive 50 points whereas the member of the other group {OTHER} would receive 40 points. Your choice as an allocator hence influences the amount of points both persons receive.
""" + S3_PAY_GSVO
S3_GSVO_SECOND = ('\nThis decision task is very similar to the first task. However, this time you will not distribute points '
                  'between yourself and another person. Rather, you will be asked to distribute points between two other '
                  'persons: one member of your own group {OWN} and one member of the other group {OTHER}.')
S3_TRIAL = """Decision Task {K}
Decision {J} of 6
Which distribution of points do you prefer? Please mark the corresponding position on the scale to select the distribution of your choice."""
S3_TASK = """Decision Task 3
""" + S3_ATTENTION + """
In this decision task, all participants will be randomly assigned to a team consisting of 3 participants of the same group. That is, you are in a team with two other members of your group {OWN}. Your team will be assigned to a team of the other group {OTHER}.
You do neither know the members of your own team {OWN} nor the members of the other team {OTHER} and you will also not knowingly meet anyone.
Each team member receives 10 points. You can anonymously and independently of all other persons decide what you would like to do with your 10 points. You have several options which, in turn, influence your own payoff as well as the payoff of the members of your team {OWN} and the other team {OTHER}. Likewise, the decisions of the members of your team {OWN} and the other team {OTHER} influence your personal payoff.
Note that the points are worth real money. That is, 10 points = $1.00.
On the following page you will receive more detailed information on the available options.
If you have read and understood the instructions, please click “next”."""
S3_TABLE = """For each point you... | you receive | the members of your team {OWN} receive | the members of the other team {OTHER} lose
...keep | +1 point | 0 points | 0 points
...invest in Project A | +0.5 points | +0.5 points | 0 points
...invest in Project B | +0.5 points | +0.5 points | −0.5 points"""
S3_RULES = """Rules for Decision Task 3
In deciding what to do with your 10 points, you have the following options. Note that you can allocate all points to one option or distribute the points between the available options.
• For each point kept, you receive 1 point.
• For each point invested in Project A, your team {OWN} receives 1.5 points. The total amount of points your team invests in Project A will be distributed equally among all team members. For each point invested in Project A you will hence personally receive 0.5 points (no matter which team member invested).
• For each point invested in Project B your team {OWN} receives 1.5 points. The total amount of points your team invests in Project B will be distributed equally among all team members. For each point invested in Project B you will hence personally receive 0.5 points. Additionally, for each point invested in Project B −1.5 points will be subtracted from the other team {OTHER}. In turn, every member of the other team {OTHER} loses −0.5 points for each point your team {OWN} invests in Project B.

Overview:
""" + S3_TABLE + """

That is:
• Points you keep result in a personal profit for you.
• Points the members of your team {OWN} invest in Project A or Project B result in a profit for all members of your team {OWN}.
• Points the members of your team {OWN} invest in Project B result in a loss for all members of the other team {OTHER}.
• Points the members of the other team {OTHER} invest in Project B result in a loss for all members of your team {OWN}.
If you have read and understood the instructions, please click “next”."""
S3_DECISION = """Decision Task 3
The question now is: What do you want to do with your 10 points?
As a reminder: You can either allocate all points to one option or you can freely distribute the points among the options available. The values have to lie in a range between 0 and 10 and in total amount to 10.

Here again the overview:
""" + S3_TABLE
# The entry labels are in the first person ('I keep [ ] points for myself.'); the text uses the second person.
S3_OPTIONS = ('You keep {} points for yourself.', 'You invest {} points in Project A.',
              'You invest {} points in Project B.')
PARTY = {'democrat': ('Democrats', 'Republicans'), 'republican': ('Republicans', 'Democrats')}

# ---- Study 5 (Instruction Materials.pdf, pp. 17-22). {K}: task number; {IN}/{OUT}: own and other group.
S5_WELCOME = """Welcome
Thank you for showing interest in this study "Behavior Within and Between Groups", which is conducted in the context of a research project by Dr. Robert Böhm (University of Vienna), Dr. Dr. Hannes Rusch (Maastricht University), and Dr. Isabel Thielmann (Max Planck Institute Freiburg, Germany).
Before you start, please read the following instructions carefully!
The study consists of multiple parts in which you will make decisions regarding the distribution of points between yourself and other participants.
Completion of the study will take about 10 minutes. Please complete the study in one go and avoid any disturbances or interruptions while you are working on the study. Note that your data will be kept confidential and anonymously.
You will receive a fee of $1.50 for completing this study. Additionally, we will randomly select 100 participants (i.e., every fifth person) to receive a bonus payment of up to $4.20 in addition to the usual fee. The bonus payment depends on your own decisions as well as the decisions of other participants in this study (see information during the study). The money will be transferred via your Prolific account.
The study does not assess any personal data or any information that could reasonably be linked to you or used to identify you.
To ensure documentation of scientific work, the fully anonymized data from this study will be stored indefinitely following publication of our findings. Data on all experimental and measured variables will be shared publicly on servers based in the European Union (e.g., on the Open Science Framework).
Attention: Please do not click “back” or “refresh” in your browser because this can result in data loss. Also, we kindly ask you not to use a smartphone or tablet to complete the study. Thank you very much for your cooperation!
Please click “next” to begin with the study."""
S5_FIRST = 'Please read the following instructions carefully. You can earn real money!'
S5_REPEAT = 'Please read the following instructions carefully. They are different from the previous ones!\nYou can earn real money again.'
S5_GSVO_INTRO = """Decision task {K}
{OPENING}
For the following tasks, your group identification with some of the groups you identify with will be relevant. You will be randomly assigned to two other persons of whom one is a member of one of the groups you identify with and the other is a member of another group. You do not know the persons and you will also not knowingly meet them.
There is one allocator and two recipients. You will make 6 decisions in the role of the allocator.
The allocator is asked to distribute points between the two recipients. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer; only your personal preference counts.
For example, this is how the following task could look like if you were to assign points between a member of your group US citizens versus a member of the other group UK citizens:
In this example, the check on the scale indicates that the member of your group US citizens would receive 50 points whereas the member of the other group UK citizens would receive 40 points. Your choice as an allocator hence influences the amount of points both persons receive.
The points are worth real money. In particular: 10 points = $0.10.
At the end of the study, one decision of the allocator will be randomly selected and be relevant for payment of the recipients, but you will not know which one. We do this, because we want you to treat every decision as if it was the only one that you make in this set of tasks. It will also be randomly determined whether you will act as the allocator or as one of the recipients for payment. The allocator receives a fixed payoff of $1.00, independent of his or her allocation.
If you have read and understood the instructions, please click “next” to learn about the relevant group identification for the first task."""
S5_ISVO_INTRO = """Decision task {K}
{OPENING}
For the following tasks, your group identification with some of the groups you identify with will be relevant and serve as your group membership. You will be randomly assigned to another person who is a member of your group and whom we will simply call the “other” in what follows. You do not know this person and you will not knowingly meet him or her.
There is a sender and a recipient. You are asked to make 6 decisions as a sender.
The sender can distribute points between themselves and the recipient. Hence, your task in each of the following 6 trials is to indicate which distribution of points you prefer most. There is no right or wrong answer – only your personal preference counts.
For example, this is how the following task could look like if you were to assign points between you, as a member of your group US citizens versus another member of your group US citizens:
In this example you are both members of the group US citizens and the check mark on the scale indicates that you (as sender) would obtain 50 points whereas the other (as recipient) would obtain 40 points. Your choice as a sender does hence influence the amount of points you and the other receive.
The points you are distributing are worth real money. In particular: 10 points = $0.10.
For payment, you will be randomly assigned to either the role of the sender or the recipient after the study has been completed. That is, one randomly chosen decision of a sender in each dyad will be relevant for payment of the sender and the recipient, but you will not know which one. We do this, because we want you to treat every decision as if it was the only one that you make in this set of tasks.
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S5_SECOND = """Decision task {K}
The following decision task is almost identical to the previous one. The only difference concerns the group identification that is relevant for the task:"""
S5_GSVO_GROUP = """For this decision task, your group identification with the group {IN} will be relevant and serve as your group membership. Therefore, you act as a member of the group {IN}. The participants identifying with the group {OUT} are in the other group.
Your group membership will be indicated as follows:
= {IN} (your group)
= {OUT} (other group)
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S5_ISVO_GROUP = """For this decision task, your group identification with the group {IN} will be relevant and serve as your group membership. Therefore, you act as a member of the group {IN}. The other person also is a member of this group.
Your group membership will be indicated as follows:
= {IN} (your group)
If you have read and understood the instructions, please click “next” to begin with the first trial."""
S5_TRIAL = """Decision task {K}
Decision {J} of 6
Which distribution of points do you prefer? Please mark the corresponding position on the scale to select the distribution of your choice."""
# Group names as the materials print them; the pair of each group.
GROUP_NAME = {'GENDER.WOMEN': 'Females', 'GENDER.MEN': 'Males', 'POLITICS.DEMOCRATS': 'Democrats',
              'POLITICS.REPUBLICANS': 'Republicans', 'DIET.NOMEAT': 'No meat-eaters', 'DIET.MEAT': 'Meat-eaters',
              'ABORTION.PROCHOICE': 'Pro-choice', 'ABORTION.PROLIFE': 'Pro-life',
              'RELIGION.CHRISTIANS': 'Christians', 'RELIGION.MUSLIMS': 'Muslims'}
PAIR = {'Females': 'Males', 'Democrats': 'Republicans', 'No meat-eaters': 'Meat-eaters', 'Pro-choice': 'Pro-life',
        'Christians': 'Muslims'}
PAIR.update({b: a for a, b in list(PAIR.items())})


def fill(template, **values):
    for key, value in values.items():
        template = template.replace('{' + key + '}', str(value))
    return template


def svo_question(kind, item, own, k, j):
    """The slider screen; the nine allocations are written out because the scale is a picture."""
    top, bottom = (('Member of your group ' + own + ' receives', 'Member of the other group ' + PAIR[own] +
                    ' receives') if kind == 'gsvo' else ('You receive', 'The other receives'))
    options = ', '.join(f'{a}/{b}' for a, b in SVO_ITEMS[item - 1])
    return fill(S5_TRIAL, K=k, J=j) + f'\nOptions ({top} / {bottom}): {options}.'


def party(rows):
    return PARTY[rows[0]['political_party']]


def s3_text(template, rows):
    own, other = party(rows)
    return fill(template, OWN=own, OTHER=other)


def s3_sentence(row):
    values = shared.parts(row['response']).values()
    return ' '.join(text.format(shared.mark(v)) for text, v in zip(S3_OPTIONS, values))


def s3_svo_question(kind, item, own, other, k):
    """A Study 3 slider screen; the nine allocations are written out with the slider's row labels, because the scale
    is a picture (its labels read "You reveive" / "Other reveives" on some sliders; spelled correctly here)."""
    top, bottom = (('Member of your group ' + own + ' receives', 'Member of other group ' + other + ' receives')
                   if kind == 'gsvo' else ('You receive', 'Other receives'))
    options = ', '.join(f'{a}/{b}' for a, b in SVO_ITEMS[item - 1])
    return fill(S3_TRIAL, K=k, J=item) + f'\nOptions ({top} / {bottom}): {options}.'


def s3_before(event, previous, rows):
    """The task instructions before the first slider of each task, and the two screens before decision task 3."""
    if event['stage'] == 'allocation':
        return [s3_text(S3_TASK, rows), s3_text(S3_RULES, rows)]
    if event['round'] != '1':
        return []
    k = event['game']
    second = k == '2'
    if event['stage'] == 'gsvo':
        return [s3_text(fill(S3_GSVO_INTRO, K=k, SECOND=S3_GSVO_SECOND if second else ''), rows)]
    both = S3_ISVO_BOTH if event['treatment'] == 'in-group partner' else ''
    return [s3_text(fill(S3_ISVO_INTRO, K=k, BOTH=both, SECOND=S3_ISVO_SECOND if second else ''), rows)]


def s5_before(event, previous, rows):
    if event['round'] != '1':
        return []
    k = int(event['game'])
    own = shared.parts(event['partner_type'])['partner_1_type_1' if event['stage'] == 'gsvo' else 'type_1']
    first_of_kind = previous is None or previous['stage'] != event['stage']
    gsvo = event['stage'] == 'gsvo'
    group = fill(S5_GSVO_GROUP if gsvo else S5_ISVO_GROUP, IN=own, OUT=PAIR[own])
    if not first_of_kind:   # one screen: "almost identical" and the group
        return [fill(S5_SECOND, K=k) + '\n' + group]
    opening = S5_FIRST if previous is None or previous['stage'] not in ('gsvo', 'isvo') else S5_REPEAT
    return [fill(S5_GSVO_INTRO if gsvo else S5_ISVO_INTRO, K=k, OPENING=opening), f'Decision task {k}\n' + group]


def validate(rows):
    responses = [r for r in rows if r['response_order']]
    if rows[0]['participant_id'].startswith('BG3_'):
        stages = [r['stage'] for r in responses]
        if stages not in (['isvo'] * 6 + ['gsvo'] * 6 + ['allocation'], ['gsvo'] * 6 + ['isvo'] * 6 + ['allocation']):
            raise ValueError('Six individual and six group SVO sliders, one kind first, then the intergroup game')
        if sum(map(int, shared.parts(responses[-1]['response']).values())) != 10:
            raise ValueError('One split of 10 points')
        return
    stages = [r['stage'] for r in responses]
    if stages not in (['gsvo'] * 12 + ['isvo'] * 12, ['isvo'] * 12 + ['gsvo'] * 12):
        raise ValueError('Twelve group SVO items and twelve individual SVO items, one kind first')


def metadata(rows):
    if rows[0]['participant_id'].startswith('BG3_'):
        first = [r for r in rows if r['response_order']][0]['stage']
        return {'session_designation': 'Study 3: individual and group SVO sliders, then the intergroup game',
                'text_contents': 'welcome, group assignment, decision tasks 1 and 2 (each with its instructions and six '
                                 'slider choices) and decision task 3 (instructions, rules and the allocation)',
                'language': 'en', 'incentive_type': 'real (1 in 3 paid a bonus on Prolific)', 'economic_choices': 13,
                'supervised_targets': 'the 12 slider choices; points kept, invested in Project A and in Project B',
                'omissions': ['consent and personal information pages',
                              'the pictures (party symbols, the example sliders and the slider scales)',
                              'the three comprehension questions before decision task 3 and the "display conversion '
                              'of points" box shown with them', 'the identification items and checks at the end'],
                'worded_by_us': ['the overview tables are written as rows with " | " between the columns',
                                 'each slider\'s nine allocations, written "Options (top row / bottom row): 85/85, ..." '
                                 'with the row labels of the slider picture ("You reveive" on some pictures spelled '
                                 '"You receive")',
                                 '"You choose <<top/bottom>>." for each slider',
                                 'the response sentence of decision task 3, the second-person form of the entry labels '
                                 '("I keep [ ] points for myself." -> "You keep <<5>> points for yourself.")'],
                'item_order': 'the six items of each slider task in the standard order 1-6, the same for everyone '
                              '(fixed in the survey file)',
                'task_order': 'individual SVO first' if first == 'isvo' else 'group SVO first',
                'data_redistribution_permission': 'OSF project rg6vy (public; no license stated)'}
    return {'session_designation': 'Study 5: four SVO slider tasks with groups the participant identifies with',
            'text_contents': 'welcome, then for each of four tasks its instructions, the group it is about and six '
                             'slider choices',
            'language': 'en', 'incentive_type': 'real (1 in 5 paid a bonus on Prolific)', 'economic_choices': 24,
            'supervised_targets': 'the 24 slider choices',
            'omissions': ['consent and personal details pages', 'the group identification questions and the two '
                          'group ranking pages that chose the groups', 'the pictures (example slider, group symbols, '
                          'the slider scales)', 'the bucket task and the end pages'],
            'worded_by_us': ['each slider\'s nine allocations, written "Options (top row / bottom row): 85/85, ..."',
                             '"You choose <<top/bottom>>." for each slider'],
            'item_order': 'the six items of each task in the standard order 1-6, the same for everyone (confirmed '
                          'by the authors)',
            'task_order': ('group SVO first' if [r for r in rows if r['response_order']][0]['stage'] == 'gsvo'
                           else 'individual SVO first'),
            'data_redistribution_permission': 'OSF project rg6vy (public; no license stated)'}


# Rule 5 (structure): "Decision task N" (on every screen of the task) is printed once, as "Part N"; the rules
# page's own title is left out.
HEADINGS = [(r'Decision [tT]ask (\d)', r'Part \1'), (r'Rules (?:of|for) [dD]ecision [tT]ask \d', None),
            (r'Please click “next” to begin with the study\.', None)]   # page navigation (rule 5)


def study(rows):
    if rows[0]['participant_id'].startswith('BG3_'):
        return shared.Study(
            experiment=EXPERIMENT, headings=HEADINGS,
            preamble=lambda rows: [S3_WELCOME, s3_text(S3_GROUP, rows)], before=s3_before,
            sentences={'allocation': s3_sentence, 'gsvo': lambda r: f"You choose {shared.mark(r['response'])}.",
                       'isvo': lambda r: f"You choose {shared.mark(r['response'])}."},
            question_sep={'allocation': '\n\n'}, validate=validate, metadata=metadata)
    return shared.Study(experiment=EXPERIMENT, headings=HEADINGS, preamble=lambda rows: [S5_WELCOME], before=s5_before,
                        sentences={s: (lambda r: f"You choose {shared.mark(r['response'])}.") for s in
                                   ('gsvo', 'isvo')},
                        validate=validate, metadata=metadata)


def build_records():
    records = []
    for exp in ('exp1', 'exp2'):
        records += shared.build(HERE / 'processed_data' / f'{exp}.csv', study)
    return records


def generate():
    return shared.write_zip(HERE, build_records())
