"""Posten et al. 2025: the study-specific part of the prompts (wording, stage sentences, label names) for
exp1.csv (Study 2b), exp2.csv (Study 3) and exp3.csv (Study 1). The shared rules and the record format are in
scripts/render_prompts.py. Standard library only; never trains a model.
"""
import csv
from pathlib import Path
import json
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import mark

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'posten2025_public_goods_study2b'
# Shared column names from the root CODEBOOK.csv only. Fixed game rules (10-penny endowment, groups of 4,
# RED return 3, BLUE return 2 to each member, deductions up to 15, punishment removed in round 2) are in the
# original instructions below; the round-2 message is selected by treatment. No payoff, partner or punishment
# feedback was shown before the end of the study (article p.2), so there is no feedback column; the absence is
# recorded in each record's metadata.
# Derivable fields are not stored: the source row is in participant_id, each participant has one session,
# game identifies independent matches; response_order numbers the game responses (the allocations) in order.
FIELDS = standard_fields(['participant_id', 'treatment', 'session_status', 'response_order', 'stage', 'question_id', 'question', 'response_set', 'response', 'duration', 'gender', 'age', 'ethnicity', 'education', 'income', 'political_party', 'political_orientation', 'game'])
# Game responses: ordered and written into the text. Comprehension answers and the questionnaire
# after the game are fields beside the text.
TEXT_STAGES = ('contribution',)
CHECK_STAGES = ('comprehension',)
ENDOWMENT = 10
ALLOCATION = re.compile(r'account_1=(\d+); account_2=(\d+)')


def allocation(response):
    """(red, blue) from an allocation response; the whole endowment must be allocated."""
    match = ALLOCATION.fullmatch(response)
    if not match:
        raise ValueError('Allocation response must read account_1=r; account_2=b')
    red, blue = int(match[1]), int(match[2])
    if not (0 <= red <= ENDOWMENT and 0 <= blue <= ENDOWMENT and red + blue == ENDOWMENT):
        raise ValueError('Response is outside the source allocation constraints')
    return red, blue


def source_row(participant_id):
    """One-based source row, encoded in the pseudonym (<prefix>_<source_row>)."""
    return int(participant_id.rsplit('_', 1)[1])


def game_of(row):
    """Match number; the source calls these independent matches rounds."""
    return int(row['game']) if row['game'].isdigit() else None


def questionnaire_block(row):
    """Original questionnaire block names used only to render the existing record format."""
    return f"round{row['game']}_estimates" if row['stage'] == 'estimates' else row['stage']


# Constant within a participant.
PARTICIPANT_FIELDS = ['treatment', 'session_status', 'duration', 'gender', 'age', 'ethnicity', 'education', 'income', 'political_party', 'political_orientation']
ALLOCATION_STAGES = ('contribution',)
CONDITIONS = ('control', 'trust')
# Participant-facing text, verbatim from Materials.pdf (Study 2b variant: "[Study 4: ...]"
# alternatives dropped). Each paragraph is checked against the PDF by preprocess_data.py.
INTRO_PARAGRAPHS = [
    'General Instructions',
    'You will engage in two rounds of economic decisions. Please note that these decisions are real and will '
    'affect your payoff. Therefore, make sure you understand the instructions. In each of the two rounds, four '
    'participants will engage in one economic decision together. That means, in each round, you will be grouped '
    'with three other participants. The participants you meet in round 1 are different from the participants you '
    'meet in round 2. Thus, you will not meet any of the players twice in the two rounds.',
    'In each round, you and all other participants will be endowed with an initial amount of 10 pennies (0.10 GBP) '
    'that you can decide to invest. Your payment will depend on your decision and the other participants '
    'investment decisions.',
    'Economic Decision',
    'In each round you will be choosing how to divide your 10 pennies between two investment opportunities:',
    'THE RED (INDIVIDUAL) INVESTMENT: Each penny you invest in the RED investment will earn you a return of 3 pennies.',
    'Example 1: Suppose you invest 4 pennies in the RED investment, then you would earn 4*3 = 12 pennies from this '
    'investment.',
    'Example 2: Suppose you invest 0 pennies in the RED investment, then you would earn 0 pennies from this investment.',
    'THE BLUE (GROUP) INVESTMENT: What you earn from the BLUE investment will depend on the total number of pennies '
    'that you and the other 3 members of your group invest in the BLUE investment. The more the group invests in the '
    'BLUE investment, the more each member of the group earns. Each penny you invest in the BLUE investment will earn '
    'you and all your group members a return of 2 pennies.',
    'The process is best explained by a number of examples.',
    'Example 1: Suppose that you decided to invest no pennies in the BLUE investment but that the 3 other members '
    'invest a total of 10 pennies. Then your earnings from the BLUE investment would be 20 pennies (which is 10 '
    'pennies multiplied by 2). Everyone else in your group would also earn 20 pennies.',
    'Example 2: Suppose that you invest 5 pennies in the BLUE investment and that the 3 other members of your group '
    'invest a total of 9 pennies. This makes a group total of 14 pennies. Your return from the BLUE investment would '
    'be 28 pennies (which is 14 pennies multiplied by 2.00). The other 3 members of the group would also get a '
    'return of 28 pennies.',
    'Example 3: Suppose that you invest 10 pennies in the BLUE investment and the other 3 members invest nothing. '
    'Then you, and everyone else in the group, would get a return from the BLUE investment of 20 pennies (which is '
    '20 pennies multiplied by 2).',
    'As you can see, every token invested in the BLUE investment will earn 2 pennies for every member of the group, '
    'not just the person who invests it there. It does not matter who invests tokens in the BLUE investment. '
    'Everyone will get a return from every token invested there—whether they invest tokens in the BLUE '
    'investment or not.',
]
ROUND_ONE_PARAGRAPHS = [
    'To ensure that people are contributing to the group investment, a third party monitors the decisions of all '
    'players. This third party is not part of your four-player group, but a selected Prolific participant. This '
    'participant will have the opportunity to react to the decisions of each player of your group. This person can '
    'punish each of the players for their behavior by subtracting pennies from their outcomes. This third party will '
    'be allowed to deduct from each of your group’s players a maximum of 15 pennies.',
    'DECISION in ROUND 1',
    'Please make your investment decision for round 1 now. You need to invest all of your 10 pennies.',
]
# The page-turn sentence before this screen ("Next, you will engage in a second round ... On the subsequent page,
# you find the instructions.") is left out: the round-2 heading and new-group line below carry the same information.
ROUND_TWO_PARAGRAPHS = [
    'Economic Decision: Round 2',
    'In this round you will be randomly assigned to a new group of 4 players.',
    'As in the previous round, you will be choosing how to divide 10 pennies between the same two investment '
    'opportunities as in round 1.',
    'Please remember:',
    'THE RED INVESTMENT Each penny you invest in the RED investment will earn you a return of 3 pennies.',
    'THE BLUE INVESTMENT Each penny you invest in the BLUE investment will earn you and all your group members a '
    'return of 2 pennies.',
]
# Materials p.5 lead-in with the Study 2b substitution ("the third party wants").
MESSAGE_LEAD = 'Before you make your decision in round 2, the third party wants you to know the following:'
ROUND_TWO_DECISION = ['DECISION in ROUND 2', 'Please make your investment decision for round 2 now:']
# Rule 5 (structure): one short heading per round. "DECISION in ROUND 1" becomes "Round 1"; in later rounds the
# screen title "Economic Decision: Round N" becomes "Round N" and the second heading "DECISION in ROUND N" is left out.
HEADINGS = [(r'DECISION in ROUND 1', 'Round 1'), (r'DECISION in ROUND \d', None),
            (r'Economic Decision: Round (\d)', r'Round \1')]
# Study 2b round-2 messages (Materials.pdf p.5 with the Study 2b substitutions;
# the trust wording is confirmed by the punisher option text on p.20).
MESSAGES = {
    'control': ('In this round, I will not monitor the decisions of the players and remove '
                'the punishment option. No monitoring is going on.'),
    'trust': ('I trust that most people invest sufficiently in the group investment, i.e. the '
              'BLUE investment. Therefore, I trust that people invest sufficiently in round 2. '
              'In this round, I will not monitor the decisions of the players and remove the '
              'punishment. No monitoring is needed anymore.'),
}


def choice(row):
    """Rules 6-7: one marker per account, value only; RED is account_1, BLUE account_2."""
    red, blue = allocation(row['response'])
    return f"You invest {mark(red)} pennies in RED and {mark(blue)} pennies in BLUE."


def paragraphs(items):
    return '\n\n'.join(items)

OMISSIONS = ['consent form text (not recovered)', 'Prolific ID entry (identifier)',
             'background questions (in participant fields, not text)',
             'comprehension questions (in the comprehension field, not text)',
             'screen layout, timers and defaults (unknown)',
             'round-2 page-turn sentence ("Next, you will engage in a second round ..."): left out, the round-2 heading follows']
