"""Dorrough, Glöckner & Lee (2017), race for power: the study-specific part of the prompts (instructions, screens,
response sentences, field names). The shared rules and the record format are in scripts/render_prompts.py.
Standard library only; never trains a model.

Participants read German paper instructions and played on BoXS screens, so the text is German. The instructions are
verbatim from the authors' instruction documents (original_data/exp*/materials; the .doc files are read through the
LibreOffice .docx conversions next to them). The BoXS programs are not shared, so the screens of each round are worded
by us from what the instructions say the screens show; metadata lists them under worded_by_us.
"""
import html
from pathlib import Path
import re
import sys
import zipfile
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import mark, parts

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
EXPERIMENTS = {'exp1.csv': 'dorrough2017_race_for_power_exp1', 'exp2.csv': 'dorrough2017_race_for_power_exp2',
               'exp3.csv': 'dorrough2017_race_for_power_exp3'}
FIELDS = standard_fields(['participant_id', 'session_id', 'treatment', 'role', 'game', 'stage', 'round',
                          'response_order', 'group_id', 'question_id', 'question', 'response_set', 'response',
                          'feedback', 'age', 'gender'])
ROUNDS = 10
ENDOWMENT = 20

# (experiment, treatment) -> (instruction document, unequal punishment power, positions shown)
TREATMENTS = {
    ('exp1', 'unequal_unstable'): ('materials/converted/Instructions_Unequal, unstable.docx', True, True),
    ('exp2', 'equal_no_rank'): ('materials/Instructions equal, no rank info.docx', False, False),
    ('exp2', 'equal_rank'): ('materials/Instructions equal, rank info.docx', False, True),
    ('exp2', 'unequal_stable'): ('materials/converted/Instructions unequal, stable.docx', True, True),
    ('exp2', 'unequal_unstable'): ('materials/converted/Instructions unequal, unstable.docx', True, True),
    ('exp3', 'unequal_stable_earnings'): ('materials/converted/Instructions unequal, stable.docx', True, True),
    ('exp3', 'unequal_unstable_earnings'): ('materials/converted/Instructions unequal, unstable.docx', True, True),
    ('exp3', 'unequal_stable_social'): ('materials/converted/Instructions unequal, stable (social).docx', True, True),
    ('exp3', 'unequal_unstable_social'): ('materials/converted/Instructions unequal, unstable (social).docx', True,
                                          True),
}
PREFIX = {'R4P1': 'exp1', 'R4P2': 'exp2', 'R4P3': 'exp3'}
INSTRUCTIONS_END = 'Kontrollfragebogen'   # the written comprehension questions follow; their answers are not recorded


def docx_paragraphs(path):
    """Paragraph texts of a .docx: runs joined, Symbol-font multiplication signs as ×, tabs as spaces."""
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
    out = []
    for p in re.findall(r'<w:p[ >].*?</w:p>', xml, flags=re.S):
        text = ''
        for m in re.finditer(r'<w:t(?: [^>]*)?>(.*?)</w:t>|<w:sym [^>]*w:char="(?:f0b4|F0B4)"/>|<w:tab/>', p,
                             flags=re.S):
            text += html.unescape(m.group(1)) if m.group(1) is not None else ('×' if 'sym' in m.group(0) else ' ')
        text = ' '.join(text.split())
        if text:
            out.append(text)
    return out


def condition(row):
    return PREFIX[row['participant_id'].split('_')[0]], row['treatment']


def instructions(row):
    experiment = condition(row)[0]
    paragraphs = docx_paragraphs(ORIGINAL / experiment / TREATMENTS[condition(row)][0])
    return paragraphs[:paragraphs.index(INSTRUCTIONS_END)]


