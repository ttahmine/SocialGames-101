"""Dorrough & Glöckner: the ten-country study of gender and cooperation (OSF xjh7z): the study-specific part of the
prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never
trains a model.

Participants answered an online survey (Unipark) in two parts about a week apart, in their own language (ten
versions: English, Swedish, Spanish for Spain, Chile, Mexico and Colombia, Japanese, Chinese, Russian, Indonesian).
The text uses the wording of the participant's own language version, read from original_data/unipark/*.gpx
(gender_survey.py). Only the "(you / the other person)" note on the SVO options is worded by us (listed in metadata).
"""
from pathlib import Path
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import item, mark, parts, questionnaire_text
from gender_survey import LANGUAGE, NATIONS, survey

HERE = Path(__file__).resolve().parent
EXPERIMENTS = {'exp1.csv': 'dorrough2021_gender_games_part1', 'exp2.csv': 'dorrough2021_gender_games_part2'}
COMMON = ['participant_id', 'participant_type', 'session_status', 'duration', 'treatment', 'game', 'stage',
          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response', 'age', 'gender',
          'country_of_residence']
FIELDS1 = standard_fields(COMMON)
FIELDS2 = standard_fields(COMMON + ['role'])
SHOWN_STAGES = ('expectation',)
# The SVO options are printed as "85-59" next to a picture of the two amounts; the order is ours to state.
SVO_NOTE = {'en': '(you / the other person)', 'sv': '(du / den andra personen)', 'es': '(usted / la otra persona)',
            'ja': '（あなた / 相手）', 'zh': '（您 / 另一个人）', 'ru': '(Вы / другой человек)',
            'id': '(Anda / orang lain)'}
# Instruction pages shown before the first decision of each kind (part 2), in survey order.
PD_INSTRUCTIONS = ['2573145', '2570410', '2736003', '2736004', '2736005', '2736006', '2736007', '2736008',
                   '2736009', '2736010']
ROLE_INSTRUCTIONS = {
    'C': ['2701791', '2736328', '2736329', '2736330', '2736331', '2736332', '2736333', '2736334', '2736335',
          '2736336', '2736337', '2736338', '2716271'],
    'E_male': ['2736457', '2701800', '2736426', '2736408', '2736415', '2736416', '2736417', '2736418', '2736419',
               '2736420', '2736421', '2736422', '2736424'],
    'E_female': ['2736458', '2736427', '2736428', '2736431', '2736432', '2736434', '2736435', '2736436', '2736437',
                 '2736438', '2736439', '2736440', '2736442'],
}
SVO_INSTRUCTIONS = ['2573144', '2661441']


def nation(rows):
    return next(k for k, v in NATIONS.items() if rows[0]['participant_type'] == f'type_1={v}')


def pages_text(part, ids, lang):
    """Instruction pages in order. Several pages reveal a list step by step: each starts with the same line as the
    next page (e.g. "Person E will have 3 possibilities.") and the next page repeats it with one more option. Only
    the last, fullest page of such a run is kept (listed in metadata as shortened text)."""
    texts = [survey(part).pages[p].text(lang) for p in ids]
    keep = []
    for i, t in enumerate(texts):
        nxt = texts[i + 1] if i + 1 < len(texts) else None
        if t and nxt and t[0].split('\n')[0] == nxt[0].split('\n')[0] and len('\n'.join(nxt)) > len('\n'.join(t)):
            continue
        keep += t
    return keep


# The SVO page's 'Please click "continue" to start with this task.' in each language: page navigation, left out
# of the text (listed in omissions).
NAVIGATION = {'Please click "continue" to start with this task.', 'Klicka på ”Fortsätt” för att börja med uppgiften.',
              'Haga clic en "Continuar" para iniciar esta tarea.', '「続ける」 をクリックしタスクを始めてください。',
              '请点击“继续”开始此任务。', 'Нажмите "Продолжить", чтобы начать это задание.',
              'Silakan klik "lanjutkan" untuk memulai tugas ini.'}


def preamble1(rows):
    text = pages_text(1, SVO_INSTRUCTIONS, nation(rows))
    assert sum(t in NAVIGATION for t in text) == 1
    return [t for t in text if t not in NAVIGATION]


def question1(row):
    lang = LANGUAGE[nation([row])]
    number = row['question_id'][3:]
    if number == '1':
        heading = row['question'].split('\n\n')[0]
        return f"{heading} {SVO_NOTE[lang]}\n\n{number}. {row['response_set']}"
    return f"{number}. {row['response_set']}"


# Rule 5: every answer is a second-person sentence. The survey shows bare entry fields, so the text writes
# "Your answer: <<...>>." in the participant's language (no unit, so no plural forms to agree with).
YOUR_ANSWER = {'en': 'Your answer: {}.', 'sv': 'Ditt svar: {}.', 'es': 'Su respuesta: {}.', 'ja': 'あなたの回答: {}。',
               'zh': '您的回答: {}。', 'ru': 'Ваш ответ: {}.', 'id': 'Jawaban Anda: {}.'}