SESSIONS = {'complete': 'full session', 'left_after_round_1': 'incomplete session'}
PARTICIPANT_DATA = ['age', 'gender', 'ethnicity', 'education', 'income', 'political_party',
                    'political_orientation', 'duration']


def validate_rows(rows):
    if not 1 <= len(rows) <= 2 or any(set(row) != set(FIELDS) for row in rows):
        raise ValueError('A record requires one or two fully specified allocation rows')
    rows = sorted((dict(row) for row in rows), key=lambda r: game_of(r))
    for key in ('participant_id', 'treatment'):
        if len({r[key] for r in rows}) != 1 or not rows[0][key]:
            raise ValueError('Do not combine participants, conditions or sequences')
    condition = rows[0]['treatment']
    if condition not in CONDITIONS:
        raise ValueError('Unsupported condition')
    for i, row in enumerate(rows):
        if game_of(row) != i + 1 or row['stage'] != 'contribution':
            raise ValueError('Missing, duplicated or inconsistent presentation order')
        allocation(row['response'])
    return rows


def read_csv(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def require_training_allowed(metadata):
    if metadata.get('training_allowed') is not True:
        raise ValueError('Training is not authorized')


def participant_fields(row):
    fields = {k: row[k] for k in PARTICIPANT_DATA}
    for k in ('age', 'duration'):
        fields[k] = int(fields[k]) if fields[k] else None
    return {k: (v if v != '' else None) for k, v in fields.items()}


def stage_order():
    blocks = list(dict.fromkeys(block for block, _, _ in BLOCKS))
    return {p: i for i, p in enumerate(['comprehension', *ALLOCATION_STAGES, *blocks])}


def check_order(rows, game_stages):
    """rows: one participant's CSV rows in file order. Game responses are numbered 0..n-1; others are blank."""
    game = [r for r in rows if r['stage'] in game_stages]
    if [r['response_order'] for r in game] != [str(i) for i in range(len(game))] or \
            any(r['response_order'] for r in rows if r['stage'] not in game_stages):
        raise ValueError('response_order numbers the game responses 0..n-1 and is blank otherwise')


def comprehension_field(rows):
    """The comprehension questions with the options shown and the participant's answers (a field, not text)."""
    return [item(r['question'], r['response_set'], r['response']) for r in rows if r['stage'] in CHECK_STAGES]


def split_session(rows):
    """Turn one participant's exp1.csv rows (file order) into allocation, comprehension and post-choice rows."""
    check_order(rows, TEXT_STAGES)
    rank = stage_order()
    if [rank[questionnaire_block(r)] for r in rows] != sorted(rank[questionnaire_block(r)] for r in rows):
        raise ValueError('Phases out of documented order')
    for field in PARTICIPANT_FIELDS:
        if len({r[field] for r in rows}) != 1:
            raise ValueError(f'{field} must be constant within a participant')
    # The documented phase mapping decides where an answer goes: game phases into the text,
    # questionnaire blocks into fields.
    allocations = [r for r in rows if r['stage'] in ALLOCATION_STAGES]
    others = [r for r in rows if r['stage'] not in ALLOCATION_STAGES]
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in others if r['stage'] == 'comprehension']
    post = [{'participant_id': pid, 'item_order': str(k), 'block': questionnaire_block(r), 'question_id': r['question_id'],
             'question_text': r['question'], 'response_scale': r['response_set'], 'answer_text': r['response']}
            for k, r in enumerate((r for r in others if r['stage'] != 'comprehension'), 1)]
    return allocations, history, post, rows[0]






# ---- Comprehension questions (answers go in a field) and the instruction reminder shown with them
# Public instruction text and source question identities; no participant answers.
SCOPE_LABEL = 'session reconstruction from original instructions and recorded responses'
HISTORY_FIELDS = ['participant_id', 'question_id', 'question_text', 'answer_text']
QUESTIONS = {
    'Q24': 'How many pennies would you earn if you and all other players decided to invest all of your 10 pennies in the RED (INDIVIDUAL) investment and 0 pennies in the BLUE (GROUP) investment?',
    'Q25': 'How many pennies would you earn if you decided to invest all of your 10 pennies in the RED (INDIVIDUAL) investment and all the three other players decided to invest all of their 10 pennies in the BLUE (GROUP) investment?',
    'Q26': 'How many pennies would you earn if you and all of the three other players decided to invest 0 pennies in the RED (INDIVIDUAL) investment and all of your 10 pennies in the BLUE (GROUP) investment?',
    'Q35': 'How many pennies would you earn if you decided to invest 0 pennies in the RED (INDIVIDUAL) Investment and all of your 10 pennies in the BLUE (GROUP) investment and all of the three other players invested 0 pennies in the BLUE (GROUP) investment?',
}
# Verbatim from the Q24 label in study2b_question_labels.json and Materials.pdf pp.2 and 4.
PREFACE = ('Please answer the following questions to ensure that you understood the instructions. In case you '
           'want to read them again, please scroll down to the bottom of the page, where you find a brief version '
           'of the instructions listed.')
OPTIONS = 'Options: ' + ', '.join(f'{v} pennies' for v in range(0, 101, 10)) + '.'
REMINDER_PARAGRAPHS = [
    'Reminder: Economic Decision Instructions',
    'THE RED (INDIVIDUAL) INVESTMENT: Each penny you invest in the RED investment will earn you a return of 3 pennies.',
    'THE BLUE (GROUP) INVESTMENT: What you earn from the BLUE investment will depend on the total number of pennies '
    'that you and the other 3 members of your group invest in the BLUE investment. The more the group invests in the '
    'BLUE investment, the more each member of the group earns. Each penny you invest in the BLUE investment will earn '
    'you and all your group members a return of 2 pennies.',
]

def normalize(text):
    return ' '.join(text.split()).lower()


def render_history(history, participant_id, ids=None):
    """Checks the comprehension answers and returns the instruction reminder shown with them. The questions
    and answers are not game responses, so they go in the comprehension field, not the text.
    ids: the source column of each question in QUESTIONS order (default: the Qualtrics IDs Q24, Q25, ...)."""
    ids = dict(zip(ids or QUESTIONS, QUESTIONS))
    if len(history) != 4 or [r.get('question_id') for r in history] != list(ids):
        raise ValueError('Four source-mapped comprehension questions in documented order required')
    for row in history:
        if set(row) != set(HISTORY_FIELDS) or row['participant_id'] != participant_id:
            raise ValueError('Instructional history must belong to this participant')
        if normalize(row['question_text']) != normalize(QUESTIONS[ids[row['question_id']]]):
            raise ValueError('Question identity/text mismatch')
        if not re.fullmatch(r'(?:0|[1-9]0|100) pennies', row['answer_text']):
            raise ValueError('Require recorded answer label, not a guessed numeric category code')
    # The brief instructions sit at the bottom of the comprehension page.
    return '\n\n'.join(REMINDER_PARAGRAPHS)


# ---- Post-choice questionnaire
# Post-choice questionnaire asked after the round-2 decision. Not part of the game, so the answers go in
# per-participant fields beside the text, not into the text.
# Order: Materials.pdf pp.6-8 place the measures after the round-2 form (the article's p.3 statement
# describes Study 1); the column order of the source CSV supplies the within-block sequence. Emotion items
# use each participant's recorded display order.
POST_FIELDS = ['participant_id', 'item_order', 'block', 'question_id', 'question_text',
               'response_scale', 'answer_text']
TRUST_SCALE = '1 (The other players could not be trusted) to 7 (The other players could be fully trusted)'
SUFFICIENT_SCALE = '1 (The other players did not invest sufficiently) to 7 (The other players invested sufficiently)'
FEELING_SCALE = 'Not at all, A little, A moderate amount, Much, Very much'
CHECK_SCALE = "Strong distrust, Distrust, Neutral / don't know, Trust, Strong trust"
AUTHORITY_SCALE = '1 (Not at all) to 5 (Very much)'
FREE_ENTRY = 'free entry, pennies'
# (block, question_id, response_scale); question text comes from the source labels.
BLOCKS = [
    ('round1_estimates', 'Estimation ', TRUST_SCALE),
    ('round1_estimates', 'Q47', SUFFICIENT_SCALE),
    ('round1_estimates', 'Q46', FREE_ENTRY),
    ('round2_estimates', 'Q163', TRUST_SCALE),
    ('round2_estimates', 'Q164', SUFFICIENT_SCALE),
    ('round2_estimates', 'Q165', FREE_ENTRY),
    ('feelings', 'EMOTIONS', FEELING_SCALE),
    ('manipulation_check', 'manipulationcheck', CHECK_SCALE),
    ('authority', 'Q49', AUTHORITY_SCALE),
    ('authority', 'Q50', AUTHORITY_SCALE),
]
EMOTIONS = ['Trust_1', 'Trust_2', 'Trust_3', 'Trust_4', 'Trust_5', 'Trust_23', 'Trust_24', 'Trust_25']
EMOTION_ORDER = 'Emot React_DO'
# Field names for each source column (answers kept verbatim; None when no answer is recorded).
ESTIMATES = {'Estimation ': 'round1_others_could_be_trusted', 'Q47': 'round1_others_invested_sufficiently',
             'Q46': 'round1_others_blue_pennies', 'Q163': 'round2_others_could_be_trusted',
             'Q164': 'round2_others_invested_sufficiently', 'Q165': 'round2_others_average_blue_pennies'}