# ---- Screens of each round (worded by us; the BoXS programs are not shared). German, as the experiment.
ROUND_HEADER = 'Runde {round}'
CONTRIBUTION_QUESTION = 'Ihre Ausstattung beträgt 20 Taler. Wie viele Taler tragen Sie zum Projekt bei?'
CONTRIBUTION_OPTIONS = 'whole number from 0 to 20 (Taler)'
PUNISHMENT_QUESTION = 'Wie viele Abzugspunkte vergeben Sie an Spieler 1, Spieler 2 und Spieler 3?'
# Printed in full every round with that round's limit (the player type, and so the limit, can change).
PUNISHMENT_SHOWN = (PUNISHMENT_QUESTION + ' Sie können jedem Spieler 0 bis {most} Punkte geben. Jeder Punkt kostet '
                    'Sie 1 Taler und verringert das Einkommen des Spielers um {effect} Taler.')
PUNISHMENT_OPTIONS = '0 to {most} points for each of the 3 other players'
STAGE1_RESULT = ('Ergebnis der 1. Stufe: Die Gesamtsumme der Beiträge Ihrer Gruppe beträgt {total} Taler. Sie haben '
                 '{own} Taler beigetragen und {kept} Taler behalten. Ihr Talereinkommen aus der 1. Stufe: {income} '
                 'Taler.')
STAGE2_SELF = {(True, True): '2. Stufe: Sie sind Spielertyp {type} und stehen an Position {position}.',
               (False, True): '2. Stufe: Sie stehen an Position {position}.',
               (False, False): '2. Stufe:'}
OTHER_LINE = {True: 'Spieler {k}: Beitrag {contribution} Taler, Position {position}',
              False: 'Spieler {k}: Beitrag {contribution} Taler'}
WORDED_BY_US = [
    'the round header ("Runde 1", ...)',
    f'the contribution question ("{CONTRIBUTION_QUESTION}") and the punishment question ("{PUNISHMENT_QUESTION}")',
    'the sentences after the punishment question that restate the limit, cost and effect of a point for the '
    'participant\'s player type in that round (from the instructions)',
    'the stage-1 result and stage-2 screens: the values the instructions say were shown (group total, own '
    'contribution, kept Taler, stage-1 income; own player type and position, and each other player\'s contribution '
    'and position), in our words',
    'the other players are numbered Spieler 1-3 in a fixed order; the program showed each player\'s identification '
    'number for the round, which changed randomly from round to round and is not recorded',
    'the response sentences',
]


def german(value):
    """12.4 -> '12,4'; 24.0 -> '24'."""
    text = f'{float(value):.2f}'.rstrip('0').rstrip('.')
    return text.replace('.', ',')


def setting(row):
    return TREATMENTS[condition(row)][1:]


def most_points(row):
    unequal, _ = setting(row)
    return 5 if unequal and row['role'] == 'A' else 10


def point_effect(row):
    unequal, _ = setting(row)
    if not unequal:
        return '1,75'
    return '4' if row['role'] == 'A' else '1'


def question(row):
    if row['stage'] == 'contribution':
        return CONTRIBUTION_QUESTION
    return PUNISHMENT_SHOWN.format(effect=point_effect(row), most=most_points(row))


def feedback_text(row):
    """The stage-1 result and the stage-2 screen, shown before the punishment decision."""
    unequal, ranked = setting(row)
    shown = parts(row['feedback'])
    lines = [STAGE1_RESULT.format(total=shown['item_1'], own=shown['item_2'],
                                  kept=ENDOWMENT - int(shown['item_2']), income=german(shown['item_3']))]
    screen = [STAGE2_SELF[(unequal, ranked)].format(type=row['role'], position=shown.get('item_4', ''))]
    for k in (1, 2, 3):
        screen.append(OTHER_LINE[ranked].format(k=k, contribution=shown[f'partner_{k}_item_1'],
                                                position=shown.get(f'partner_{k}_item_2', '')))
    return '\n\n'.join(lines + ['\n'.join(screen)])


def punishment_sentence(row):
    points = parts(row['response'])
    names = [f'Spieler {k} {mark(points[f"partner_{k}"])}' for k in (1, 2, 3)]
    return f'Sie vergeben an {names[0]}, an {names[1]} und an {names[2]} Abzugspunkte.'


SENTENCES = {'contribution': lambda r: f"Sie tragen {mark(r['response'])} Taler zum Projekt bei.",
             'punishment': punishment_sentence}