def your_answer(row, value):
    return YOUR_ANSWER[LANGUAGE[nation([row])]].format(value)


def preamble2(rows):
    return pages_text(2, PD_INSTRUCTIONS, nation(rows))


def before2(event, previous, rows):
    if event['stage'] in ('allocation', 'third_party') and previous['stage'] == 'pd':
        role = event['role'] if event['role'] == 'C' else f"E_{rows[0]['gender']}"
        return pages_text(2, ROLE_INSTRUCTIONS[role], nation(rows))
    if event['stage'] == 'third_party' and previous['game'] == event['game']:
        return []
    return []


def after2(event, rows):
    if event['stage'] != 'pd':
        return []
    (e,) = [r for r in rows if r['stage'] == 'expectation' and r['game'] == event['game']]
    return [f"{e['question']} {your_answer(e, shared.guess(e))}"]


def question2(row):
    if row['stage'] == 'third_party':
        return row['question']
    return row['question']


def allocation_sentence(row):
    """Role C: the chosen option as printed ('50 Talers', '50ターレル'), the amount marked."""
    (label,) = [o for o in row['response_set'].split(' | ') if re.search(r'\d+', o).group(0) == row['response']]
    return label.replace(row['response'], mark(row['response']), 1) if label.startswith(row['response']) \
        else label.replace(row['response'], ' ' + mark(row['response']), 1)


# The survey's entry label for the kept amount is in the first person in three languages ("keep for myself"). The
# text uses the second-person wording of the same option from the instructions page just before the decision
# ("... between three different options (keep for yourself, ...)"); checked by check_keep_labels().
KEEP_LABELS = {'keep for myself': 'keep for yourself', 'Conservarlos para mí.': 'Guardarlos para usted.',
               'simpan untuk saya sendiri': 'menyimpan untuk diri Anda sendiri'}
KEEP_SOURCE = {'keep for yourself': 'between three different options (keep for yourself, transfer as compensation',
               'Guardarlos para usted.': 'entre tres diferentes opciones (guardarlos para usted, transferirlos',
               'menyimpan untuk diri Anda sendiri': 'antara ketiga pilihan berbeda (menyimpan untuk diri Anda sendiri, '}


def check_keep_labels():
    """Each replacement label is the instructions' own wording of the option, in that language."""
    found = set()
    for n in NATIONS:
        text = ' '.join(pages_text(2, ROLE_INSTRUCTIONS['E_female'], n) + pages_text(2, ROLE_INSTRUCTIONS['E_male'], n))
        found |= {label for label, phrase in KEEP_SOURCE.items() if phrase in text}
    assert found == set(KEEP_SOURCE), found


def third_party_sentence(row):
    labels = dict(p.split(': ', 1) for p in row['response_set'].rsplit(' (0-50', 1)[0].split('; '))
    labels['item_1'] = KEEP_LABELS.get(labels['item_1'], labels['item_1'])
    return '; '.join(f'{labels[part]}: {mark(value)}' for part, value in parts(row['response']).items()) + '.'


def validate1(rows):
    game = [r for r in rows if r['response_order'] != '']
    if [r['stage'] for r in game] != ['svo'] * 6:
        raise ValueError('Six SVO items')


def validate2(rows):
    game = [r for r in rows if r['response_order'] != '']
    stages = [r['stage'] for r in game]
    if stages[:2] != ['pd', 'pd'] or set(stages[2:]) - {'allocation', 'third_party'}:
        raise ValueError('Two PD decisions, then the role decisions')


def fields1(rows):
    risk = [item(r) for r in rows if r['stage'] == 'risk']
    other = [r for r in rows if r['stage'] == 'questionnaire']
    return {'risk_lotteries': risk, 'questionnaire': [dict(item(r), partner=r['partner_type'][7:] or None)
                                                       for r in other],
            'questionnaire_text': questionnaire_text(
                [(r['question'], r['response_set'], r['response']) for r in rows if r['stage'] in ('risk', 'questionnaire')],
                heading=None)}


def fields2(rows):
    def pick(stage):
        return [r for r in rows if r['stage'] == stage]
    return {'expectations': [dict(item(r, int(r['response'])), partner=r['partner_type'][7:]) for r in pick('expectation')],
            'comprehension': [item(r) for r in pick('comprehension')],
            'questionnaire': [dict(item(r), partner=r['partner_type'][7:] or None) for r in pick('questionnaire')],
            'questionnaire_text': questionnaire_text(
                # The general risk question's wording is not in the survey export: its answer is only in "questionnaire".
                [(r['question'], r['response_set'], r['response']) for r in rows
                 if r['stage'] in ('comprehension', 'questionnaire') and r['question_id'] != 'general_risk'],
                heading=None)}