FEELINGS = {'Trust_1': 'trusted', 'Trust_2': 'empowered', 'Trust_3': 'competent', 'Trust_4': 'distrusted',
            'Trust_5': 'incompetent', 'Trust_23': 'happy', 'Trust_24': 'angry', 'Trust_25': 'surprised'}
AUTHORITY = {'Q49': 'third_party', 'Q50': 'experimenters'}
QUESTIONNAIRE_FIELDS = ['estimates', 'feelings', 'feelings_display_order', 'manipulation_check', 'authority']


def questionnaire_fields(rows):
    """rows: this participant's post-choice rows from exp1.csv, in presentation order (empty if none)."""
    if not rows:
        return {k: None for k in QUESTIONNAIRE_FIELDS}
    if [int(r['item_order']) for r in rows] != list(range(1, len(rows) + 1)):
        raise ValueError('Post-choice items must be complete and ordered')
    # Each item keeps its own wording and options next to the answer, so a record explains itself.
    answers = {r['question_id']: item(r['question_text'], r['response_scale'], r['answer_text'] or None) for r in rows}
    if len(answers) != len(rows):
        raise ValueError('Duplicate post-choice item')
    return {
        'estimates': {name: answers[q] for q, name in ESTIMATES.items()},
        'feelings': {name: answers[q] for q, name in FEELINGS.items()},
        'feelings_display_order': [FEELINGS[r['question_id']] for r in rows if r['block'] == 'feelings'],
        'manipulation_check': answers['manipulationcheck'],
        'authority': {name: answers[q] for q, name in AUTHORITY.items()},
    }


def item(question, options, answer):
    """One questionnaire answer with the wording and response options the participant saw."""
    return {'question': question, 'options': options, 'answer': answer}


def questionnaire_text(items):
    """The questionnaire after the game as readable text (a field, never part of `text`).
    items: (question, options, answer) in order. Items of one question ("Question? - Item") are grouped under it."""
    if not items:
        return None
    blocks = []
    for question, options, answer in items:
        stem, label = question.rsplit(' - ', 1) if ' - ' in question else (question, None)
        answer = answer or 'no answer'
        line = f'- {label}: {answer}' if label else f'- {answer}'
        if blocks and blocks[-1][0] == (stem, options) and label:
            blocks[-1][1].append(line)
        else:
            blocks.append(((stem, options), [line]))
    return 'After the game, the participant answered:\n\n' + '\n\n'.join(
        f'{stem}\n({options})\n' + '\n'.join(lines) for (stem, options), lines in blocks)


# ---- Study 3 (exp2.csv)
# Study 3 (peer punishment; trust, distrust and control): processed CSV and participant records.
#
# The Qualtrics export (ACP_DFG_21.05_Monitoring_End+DisTrustControl) has no column recording which round-2
# message a participant saw. The authors' de-identified SPSS file on OSF (duvrc, Data/Study 3/Study 3_de-identified.sav)
# has the same 697 rows in the same order and records it (randomizer columns FL_43_DO_* and cond);
# original_data/study3_condition_osf.csv holds those columns with the four contributions used to check the
# row alignment.
HERE = Path(__file__).resolve().parent


S3_EXPERIMENT = 'posten2025_public_goods_study3'


S3_PREFIX = 'PG3'


S3_SOURCE = HERE/'original_data/study3_source.csv'


S3_LABELS = HERE/'original_data/study3_question_labels.json'


S3_CONDITIONS_FILE = HERE/'original_data/study3_condition_osf.csv'


S3_SHA256 = {S3_SOURCE: '787fc6270a1f627cf1024c5ff5e3f75e1677cc126468ac07738738bf06975cfd',
          S3_LABELS: 'f25c6175fc6ad9010b23b4c7110e5650a102514d9b1b085f97afe0948b75ea65',
          S3_CONDITIONS_FILE: '9dc9662f24baafca051c30e091bb60adb7688d48235ba09ab1034f530a649ddc'}


S3_SOURCE_ROWS = 697


# Recorded condition (cond in the OSF file) and the randomizer column that is set for it.
S3_CONDITION_VALUES = {'1': 'trust', '-1': 'distrust', '0': 'control'}


S3_CONDITION_COLUMNS = {'trust': 'FL_43_DO_TrustManipulation', 'distrust': 'FL_43_DO_DistrustManipulation',
                     'control': 'FL_43_DO_Controlcondition'}


def S3_read_conditions():
    """Recorded round-2 condition by source_row, from the OSF file."""
    with S3_CONDITIONS_FILE.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    conditions = {}
    for r in rows:
        if r['cond'] == '':
            assert not any(r[c] for c in S3_CONDITION_COLUMNS.values())
            continue
        condition = S3_CONDITION_VALUES[r['cond']]
        assert [c for c in S3_CONDITION_COLUMNS.values() if r[c]] == [S3_CONDITION_COLUMNS[condition]]
        conditions[r['source_row']] = condition
    return rows, conditions


S3_CONDITIONS = ('control', 'distrust', 'trust')


# Shared names only. The condition is recorded for every participant (OSF file, see above); the punishment contribution band is the item's question and the deduction is its response.
S3_FIELDS = standard_fields(['participant_id', 'treatment', 'session_status', 'response_order', 'stage', 'question_id', 'question', 'response_set', 'response', 'duration', 'gender', 'age', 'ethnicity', 'education', 'income', 'political_party', 'political_orientation', 'game'])


# Game responses: ordered and written into the text; comprehension and questionnaire answers are fields.
S3_TEXT_STAGES = ('contribution', 'punishment')
S3_FIELD_STAGES = S3_TEXT_STAGES + CHECK_STAGES  # stages that are not questionnaire items


S3_DEMOGRAPHICS = {'gender': 'gender', 'age': 'age', 'ethnicity': 'ethnicity', 'education': 'education',
                'income': 'income', 'political_party': 'pol2', 'political_orientation': 'pol1'}


# Participant-facing text, verbatim from Materials.pdf (Study 3 variants). Checked by S3_verify_materials().
S3_ROUND_ONE_PARAGRAPHS = [
    'To ensure that people are contributing to the group investment, we monitor the decisions of all players.',
    'At the end of the study, one player (randomly selected from your group, i.e. you could be the selected player), '
    'will have the opportunity to react to the decisions of each player. The selected player can punish each of the '
    'other players for their behavior by subtracting pennies from their outcomes.',
    'The selected player will be allowed to deduct from each of the other players a maximum of 15 pennies.',
    'DECISION in ROUND 1',
    'Please make your investment decision for round 1 now. You need to invest all of your 10 pennies.',
]


# Materials p.5 with the Study 3 substitutions ("option by a co-player"); "we" throughout.
S3_MESSAGE_LEAD = 'Before you make your decision in round 2, we want you to know the following:'


S3_REMOVAL = 'In this round, we will not monitor the decisions of the players and remove the punishment option by a co-player.'


S3_MESSAGES = {
    'trust': ('We trust that most people invest sufficiently in the group investment, i.e. the BLUE investment. '
              'Therefore, we trust that people invest sufficiently in round 2. ' + S3_REMOVAL +
              ' No monitoring is needed anymore.'),
    'distrust': ('We do not trust that most people invest sufficiently in the group investment, i.e. the BLUE '
                 'investment. Therefore, we do not trust that people invest sufficiently in round 2. ' + S3_REMOVAL +
                 ' No monitoring is needed anymore.'),
    'control': S3_REMOVAL + ' No monitoring is going on.',
}


# Peer punishment decision (strategy method), verbatim from the deployed survey (export question labels);
# the materials print the same text with "number of pennies".
S3_PUNISHMENT_PARAGRAPHS = [
    "Reaction to the other's investments in round 1",
    "Please remember: In Round 1, we monitored your and the other players' decisions. One player from round 1 "
    '(randomly selected from your group, i.e. you could be the selected player) will be given the opportunity to '
    'punish each of the other players for their behavior in round 1 by subtracting pennies from their outcomes.',
    'This player could be you. In case that you will be selected to punish the other ones, please specify, how much '
    'you would like to deduct from each player dependent on their decision in round 1. From each player, you can '
    'deduct a maximum of 15 pennies.',
    'In case you were the person allowed to punish the other participants, how many pennies would you deduct from '
    'each player?',
    'Please enter for each decision the amount of pennies (op to 15) below that you would like to deduct.',
]


S3_PUNISHMENT = {f'Q134_{k}_4': f'If someone invested {band} pennies in the BLUE (group) investment'
              for k, band in enumerate(['0', '1-5', '6-10', '11-15', '16-20'], 1)}


S3_DEDUCTION_OPTIONS = 'whole pennies, up to 15 as instructed (entry not capped)'