def preamble(rows):
    return instructions(rows[0])


def before(event, previous, rows):
    if event['stage'] == 'contribution':
        return [ROUND_HEADER.format(round=event['round'])]
    return []


def validate(rows):
    for f in ('session_id', 'treatment', 'group_id'):
        if len({r[f] for r in rows}) != 1:
            raise ValueError(f'{f} must be constant within a participant')
    game = [r for r in rows if r['response_order'] != '']
    if [(int(r['round']), r['stage']) for r in game] != [(t, s) for t in range(1, ROUNDS + 1)
                                                          for s in ('contribution', 'punishment')]:
        raise ValueError('Ten rounds of contribution then punishment required')
    for r in game:
        if r['stage'] == 'contribution' and not 0 <= int(r['response']) <= ENDOWMENT:
            raise ValueError('Contribution must be 0-20')
        if r['stage'] == 'punishment':
            points = [float(v) for v in parts(r['response']).values()]
            if len(points) != 3 or not all(0 <= p <= most_points(r) for p in points):
                raise ValueError(f'Punishment out of range: {r["response"]}')


def fields(rows):
    game = [r for r in rows if r['response_order'] != '']
    return {'group_id': rows[0]['group_id'], 'session_id': rows[0]['session_id'],
            'roles_by_round': [r['role'] or None for r in game if r['stage'] == 'contribution']}


OMISSIONS = [
    'written comprehension questions at the end of the instructions (answers not recorded)',
    'the end-of-round screen: the instructions do not describe it, so nothing is printed between a punishment '
    'decision and the next round (each round\'s stage-2 screen gives the updated positions)',
    'online questionnaire before the lab session (personality scales, SVO, lotteries): age and gender are in fields',
    'final payment and debriefing',
]


def metadata(rows):
    experiment = condition(rows[0])[0]
    notes = list(OMISSIONS)
    if experiment == 'exp1':
        notes.append('Experiment 1 sessions had a second 10-round part with equal punishment power; it is not '
                     'included (the authors analyse part 1 only, and several part-2 groups were restarted after '
                     'program crashes)')
    return {'session_designation': 'part 1 of the session' if experiment == 'exp1' else 'full game',
            'text_contents': 'instructions, then 10 rounds of a public goods game with punishment: the contribution, '
                             'the stage-1 result and stage-2 screen, and the punishment points',
            'language': 'de', 'incentive_type': 'real', 'economic_choices': 2 * ROUNDS,
            'supervised_targets': 'game responses (10 contributions and 10 punishment decisions)',
            'omissions': notes,
            'worded_by_us': WORDED_BY_US,
            'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}


# Rule 5 (structure): "Die N. Stufe" is printed "Stufe N"; each round names its two stages ("Stufe 1" after
# "Runde N", "Stufe 2" before the deduction screen), and the stage-1 result says "Ergebnis:" without the number.
HEADINGS = [(r'Die (\d)\. Stufe', r'Stufe \1'), (r'Runde (\d+)', r'Runde \1\n\nStufe 1'),
            (r'Ergebnis der 1\. Stufe: (.*)', r'Ergebnis: \1'), (r'2\. Stufe: (.+)', r'Stufe 2\n\n\1'),
            (r'2\. Stufe:', 'Stufe 2')]

STUDY_ARGS = dict(headings=HEADINGS, sentences=SENTENCES, preamble=preamble, before=before, question=question,
                  feedback_text=feedback_text, question_sep={'contribution': ' ', 'punishment': '\n\n'},
                  validate=validate, fields=fields, metadata=metadata,
                  private_values=lambda rows: [rows[0]['treatment'], rows[0]['group_id']])


def build_records():
    records = []
    for filename, experiment in EXPERIMENTS.items():
        study = shared.Study(experiment=experiment, **STUDY_ARGS)
        records += shared.build(HERE / 'processed_data' / filename, lambda rows, s=study: s)
    return records


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    print(f'Generated {len(generate())} records; training and publication remain disabled.')