OMISSIONS1 = [
    'consent, the participant code and demographic questions (demographics are in the background fields)',
    'the welcome page',
    'the risk lotteries (10 choices between two lotteries; field "risk_lotteries") and the ratings of men and '
    'women, attitude questions and general trust (field "questionnaire"): these blocks were shown before or after '
    'the SVO in random order (treatment factor_1 gives the order of the three blocks)',
    'the example picture on the SVO page (described in its text) and the slider layout of the SVO items',
    'the SVO page\'s "Please click \"continue\" to start with this task." (page navigation)',
]
OMISSIONS2 = [
    'consent, the participant code and demographic questions (in the background fields)',
    'the five comprehension questions on the prisoner\'s dilemma and the two on the third-party game (field '
    '"comprehension"; everyone in the data answered them correctly, a wrong answer stopped the survey)',
    'the question on how much the participant deserved from each partner (field "questionnaire") and the '
    'questionnaires between the prisoner\'s dilemma and the third-party game (gender identity, occupations, '
    'personality, prosocialness, workplace scenarios) and after it (social status, attention check, general risk): '
    'not in the text; general risk is in "questionnaire", the rest is in the raw data only',
    'the closing "Thank you! You have now finished the decision-making tasks!" page',
]


def metadata1(rows):
    return {'session_designation': 'part 1 of 2 (part 2 about one week later: experiment '
                                    'dorrough2021_gender_games_part2, same participant_id)',
            'text_contents': 'bonus rules, SVO instructions and six SVO slider items',
            'language': LANGUAGE[nation(rows)], 'incentive_type': 'real', 'economic_choices': 6,
            'supervised_targets': 'six SVO choices', 'omissions': list(OMISSIONS1),
            'worded_by_us': ['the "(you / the other person)" note after the SVO heading',
                             'the answer sentence "Your answer: <<...>>." in the participant\'s language'],
            'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}


def metadata2(rows):
    role = rows[0]['treatment'].split('=')[-1] if rows[0]['treatment'] else ''
    out = {'session_designation': 'part 2 of 2 (part 1 a week earlier: experiment dorrough2021_gender_games_part1, '
                                  'same participant_id)',
           'text_contents': 'bonus rules, prisoner\'s dilemma instructions, decisions and expectations (marked as guesses) with a female '
                            'and a male partner (in the order shown), then the instructions and decisions of the '
                            'participant\'s role in the third-party game',
           'language': LANGUAGE[nation(rows)], 'incentive_type': 'real',
           'economic_choices': sum(1 for r in rows if r['response_order'] != ''),
           'supervised_targets': 'prisoner\'s dilemma transfers and expected transfers (guesses); role C: the transfer to Person D; role E: the '
                                 'division of 50 Talers (keep / compensate / punish) for an unfair and a fair Person C',
           'omissions': list(OMISSIONS2),
           'shortened_text': ['instruction pages that reveal a list step by step: only the last, fullest page of '
                              'each run is printed'],
           'worded_by_us': ['the answer sentence "Your answer: <<...>>." after each transfer and expectation question, '
                            'in the participant\'s language',
                            'the third-party answer sentence (the survey\'s own labels for the three entries, each '
                            'followed by the amount; where the label for the kept amount is in the first person, '
                            'as in "keep for myself", the instructions\' second-person wording of that option is used)'],
           'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}
    if role == 'role_D':
        out['role_note'] = ('role D (passive receiver in the third-party game) makes no decision there, so the text '
                            'ends after the prisoner\'s dilemma')
    return out


def study(experiment, rows):
    if experiment.endswith('part1'):
        return shared.Study(experiment=experiment, preamble=preamble1, sentences={'svo': lambda r: your_answer(r, mark(r['response']))},
                            question=question1, question_sep={'svo': ' '}, validate=validate1, fields=fields1,
                            metadata=metadata1)
    return shared.Study(experiment=experiment, preamble=preamble2, before=before2, after=after2,
                        sentences={'pd': lambda r: your_answer(r, mark(r['response'])), 'allocation': allocation_sentence,
                                   'third_party': third_party_sentence},
                        question=question2, question_sep={'pd': ' ', 'allocation': ' ', 'third_party': '\n\n'},
                        validate=validate2, fields=fields2, metadata=metadata2, shown_stages=SHOWN_STAGES)


def build_records():
    check_keep_labels()
    records = []
    for filename, experiment in EXPERIMENTS.items():
        records += shared.build(HERE / 'processed_data' / filename, lambda rows, e=experiment: study(e, rows))
    return records


def generate():
    return shared.write_zip(HERE, build_records())