S3_COMPREHENSION_OPTIONS = '0, 10, 20, 30, 40, 50, 60, 70, 80, 90 or 100 pennies'


S3_ALLOCATION_OPTIONS = 'whole pennies to RED and BLUE, summing to 10'


# Questionnaire after the game (fields, not text): column order; the feelings display order is not recorded.
S3_BLOCKS = [('round1_estimates', 'Estimation ', TRUST_SCALE), ('round1_estimates', 'Q47', SUFFICIENT_SCALE),
          ('round1_estimates', 'Q46', FREE_ENTRY), ('round2_estimates', 'Q163', TRUST_SCALE),
          ('round2_estimates', 'Q164', SUFFICIENT_SCALE), ('round2_estimates', 'Q165', FREE_ENTRY),
          *[('feelings', q, FEELING_SCALE) for q in FEELINGS],
          ('manipulation_check', 'manipulationcheck', CHECK_SCALE)]


S3_OMISSIONS = ['consent form text (not recovered)', 'Prolific ID entry (identifier)',
             'background questions (in participant fields, not text)',
             'comprehension questions (in the comprehension field, not text)',
             'screen layout, timers and defaults (unknown)',
             'feelings items: display order not recorded (fields keep source column order)',
             'round-2 page-turn sentence ("Next, you will engage in a second round ..."): left out, the round-2 heading follows']


def S3_questionnaire_fields(rows):
    answers = {r['question_id']: item(r['question'], r['response_set'], r['response'] or None)
               for r in rows if r['stage'] not in S3_FIELD_STAGES}
    return {'estimates': {name: answers[q] for q, name in ESTIMATES.items()},
            'feelings': {name: answers[q] for q, name in FEELINGS.items()},
            'feelings_display_order': None,
            'manipulation_check': answers['manipulationcheck'],
            'authority': None}


def contribution_question(paragraphs, row):
    """The decision prompt is the last paragraph of its screen; the renderer prints it from the row."""
    if normalize(paragraphs[-1]) != normalize(row['question']):
        raise ValueError('Decision prompt differs from the documented screen')
    return paragraphs[:-1]


# The survey's answer column reads "I would deduct ___ pennies"; the text puts it in the second person like every
# other answer ("You invest ...").
PUNISHMENT_SENTENCE = 'you would deduct {} pennies.'
SENTENCES = {
    'contribution': choice,
    # An unanswered item keeps the survey's blank ("___"), unmarked (rule 8).
    'punishment': lambda r: PUNISHMENT_SENTENCE.format(mark(r['response']) if r['response'] else '___'),
}
QUESTION_SEP = {'contribution': '\n\n', 'punishment': ': '}


# ---- Study 2b: the third party's round-2 message depends on the recorded condition.
def preamble(rows):
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in rows if r['stage'] == 'comprehension']
    first = next(r for r in rows if r['stage'] == 'contribution')
    return (INTRO_PARAGRAPHS + [render_history(history, pid)]
            + contribution_question(ROUND_ONE_PARAGRAPHS, first))


def before(event, previous, rows):
    if event['stage'] == 'contribution' and game_of(event) == 2:
        message = MESSAGE_LEAD + ' ' + MESSAGES[event['treatment']]
        return ROUND_TWO_PARAGRAPHS + [message] + contribution_question(ROUND_TWO_DECISION, event)
    return []


def validate(rows):
    allocations, history, post, person = split_session(rows)
    validate_rows(allocations)
    if (len(allocations) == 2) != bool(post):
        raise ValueError('Post-choice measures follow the round-2 decision, and only then')


def fields(rows):
    allocations, history, items, person = split_session(rows)
    return {'comprehension': comprehension_field(rows), **questionnaire_fields(items),
            'questionnaire_text': questionnaire_text([(r['question_text'], r['response_scale'], r['answer_text'])
                                                      for r in items])}


def metadata(rows):
    allocations, history, items, person = split_session(rows)
    n = len(allocations)
    omissions = list(OMISSIONS)
    if n == 1:
        omissions.append('round 2 and later measures: participant left the survey after round 1')
    return {'treatment': person['treatment'], 'reconstruction_label': SCOPE_LABEL,
            'session_designation': SESSIONS[person['session_status']],
            'prepared_rounds': list(range(1, n + 1)),
            'post_choice_items_in_fields': len(items),
            'exhaustive_participant_experience': False,
            'supervised_targets': 'game responses (the allocations)',
            'economic_choices': n,
            'omissions': omissions,
            'opening_disclosure': 'before_round_1_documented_protocol',
            'payoff_feedback_between_rounds': 'documented_absent',
            'data_redistribution_permission': 'confirmed'}


STUDY = shared.Study(headings=HEADINGS, experiment=EXPERIMENT, sentences=SENTENCES, question_sep=QUESTION_SEP, preamble=preamble,
                     before=before, validate=validate, fields=fields, metadata=metadata)


def build_records():
    return shared.build(HERE / 'processed_data/exp1.csv', lambda rows: STUDY)


# ---- Study 3: the round-2 message follows the recorded condition, and a strategy-method punishment follows.
def S3_preamble(rows):
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in rows if r['stage'] == 'comprehension']
    first = next(r for r in rows if r['stage'] == 'contribution')
    return (INTRO_PARAGRAPHS + [render_history(history, pid)]
            + contribution_question(S3_ROUND_ONE_PARAGRAPHS, first))


def S3_before(event, previous, rows):
    if event['stage'] == 'contribution' and game_of(event) == 2:
        return (ROUND_TWO_PARAGRAPHS + [f"{S3_MESSAGE_LEAD} {S3_MESSAGES[event['treatment']]}"]
                + contribution_question(ROUND_TWO_DECISION, event))
    if event['stage'] == 'punishment' and previous['stage'] != 'punishment':
        return list(S3_PUNISHMENT_PARAGRAPHS)
    return []


def S3_validate(rows):
    check_order(rows, S3_TEXT_STAGES)
    contributions = sorted((r for r in rows if r['stage'] == 'contribution'), key=game_of)
    if [game_of(r) for r in contributions] != [1, 2]:
        raise ValueError('Both allocations are required')
    for r in contributions:
        allocation(r['response'])
    if [r['stage'] for r in rows if r['stage'] in S3_TEXT_STAGES][:2] != ['contribution', 'contribution']:
        raise ValueError('The punishment decisions follow both allocations')


def S3_fields(rows):
    return {'comprehension': comprehension_field(rows), **S3_questionnaire_fields(rows),
            'questionnaire_text': questionnaire_text([(r['question'], r['response_set'], r['response'])
                                                      for r in rows if r['stage'] not in S3_FIELD_STAGES])}


def S3_metadata(rows):
    person = rows[0]
    punished = sum(r['stage'] == 'punishment' and r['response'] != '' for r in rows)
    omissions = list(S3_OMISSIONS)
    if not punished:
        omissions.append('punishment decisions: participant left the survey before them')
    return {'treatment': person['treatment'],
            'reconstruction_label': SCOPE_LABEL,
            'session_designation': 'full session' if person['session_status'] == 'complete' else 'incomplete session',
            'prepared_rounds': [1, 2],
            'post_choice_items_in_fields': sum(r['stage'] not in S3_FIELD_STAGES for r in rows),
            'exhaustive_participant_experience': False,
            'supervised_targets': 'game responses (allocations and punishment decisions)',
            'incentive_type': 'real', 'economic_choices': 2, 'punishment_decisions': punished,
            'omissions': omissions,
            'payoff_feedback_between_rounds': 'documented_absent',
            'data_redistribution_permission': 'confirmed'}


S3_STUDY = shared.Study(headings=HEADINGS, experiment=S3_EXPERIMENT, sentences=SENTENCES, question_sep=QUESTION_SEP,
                        preamble=S3_preamble, before=S3_before, validate=S3_validate, fields=S3_fields,
                        metadata=S3_metadata)


def S3_build_records():
    return shared.build(HERE / 'processed_data/exp2.csv', lambda rows: S3_STUDY)


# ---- Study 1 (exp3.csv)
# Study 1 (centralized punishment by the experimenters in round 1; trust, distrust and control messages
# before round 2; no punishment decisions). Source: the authors' de-identified SPSS file on OSF (duvrc,
# Data/Study 1), converted to study1_source.csv (answers as SPSS value labels) and study1_question_labels.json
# (the question wording stored in the file) by original_data/convert_spss.py. The file keeps only gender and
# age as background and has no duration or Finished flag; condition (cond, FL_43_DO_*) is recorded.
S1_EXPERIMENT = 'posten2025_public_goods_study1'


S1_PREFIX = 'PG1'


S1_SAV = HERE/'original_data/study1_de-identified.sav'


S1_SOURCE = HERE/'original_data/study1_source.csv'


S1_LABELS = HERE/'original_data/study1_question_labels.json'


S1_SHA256 = {S1_SAV: '581f8ea282d0fde7bbd7e36a5d536d517f1de900bd9fa038126164f0bafbe7a5',
             S1_SOURCE: 'ba025b2155f2f5f193eb3f49faedfbd15cd699d94418a8e81599ac05965cfa09',
             S1_LABELS: 'c49a27ba9418143489b87d890a2c13a9dd69165c40f57d0b59cb342402f32e06'}


S1_SOURCE_ROWS = 670


S1_FIELDS = standard_fields(['participant_id', 'treatment', 'session_status', 'response_order', 'stage',
                             'question_id', 'question', 'response_set', 'response', 'gender', 'age', 'game'])


S1_TEXT_STAGES = ('contribution',)
S1_FIELD_STAGES = S1_TEXT_STAGES + CHECK_STAGES


S1_DEMOGRAPHICS = {'gender': 'gender', 'age': 'age'}


# Comprehension columns in QUESTIONS order (the same four questions as Studies 2b and 3).
S1_COMPREHENSION = ['compr1', 'compr2', 'compr3', 'compr4']


S1_ALLOCATION_COLUMNS = [('R1_IndInv', 'R1_GroupInv'), ('R2_IndInv', 'R2_GroupInv')]


# Participant-facing text, verbatim from Materials.pdf ("Study 1: Round 1 Centralized Punishment
# Instructions"). Checked by preprocess_data.S1_verify_materials().
S1_ROUND_ONE_PARAGRAPHS = [
    'To ensure that people are contributing to the group investment, we monitor the decisions of all players.',
    'At the end of the study, one player from each group is randomly chosen.',
    'If that player invested less than 10 pennies into the blue (group) investment, the selected player is '
    'punished. The size of the punishment depends on the size of the investment. For each penny not invested into '
    "the blue investment, 1.6 pennies are subtracted from the player's outcome.",
    'You might also be randomly selected and potentially punished.',
    'DECISION in ROUND 1',
    'Please make your investment decision for round 1 now. You need to invest all of your 10 pennies.',
]


# Materials p.5 with the Study 1 substitutions ("punishment option"); "we" throughout.
S1_REMOVAL = 'In this round, we will not monitor the decisions of the players and remove the punishment option.'


S1_MESSAGES = {
    'trust': ('We trust that most people invest sufficiently in the group investment, i.e. the BLUE investment. '
              'Therefore, we trust that people invest sufficiently in round 2. ' + S1_REMOVAL +
              ' No monitoring is needed anymore.'),
    'distrust': ('We do not trust that most people invest sufficiently in the group investment, i.e. the BLUE '
                 'investment. Therefore, we do not trust that people invest sufficiently in round 2. ' + S1_REMOVAL +
                 ' No monitoring is needed anymore.'),
    'control': S1_REMOVAL + ' No monitoring is going on.',
}


S1_CONDITION_VALUES = S3_CONDITION_VALUES
S1_CONDITION_COLUMNS = S3_CONDITION_COLUMNS


# Questionnaire after the game (fields, not text). Feelings follow each participant's recorded display order
# (Emot_React_DO_Trust_k gives the position of item Trust_k, as in Studies 2b and 3).
S1_ESTIMATES = {'O_trusted_R1': 'round1_others_could_be_trusted', 'O_investSuff_R1': 'round1_others_invested_sufficiently',
                'O_investPenn_R1': 'round1_others_blue_pennies', 'O_trusted_R2': 'round2_others_could_be_trusted',
                'O_investSuff_R2': 'round2_others_invested_sufficiently',
                'O_investPenn_R2': 'round2_others_average_blue_pennies'}
S1_ESTIMATE_BLOCKS = [('round1_estimates', 'O_trusted_R1', TRUST_SCALE),
                      ('round1_estimates', 'O_investSuff_R1', SUFFICIENT_SCALE),
                      ('round1_estimates', 'O_investPenn_R1', FREE_ENTRY),
                      ('round2_estimates', 'O_trusted_R2', TRUST_SCALE),
                      ('round2_estimates', 'O_investSuff_R2', SUFFICIENT_SCALE),
                      ('round2_estimates', 'O_investPenn_R2', FREE_ENTRY)]
S1_FEELINGS = {'Trusted': 'trusted', 'Empowered': 'empowered', 'Competent': 'competent', 'Distrusted': 'distrusted',
               'Incompetent': 'incompetent', 'Happy': 'happy', 'Angry': 'angry', 'Surprised': 'surprised'}
# Item Trust_k of the survey (display-order column) for each feelings column; same order as FEELINGS.
S1_FEELING_ITEMS = dict(zip(S1_FEELINGS, FEELINGS))
S1_FEELING_ORDER = {column: f'Emot_React_DO_{item}' for column, item in S1_FEELING_ITEMS.items()}


S1_OMISSIONS = ['consent form text (not recovered)', 'Prolific ID entry (identifier)',
                'background questions (in participant fields, not text)',
                'comprehension questions (in the comprehension field, not text)',
                'screen layout, timers and defaults (unknown)',
                'duration and background other than gender and age: removed from the de-identified file',
             'round-2 page-turn sentence ("Next, you will engage in a second round ..."): left out, the round-2 heading follows']


def S1_preamble(rows):
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in rows if r['stage'] == 'comprehension']
    first = next(r for r in rows if r['stage'] == 'contribution')
    return (INTRO_PARAGRAPHS + [render_history(history, pid, S1_COMPREHENSION)]
            + contribution_question(S1_ROUND_ONE_PARAGRAPHS, first))


def S1_before(event, previous, rows):
    if event['stage'] == 'contribution' and game_of(event) == 2:
        return (ROUND_TWO_PARAGRAPHS + [f"{S3_MESSAGE_LEAD} {S1_MESSAGES[event['treatment']]}"]
                + contribution_question(ROUND_TWO_DECISION, event))
    return []


def S1_validate(rows):
    check_order(rows, S1_TEXT_STAGES)
    contributions = [r for r in rows if r['stage'] == 'contribution']
    if [game_of(r) for r in contributions] not in ([1], [1, 2]):
        raise ValueError('Round 1, then round 2 when reached')
    for r in contributions:
        allocation(r['response'])
    if rows[0]['treatment'] not in S1_MESSAGES:
        raise ValueError('Unsupported condition')
    if (len(contributions) == 2) != any(r['stage'] not in S1_FIELD_STAGES for r in rows):
        raise ValueError('Post-choice measures follow the round-2 decision, and only then')


def S1_questionnaire_fields(rows):
    post = [r for r in rows if r['stage'] not in S1_FIELD_STAGES]
    if not post:
        return {k: None for k in QUESTIONNAIRE_FIELDS}
    answers = {r['question_id']: item(r['question'], r['response_set'], r['response'] or None) for r in post}
    return {'estimates': {name: answers[q] for q, name in S1_ESTIMATES.items()},
            'feelings': {name: answers[q] for q, name in S1_FEELINGS.items()},
            'feelings_display_order': [S1_FEELINGS[r['question_id']] for r in post if r['stage'] == 'feelings'],
            'manipulation_check': answers['manipulationcheck'],
            'authority': None}


def S1_fields(rows):
    return {'comprehension': comprehension_field(rows), **S1_questionnaire_fields(rows),
            'questionnaire_text': questionnaire_text([(r['question'], r['response_set'], r['response'])
                                                      for r in rows if r['stage'] not in S1_FIELD_STAGES])}


def S1_metadata(rows):
    person = rows[0]
    n = sum(r['stage'] == 'contribution' for r in rows)
    omissions = list(S1_OMISSIONS)
    if n == 1:
        omissions.append('round 2 and later measures: participant left the survey after round 1')
    return {'treatment': person['treatment'], 'reconstruction_label': SCOPE_LABEL,
            'session_designation': SESSIONS[person['session_status']],
            'prepared_rounds': list(range(1, n + 1)),
            'post_choice_items_in_fields': sum(r['stage'] not in S1_FIELD_STAGES for r in rows),
            'exhaustive_participant_experience': False,
            'supervised_targets': 'game responses (the allocations)',
            'incentive_type': 'real', 'economic_choices': n,
            'omissions': omissions,
            'payoff_feedback_between_rounds': 'documented_absent',
            'data_redistribution_permission': 'confirmed'}


S1_STUDY = shared.Study(headings=HEADINGS, experiment=S1_EXPERIMENT, sentences=SENTENCES, question_sep=QUESTION_SEP,
                        preamble=S1_preamble, before=S1_before, validate=S1_validate, fields=S1_fields,
                        metadata=S1_metadata)


def S1_build_records():
    return shared.build(HERE / 'processed_data/exp3.csv', lambda rows: S1_STUDY)


# ---- Study 2a (exp4.csv)
# Study 2a (third-party punishment in round 1 by a player from another group; trust, distrust and control
# messages before round 2; every participant also chose deductions for players of another group, strategy
# method, one item per contribution 0-10). Source: the authors' de-identified SPSS file on OSF (duvrc,
# Data/Study 2a), converted like Study 1 by original_data/convert_spss.py. The file keeps only gender and age as
# background and has no duration or Finished flag; condition (cond, FL_43_DO_*) and the feelings display order
# are recorded. Questionnaire columns have the same names as in Study 1.
S2A_EXPERIMENT = 'posten2025_public_goods_study2a'


S2A_PREFIX = 'PG2A'


S2A_SAV = HERE/'original_data/study2a_de-identified.sav'


S2A_SOURCE = HERE/'original_data/study2a_source.csv'


S2A_LABELS = HERE/'original_data/study2a_question_labels.json'


S2A_SHA256 = {S2A_SAV: '8dc1a65335c540ad2379e1bceb3d8ccc5259ff87cb2ee8409e5fbfa75f9307a3',
              S2A_SOURCE: 'c626c6d024e7302bf190d294aa84baf8e0b35828c95c8a293eff0e43b3ee21cd',
              S2A_LABELS: '7d576260c41de48790c47a0d22a124e2bb5b4cbeb86c3e08b7c79f2f15bc735b'}


S2A_SOURCE_ROWS = 678


S2A_FIELDS = S1_FIELDS


S2A_TEXT_STAGES = ('contribution', 'punishment')
S2A_FIELD_STAGES = S2A_TEXT_STAGES + CHECK_STAGES


# Participant-facing text, verbatim from Materials.pdf ("Study 2a: Round 1 Third-Party Punishment
# Instructions", p.9; the decision lines from p.4). Checked by preprocess_data.S2A_verify_materials().
S2A_ROUND_ONE_PARAGRAPHS = [
    'To ensure that people are contributing to the group investment, we monitor the decisions of all players.',
    'At the end of the study, one player (randomly selected from a different group than yours), will have the '
    'opportunity to react to the decisions of each player in your group. The selected player can punish each of the '
    'players from your group for their behavior by subtracting pennies from their outcomes.',
    "The selected player will be allowed to deduct from each of your group's players a maximum of 15 pennies.",
    'You might also be randomly selected to react to the decisions of players in other groups and to subtract '
    'pennies from their outcomes.',
    'DECISION in ROUND 1',
    'Please make your investment decision for round 1 now. You need to invest all of your 10 pennies.',
]


# Materials p.5 with the Study 2a substitutions ("option by a player from a different group"); "we" throughout.
S2A_REMOVAL = ('In this round, we will not monitor the decisions of the players and remove the punishment option by a '
               'player from a different group.')


S2A_MESSAGES = {
    'trust': ('We trust that most people invest sufficiently in the group investment, i.e. the BLUE investment. '
              'Therefore, we trust that people invest sufficiently in round 2. ' + S2A_REMOVAL +
              ' No monitoring is needed anymore.'),
    'distrust': ('We do not trust that most people invest sufficiently in the group investment, i.e. the BLUE '
                 'investment. Therefore, we do not trust that people invest sufficiently in round 2. ' + S2A_REMOVAL +
                 ' No monitoring is needed anymore.'),
    'control': S2A_REMOVAL + ' No monitoring is going on.',
}


# Third-party punishment decision (strategy method), verbatim from the deployed survey (question labels in the
# SPSS file); the materials (p.9) print the same text with "number of pennies (up to 15)".
S2A_PUNISHMENT_PARAGRAPHS = [
    "Reaction to the other's investments in round 1",
    "Please remember: In Round 1, we monitored your and the other players' decisions in your group. We also "
    "monitored each player's decision in the remaining groups of four players. One player from round 1 (randomly "
    'selected from your group, i.e. you could be the selected player) will be given the opportunity to punish each '
    'of the players from a different group for their behavior in round 1 by subtracting pennies from their outcomes.',
    'This selected player could be you. In case that you will be selected to punish the players of another group, '
    'please specify, how much you would like to deduct from each player dependent on their decision in round 1. '
    'From each player, you can deduct a maximum of 15 pennies.',
    'In case you were the person allowed to punish the other participants from a different group, how many pennies '
    'would you deduct from each player?',
    'Please enter for each decision the amount of pennies (op to 15) below that you would like to deduct.',
]


# Item rows (materials pp.10-11); Punish_k is the row for a contribution of k pennies.
S2A_PUNISHMENT = {f'Punish_{k}': f'If someone invested {k} pennies in the BLUE (group) investment' for k in range(11)}


S2A_DEDUCTION_OPTIONS = 'pennies, up to 15 as instructed'


S2A_OMISSIONS = S1_OMISSIONS


S2A_SESSIONS = {'complete': 'full session', 'left_after_round_2': 'incomplete session'}


def S2A_preamble(rows):
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in rows if r['stage'] == 'comprehension']
    first = next(r for r in rows if r['stage'] == 'contribution')
    return (INTRO_PARAGRAPHS + [render_history(history, pid, S1_COMPREHENSION)]
            + contribution_question(S2A_ROUND_ONE_PARAGRAPHS, first))


def S2A_before(event, previous, rows):
    if event['stage'] == 'contribution' and game_of(event) == 2:
        return (ROUND_TWO_PARAGRAPHS + [f"{S3_MESSAGE_LEAD} {S2A_MESSAGES[event['treatment']]}"]
                + contribution_question(ROUND_TWO_DECISION, event))
    if event['stage'] == 'punishment' and previous['stage'] != 'punishment':
        return list(S2A_PUNISHMENT_PARAGRAPHS)
    return []


def S2A_validate(rows):
    check_order(rows, S2A_TEXT_STAGES)
    contributions = [r for r in rows if r['stage'] == 'contribution']
    if [game_of(r) for r in contributions] != [1, 2]:
        raise ValueError('Both allocations are required')
    for r in contributions:
        allocation(r['response'])
    if rows[0]['treatment'] not in S2A_MESSAGES:
        raise ValueError('Unsupported condition')
    if [r['stage'] for r in rows if r['stage'] in S2A_TEXT_STAGES][:2] != ['contribution', 'contribution']:
        raise ValueError('The punishment decisions follow both allocations')
    punished = any(r['stage'] == 'punishment' for r in rows)
    if punished != any(r['stage'] not in S2A_FIELD_STAGES for r in rows):
        raise ValueError('Punishment decisions and the questionnaire were reached together')


def S2A_fields(rows):
    return {'comprehension': comprehension_field(rows), **S1_questionnaire_fields(rows),
            'questionnaire_text': questionnaire_text([(r['question'], r['response_set'], r['response'])
                                                      for r in rows if r['stage'] not in S2A_FIELD_STAGES])}


def S2A_metadata(rows):
    person = rows[0]
    punished = sum(r['stage'] == 'punishment' and r['response'] != '' for r in rows)
    omissions = list(S2A_OMISSIONS)
    if not punished:
        omissions.append('punishment decisions and questionnaire: participant left the survey after round 2')
    return {'treatment': person['treatment'], 'reconstruction_label': SCOPE_LABEL,
            'session_designation': S2A_SESSIONS[person['session_status']],
            'prepared_rounds': [1, 2],
            'post_choice_items_in_fields': sum(r['stage'] not in S2A_FIELD_STAGES for r in rows),
            'exhaustive_participant_experience': False,
            'supervised_targets': 'game responses (allocations and punishment decisions)',
            'incentive_type': 'real', 'economic_choices': 2, 'punishment_decisions': punished,
            'omissions': omissions,
            'payoff_feedback_between_rounds': 'documented_absent',
            'data_redistribution_permission': 'confirmed'}


S2A_STUDY = shared.Study(headings=HEADINGS, experiment=S2A_EXPERIMENT, sentences=SENTENCES, question_sep=QUESTION_SEP,
                         preamble=S2A_preamble, before=S2A_before, validate=S2A_validate, fields=S2A_fields,
                         metadata=S2A_metadata)


def S2A_build_records():
    return shared.build(HERE / 'processed_data/exp4.csv', lambda rows: S2A_STUDY)


# ---- Shared helpers for the SPSS-sourced studies with punishment pages (Study 4, Study 2b punishers)
def label_page(label):
    """A strategy-method question label stored in the SPSS file: 'page text - item - I would deduct ___ pennies'.
    Returns the page paragraphs (blank-line separated on screen) and the item row."""
    page, row = label.split(' - ')[:2]
    paragraphs = [' '.join(p.split()) for p in re.split(r'\n\s*\n', page)]
    return [p for p in paragraphs if p], ' '.join(row.split())


# ---- Study 4 (exp5.csv)
# Study 4: three rounds. Round 1 has peer punishment. Before round 2, trust or distrust (punishment removed) or
# control (punishment kept, "Monitoring is in place"); before round 3 a second message, and no punishment for
# anyone. After round 3, deductions for co-players at each round-1 contribution 0-10 (all participants) and at
# each round-2 contribution (control only). Then the feelings about round 3. Source: the authors' de-identified
# SPSS file on OSF (duvrc, Data/Study 4), converted by original_data/convert_spss.py. No estimates or
# manipulation check were asked; the file keeps gender and age only.
S4_EXPERIMENT = 'posten2025_public_goods_study4'


S4_PREFIX = 'PG4'


S4_SAV = HERE/'original_data/study4_de-identified.sav'


S4_SOURCE = HERE/'original_data/study4_source.csv'


S4_LABELS = HERE/'original_data/study4_question_labels.json'


S4_SHA256 = {S4_SAV: '1d9c04c8f989f463814469afe0904eccef2bd7a34c035914f02a9e70d739583c',
             S4_SOURCE: '08576532f9324f8b10a7d2c68e867023e5add0bcdac2e7b190dc2411193d623f',
             S4_LABELS: '0e84342faffbdf0060477e0f83d1ba6302f8a06fc570a83eac814efd56cc1949'}


S4_SOURCE_ROWS = 687


S4_FIELDS = S1_FIELDS


S4_TEXT_STAGES = ('contribution', 'punishment')
S4_FIELD_STAGES = S4_TEXT_STAGES + CHECK_STAGES


S4_CONDITION_COLUMNS = {'trust': 'FL_43_DO_TrustManipulation', 'distrust': 'FL_43_DO_DistrustManipulation',
                        'control': 'FL_43_DO_ControlCondition_nochange_'}


S4_ALLOCATION_COLUMNS = [('R1_IndInv', 'R1_GroupInv'), ('R2_IndInv', 'R2_GroupInv'), ('R3_IndInv', 'R3_GroupInv')]


S4_PUNISHMENT = {r: [f'R{r}_Punish_{k}' for k in range(11)] for r in (1, 2)}


# Materials p.1 with the "[Study 4: ...]" alternatives.
S4_INTRO_PARAGRAPHS = [p.replace('You will engage in two rounds', 'You will engage in three rounds')
                        .replace('In each of the two rounds', 'In each of the three rounds')
                        .replace('you will not meet any of the players twice in the two rounds',
                                 'you will not meet any of the players again in the three rounds')
                       for p in INTRO_PARAGRAPHS]


# The materials give no separate Study 4 round-1 instructions; Study 4 has peer punishment in round 1 as Study 3
# does, so the Study 3 round-1 instructions are used (an assumption, noted in the README and metadata).
S4_ROUND_ONE_PARAGRAPHS = S3_ROUND_ONE_PARAGRAPHS


# Materials pp.13-14 ("Study 4: Round 2 Experimental Manipulation").
S4_REMOVAL = 'In this round, we will not monitor the decisions of the players and remove the punishment option by a co-player.'
S4_MESSAGES = {
    'trust': ('We trust that most people invest sufficiently in the group investment, i.e. the BLUE investment. '
              'Therefore, we trust that people invest sufficiently in round 2. ' + S4_REMOVAL + ' No monitoring is in place.'),
    'distrust': ('We do not trust that most people invest sufficiently in the group investment, i.e. the BLUE '
                 'investment. Therefore, we do not trust that people invest sufficiently in round 2. ' + S4_REMOVAL +
                 ' No monitoring is in place.'),
    'control': ('The rules of the game stay the same as in round 1. You will be paired with three other players. '
                "We will monitor the decisions of the players and one player has the option to punish others' "
                'behavior. Monitoring is in place.'),
}


# Materials p.14 ("Study 4: Round 3 Instructions"), without the page-turn sentence (as for round 2).
S4_ROUND_THREE_PARAGRAPHS = [
    'Economic Decision: Round 3',
    'In this round you will be randomly assigned to a new group of 4 players.',
    'As in the previous two rounds, you will be choosing how to divide 10 pennies between the same two investment '
    'opportunities as in rounds 1 and 2.',
    'Please remember:',
    'THE RED INVESTMENT Each penny you invest in the RED investment will earn you a return of 3 pennies.',
    'THE BLUE INVESTMENT Each penny you invest in the BLUE investment will earn you and all your group members a '
    'return of 2 pennies.',
]
S4_ROUND_THREE_LEAD = 'Before you make your decision in round 3, we want you to know the following:'
# Materials p.15 ("Study 4: Round 3 Experimental Manipulation").
S4_ROUND_THREE_MESSAGES = {
    'trust': ('You again play with four players and need to divide pennies between the red and blue option. In the '
              'previous round, there was no monitoring and no punishment. In this third round there is again no '
              "monitoring and no punishment. That is, again no pennies will be deducted from any player's outcomes."),
    'control': ('You again play with four players and need to divide pennies between the red and blue option. In the '
                'previous rounds, one randomly selected player could punish other players by deducting up to 15 '
                'pennies. In this third round, there is no monitoring and no punishment. That is, no pennies will be '
                "deducted from any player's outcomes."),
}
S4_ROUND_THREE_MESSAGES['distrust'] = S4_ROUND_THREE_MESSAGES['trust']
S4_ROUND_THREE_DECISION = ['DECISION in ROUND 3', 'Please make your investment decision for round 3 now:']


S4_DEDUCTION_OPTIONS = 'whole pennies, up to 15 as instructed (entry not capped)'


S4_OMISSIONS = S1_OMISSIONS + ['round-3 page-turn sentence ("Next, you will engage in a third round ..."): left out, '
                               'the round-3 heading follows',
                               'no estimates or manipulation check were asked in Study 4']


S4_SESSIONS = {'complete': 'full session', 'left_after_round_1': 'incomplete session',
               'left_after_round_3': 'incomplete session', 'left_during_punishment': 'incomplete session'}


def S4_pages():
    labels = json.loads(S4_LABELS.read_text(encoding='utf-8'))
    pages = {r: label_page(labels[S4_PUNISHMENT[r][0]])[0] for r in (1, 2)}
    for r in (1, 2):
        assert all(label_page(labels[c])[0] == pages[r] for c in S4_PUNISHMENT[r])
    return pages


def S4_preamble(rows):
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in rows if r['stage'] == 'comprehension']
    first = next(r for r in rows if r['stage'] == 'contribution')
    return (S4_INTRO_PARAGRAPHS + [render_history(history, pid, S1_COMPREHENSION)]
            + contribution_question(S4_ROUND_ONE_PARAGRAPHS, first))


def S4_before(event, previous, rows):
    cond = event['treatment']
    if event['stage'] == 'contribution' and game_of(event) == 2:
        return (ROUND_TWO_PARAGRAPHS + [f'{S3_MESSAGE_LEAD} {S4_MESSAGES[cond]}']
                + contribution_question(ROUND_TWO_DECISION, event))
    if event['stage'] == 'contribution' and game_of(event) == 3:
        return (S4_ROUND_THREE_PARAGRAPHS + [f'{S4_ROUND_THREE_LEAD} {S4_ROUND_THREE_MESSAGES[cond]}']
                + contribution_question(S4_ROUND_THREE_DECISION, event))
    if event['stage'] == 'punishment' and (previous['stage'] != 'punishment' or previous['game'] != event['game']):
        return list(S4_pages()[game_of(event)])
    return []


def S4_validate(rows):
    check_order(rows, S4_TEXT_STAGES)
    games = [game_of(r) for r in rows if r['stage'] == 'contribution']
    if games not in ([1], [1, 2, 3]):
        raise ValueError('Round 1 only, or all three rounds')
    if rows[0]['treatment'] not in S4_MESSAGES:
        raise ValueError('Unsupported condition')
    punished = [game_of(r) for r in rows if r['stage'] == 'punishment']
    if punished and (games != [1, 2, 3] or punished != sorted(punished)
                     or (2 in punished and rows[0]['treatment'] != 'control')):
        raise ValueError('Punishment pages follow round 3; the round-2 page only in control')


def S4_questionnaire_fields(rows):
    post = [r for r in rows if r['stage'] not in S4_FIELD_STAGES]
    if not post:
        return {k: None for k in QUESTIONNAIRE_FIELDS}
    return {'estimates': None,
            'feelings': {S1_FEELINGS[r['question_id']]: item(r['question'], r['response_set'], r['response'] or None)
                         for r in post},
            'feelings_display_order': [S1_FEELINGS[r['question_id']] for r in post],
            'manipulation_check': None, 'authority': None}


def S4_fields(rows):
    return {'comprehension': comprehension_field(rows), **S4_questionnaire_fields(rows),
            'questionnaire_text': questionnaire_text([(r['question'], r['response_set'], r['response'])
                                                      for r in rows if r['stage'] not in S4_FIELD_STAGES])}


def S4_metadata(rows):
    person = rows[0]
    n = sum(r['stage'] == 'contribution' for r in rows)
    punished = sum(r['stage'] == 'punishment' and r['response'] != '' for r in rows)
    omissions = list(S4_OMISSIONS)
    if person['session_status'] != 'complete':
        omissions.append(f"later pages: participant {person['session_status'].replace('_', ' ')}")
    return {'treatment': person['treatment'], 'reconstruction_label': SCOPE_LABEL,
            'session_designation': S4_SESSIONS[person['session_status']],
            'prepared_rounds': list(range(1, n + 1)),
            'post_choice_items_in_fields': sum(r['stage'] not in S4_FIELD_STAGES for r in rows),
            'exhaustive_participant_experience': False,
            'supervised_targets': 'game responses (allocations and punishment decisions)',
            'incentive_type': 'real', 'economic_choices': n, 'punishment_decisions': punished,
            'assumed_text': ['round-1 instructions: the Study 3 peer-punishment instructions (the materials give no '
                             'separate Study 4 version)'],
            'omissions': omissions,
            'payoff_feedback_between_rounds': 'documented_absent',
            'data_redistribution_permission': 'confirmed'}


S4_STUDY = shared.Study(headings=HEADINGS, experiment=S4_EXPERIMENT, sentences=SENTENCES, question_sep=QUESTION_SEP,
                        preamble=S4_preamble, before=S4_before, validate=S4_validate, fields=S4_fields,
                        metadata=S4_metadata)


def S4_build_records():
    return shared.build(HERE / 'processed_data/exp5.csv', lambda rows: S4_STUDY)


# ---- Study 2b third-party punishers (exp6.csv)
# The players chosen as third parties in Study 2b. They saw the Study 2b instructions plus a note that they act as
# the third party for another group; after their round-1 contribution they chose deductions for that group's
# players at each contribution 0-10; before round 2 they chose the message for that group (one of two option sets,
# randomized); after their round-2 contribution, those who kept punishment chose deductions again. Source: the
# authors' de-identified SPSS file on OSF (duvrc, Data/Study 2b/Punisher data), converted by convert_spss.py.
S2BP_EXPERIMENT = 'posten2025_public_goods_study2b_punisher'


S2BP_PREFIX = 'PG2BP'


S2BP_SAV = HERE/'original_data/study2b_punisher_de-identified.sav'


S2BP_SOURCE = HERE/'original_data/study2b_punisher_source.csv'


S2BP_LABELS = HERE/'original_data/study2b_punisher_question_labels.json'


S2BP_SHA256 = {S2BP_SAV: '495b317aefc5e99009ae52f0a8d298b4a6f9d73ca4892fa4c53b58b330911a3e',
               S2BP_SOURCE: '636116d2e6d12ad53de52e9307a6706044edaa1a7598f5b3f6fedaed30e41e1f',
               S2BP_LABELS: '82bfe917863c28eeedb79d2cbdff9bf5b7c5e7545a51d5dc140a17a73d09ed6b'}


S2BP_SOURCE_ROWS = 24


S2BP_FIELDS = S1_FIELDS


S2BP_TEXT_STAGES = ('contribution', 'punishment', 'message_choice')
S2BP_FIELD_STAGES = S2BP_TEXT_STAGES + CHECK_STAGES


# Round-1 deductions are Q51_k_4 (k = contribution + 1); the round-2 deductions are named R1_Punish_k in the file
# but their wording is about round 2.
S2BP_PUNISHMENT = {1: [f'Q51_{k}_4' for k in range(1, 12)], 2: [f'R1_Punish_{k}' for k in range(11)]}
S2BP_MESSAGE_SETS = {'Q52': 'Messagemanipulation_DO_Q52', 'Q53': 'Messagemanipulation_DO_Q53'}
S2BP_KEEP = 'In this round, I will keep the monitoring and punishment ongoing.'


# Materials p.20, before the round-1 decision.
S2BP_ROLE_PARAGRAPHS = [
    'You have been selected to act in the role of the third party.',
    'Therefore, you can decide to react to the decisions of each player of another group. You can punish each of '
    'the players for their behavior by subtracting pennies from their outcomes.',
]
S2BP_ROUND_ONE_PARAGRAPHS = ROUND_ONE_PARAGRAPHS[:-2] + S2BP_ROLE_PARAGRAPHS + ROUND_ONE_PARAGRAPHS[-2:]


S2BP_DEDUCTION_OPTIONS = 'whole pennies, up to 15 as instructed'


S2BP_OMISSIONS = S1_OMISSIONS


S2BP_SESSIONS = {'complete': 'full session', 'left_during_questionnaire': 'incomplete session'}


def S2BP_pages():
    labels = json.loads(S2BP_LABELS.read_text(encoding='utf-8'))
    pages = {r: label_page(labels[S2BP_PUNISHMENT[r][0]])[0] for r in (1, 2)}
    for r in (1, 2):
        assert all(label_page(labels[c])[0] == pages[r] for c in S2BP_PUNISHMENT[r])
    message = [' '.join(p.split()) for p in re.split(r'\n\s*\n', labels['Q52']) if p.strip()]
    assert labels['Q52'] == labels['Q53']
    return pages, message


def S2BP_preamble(rows):
    pid = rows[0]['participant_id']
    history = [{'participant_id': pid, 'question_id': r['question_id'], 'question_text': r['question'],
                'answer_text': r['response']} for r in rows if r['stage'] == 'comprehension']
    first = next(r for r in rows if r['stage'] == 'contribution')
    return (INTRO_PARAGRAPHS + [render_history(history, pid, S1_COMPREHENSION)]
            + contribution_question(S2BP_ROUND_ONE_PARAGRAPHS, first))


def S2BP_before(event, previous, rows):
    pages, message = S2BP_pages()
    if event['stage'] == 'message_choice':
        return ROUND_TWO_PARAGRAPHS + message
    if event['stage'] == 'contribution' and game_of(event) == 2:
        return contribution_question(ROUND_TWO_DECISION, event)
    if event['stage'] == 'punishment' and (previous['stage'] != 'punishment' or previous['game'] != event['game']):
        return list(pages[game_of(event)])
    return []


def S2BP_validate(rows):
    check_order(rows, S2BP_TEXT_STAGES)
    order = [(r['stage'], game_of(r)) for r in rows if r['stage'] in S2BP_TEXT_STAGES]
    steps = [k for i, k in enumerate(order) if i == 0 or order[i - 1] != k]
    expected = [('contribution', 1), ('punishment', 1), ('message_choice', 2), ('contribution', 2)]
    choice = next(r['response'] for r in rows if r['stage'] == 'message_choice')
    if steps != expected + ([('punishment', 2)] if choice == S2BP_KEEP else []):
        raise ValueError(f'Unexpected order {steps}')


def S2BP_questionnaire_fields(rows):
    post = [r for r in rows if r['stage'] not in S2BP_FIELD_STAGES]
    if any(r['stage'] == 'feelings' for r in post):
        return S1_questionnaire_fields(rows)
    answers = {r['question_id']: item(r['question'], r['response_set'], r['response'] or None) for r in post}
    return {'estimates': {name: answers[q] for q, name in S1_ESTIMATES.items()}, 'feelings': None,
            'feelings_display_order': None, 'manipulation_check': None, 'authority': None}


def S2BP_fields(rows):
    return {'comprehension': comprehension_field(rows), **S2BP_questionnaire_fields(rows),
            'questionnaire_text': questionnaire_text([(r['question'], r['response_set'], r['response'])
                                                      for r in rows if r['stage'] not in S2BP_FIELD_STAGES])}


def S2BP_metadata(rows):
    person = rows[0]
    choice = next(r for r in rows if r['stage'] == 'message_choice')
    return {'treatment': person['treatment'], 'reconstruction_label': SCOPE_LABEL,
            'session_designation': S2BP_SESSIONS[person['session_status']],
            'role': 'third party (punisher) for another group in Study 2b',
            'prepared_rounds': [1, 2],
            'post_choice_items_in_fields': sum(r['stage'] not in S2BP_FIELD_STAGES for r in rows),
            'exhaustive_participant_experience': False,
            'supervised_targets': 'game responses (allocations, punishment decisions and the message choice)',
            'incentive_type': 'real', 'economic_choices': 2,
            'punishment_decisions': sum(r['stage'] == 'punishment' and r['response'] != '' for r in rows),
            'message_choice_kept_punishment': choice['response'] == S2BP_KEEP,
            'assumed_text': ['round-2 instructions: the Study 2b round-2 page without a third-party message (the '
                             'materials say the punishers saw the same round-2 instructions as the other players)'],
            'omissions': list(S2BP_OMISSIONS),
            'payoff_feedback_between_rounds': 'documented_absent',
            'data_redistribution_permission': 'confirmed'}


S2BP_SENTENCES = dict(SENTENCES, message_choice=lambda r: f"You choose: {mark(r['response'])}")
S2BP_STUDY = shared.Study(headings=HEADINGS, experiment=S2BP_EXPERIMENT, sentences=S2BP_SENTENCES,
                          question_sep=dict(QUESTION_SEP, message_choice='\n\n'),
                          preamble=S2BP_preamble, before=S2BP_before, validate=S2BP_validate, fields=S2BP_fields,
                          metadata=S2BP_metadata)


def S2BP_build_records():
    return shared.build(HERE / 'processed_data/exp6.csv', lambda rows: S2BP_STUDY)


def generate():
    records = (build_records() + S3_build_records() + S1_build_records() + S2A_build_records() + S4_build_records()
               + S2BP_build_records())
    # The materials and the survey were in English, the only language participants saw.
    for record in records:
        record['metadata']['language'] = 'en'
    return shared.write_zip(HERE, records)


if __name__ == '__main__':
    records = generate()
    print(f'Generated {len(records)} participant records; training and publication remain disabled.')
