"""Dorrough, Glöckner, Hellmann & Ebert (2015): the study-specific part of the prompts (wording, response sentence,
feedback screen, field names). The shared rules and the record format are in scripts/render_prompts.py.
Standard library only; never trains a model.

Participants saw German instructions and German screens, so the text is German. The instructions are verbatim from
original_data/instructions_part1_de.docx; the screens are verbatim from the experiment program
(original_data/ErfurtExperiment.boxs, HTML tags removed). preprocess_data.py checks every paragraph against both.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import item, mark, parts, questionnaire_text

# ---- Instructions (handed out on paper before the experiment; part 1). Paragraph order as in the document.
INSTRUCTIONS = [
    'Instruktionen',
    'Vielen Dank, dass Sie an unseren Entscheidungsexperimenten teilnehmen. Bitte lesen Sie sich die Beschreibung des '
    'Experimentes sorgfältig und gründlich durch. Für die gesamte Dauer des Experimentes ist es sehr wichtig, dass Sie '
    'nicht mit den anderen Experimentsteilnehmern kommunizieren. Wir bitten Sie daher, nicht miteinander zu sprechen.',
    'Wenn Sie etwas nicht verstehen sollten, schauen Sie bitte noch einmal in Ihre Instruktionen. Falls Sie dann noch '
    'Fragen haben, geben Sie uns bitte ein Handzeichen. Wir werden dann zu Ihnen kommen und Ihre Fragen persönlich '
    'beantworten.',
    'In diesem Experiment können Sie Geld verdienen. Ihr individueller Verdienst aus dem Experiment hängt von Ihren und '
    'von den Entscheidungen anderer Experimentsteilnehmer ab. Die individuelle Auszahlung Ihrer aggregierten Verdienste '
    'erhalten Sie direkt im Anschluss an das Experiment.',
    'Während des Experimentes treten Sie mit Ihnen zufällig zugeordneten, anderen Teilnehmern in eine Interaktion. Die '
    'Ihnen zufällig zugeordneten Teilnehmer treffen ihre Entscheidungen zum gleichen Zeitpunkt wie Sie. Dieses '
    'Experiment wird zeitgleich in zwei Experimentallaboren durchgeführt.',
    'Das Experiment besteht aus zwei Teilen. Hiermit erhalten Sie zunächst die Instruktion für den ersten Teil, der aus '
    'zehn Runden besteht.',
    'Sie treten während dieser zehn Runden entweder mit Personen, die ebenfalls hier im Experimentallabor sitzen und an '
    'Ihrer Universität studieren in eine Interaktion oder mit Personen, die in einem anderen Experimentallabor sitzen '
    'und an einer anderen Universität studieren. Alle Interaktionspartner, die nicht hier im Experimentallabor sitzen, '
    'sitzen gemeinsam zeitgleich in einem anderen Experimentallabor.',
    'Sie spielen in jeder der zehn Runden mit einem anderen Spieler, Sie werden niemals mehrfach auf dieselbe Person '
    'treffen.',
    'Die wechselnden Spieler sind alle entweder Personen, die ebenfalls hier im Experimentallabor sitzen und an Ihrer '
    'Universität studieren oder Person, die in einem anderen Experimentallabor sitzen und an einer anderen Universität '
    'studieren.',
    'Sie erhalten vor Beginn der zehn Runden eine Information darüber, ob sie mit Mitspielern in Interaktion treten, '
    'die hier im Experimentallabor sitzen und an Ihrer Universität studieren oder in einem anderen Experimentallabor '
    'sitzen und an einer anderen Universität studieren. Ihnen wird jedoch nicht mitgeteilt, wer diese anderen Personen '
    'sind, weder während des Experimentes noch zu irgendeinem Zeitpunkt nach dem Experiment. Die mit Ihnen '
    'interagierenden Personen erhalten genau die gleiche Information wie Sie. Das heißt, diese wissen ebenfalls, ob sie '
    'sich mit Ihnen in einem Labor befinden (und somit an Ihrer Universität studieren) oder nicht.',
    'Aufbau einer Runde',
    'Zu Beginn des Experiments wird nach einem Zufallsmechanismus entschieden, ob sie mit Mitspielern in Interaktion '
    'treten, die hier im Experimentallabor sitzen und an Ihrer Universität studieren oder in einem anderen '
    'Experimentallabor sitzen und an einer anderen Universität studieren. Die Information, ob Sie mit der Gruppe der '
    'anwesenden Personen oder der Gruppe der anderen Personen in Interaktion treten, wird Ihnen vor der ersten '
    'Entscheidung am Bildschirm gegeben.',
    'In jeder der 10 Runden wird Ihnen zufällig ein neuer Mitspieler der gleichen Gruppe zugeordnet.',
    'Sie selbst (Spieler A) und der Ihnen zugeordnete Spieler B müssen simultan eine gleich strukturierte Entscheidung '
    'treffen.',
    'Jeder Spieler erhält in jeder Runde eine Anfangsausstattung in Höhe von 10 Talern (1 Taler = 0.05€).',
    'Nun haben Sie die Möglichkeit, einen beliebigen Teil dieser Anfangsausstattung an Spieler B zu transferieren. '
    'Dabei können Sie nur ganzzahlige Beträge transferieren, d.h. Sie können nur eine Zahl aus der Menge [0, 1, 2, 3, '
    '4, 5, 6, 7, 8, 9, 10] wählen.',
    'Der von Ihnen an Spieler B transferierte Betrag wird verdoppelt, d.h. Spieler B erhält das Doppelte des von Ihnen '
    'transferierten Betrages.',
    'Der Ihnen zufällig zugeordnete Spieler B hat exakt die gleichen Entscheidungsmöglichkeiten. Auch er hat die '
    'Möglichkeit, Ihnen einen beliebigen Betrag zu transferieren. Beide Spieler treffen ihre Entscheidung gleichzeitig.',
    'In jeder Runde werden sie gebeten einzuschätzen, wie viele seiner Taler (0-10) Spieler B an Sie transferieren '
    'wird.',
    'Anschließend geben Sie an, wie viele Taler (0-10) Sie an Ihren Mitspieler transferieren möchten.',
    'Am Ende jeder Runde werden sie über Ihren Runden-Gewinn informiert.',
    'Ihre Auszahlung bestimmt sich wie folgt:',
    'Ihre Anfangsausstattung',
    '- dem von Ihnen an Spieler B transferierten Betrag',
    '+ dem Ihnen von Spieler B transferierten und verdoppelten Betrag',
    '= Ihre individuelle Auszahlung',
]

# ---- Screens from the experiment program (HTML tags removed; <br> becomes a space).
ANNOUNCE = {
    '1': 'Sie interagieren in den folgenden zehn Runden mit Personen, die ebenfalls hier im Experimentallabor sitzen '
         'und an Ihrer Universität studieren',
    '0': 'Sie interagieren in den folgenden zehn Runden mit Personen, die in einem anderen Experimentallabor sitzen und '
         'an einer anderen Universität studieren',
}
PART2 = ['Warten Sie nun auf die Instruktionen der Versuchsleiter',
         '2. Teil des Experiments',
         'Sie treten im zweiten Teil erneut über zehn Runden mit wechselnden Mitspielern in Interaktion, die alle '
         'entweder hier im Experimentallabor sitzen und an Ihrer Universität studieren oder in einem anderen '
         'Experimentallabor sitzen und an einer anderen Universität studieren. Es gelten genau die Selben Regeln wie im '
         'ersten Teil.']
# Rule 5 (as printed): the "wait for the experimenters" line is left out, Part 1 is labelled "Teil 1", each round
# starts with its number, and the program's typos and missing full stops are corrected.
PART1_LABEL = 'Teil 1'
ROUND_LABEL = 'Runde {}'


def shown_screen(text):
    """A program screen as printed: full stop added, typos corrected."""
    text = text.replace('die Selben Regeln', 'dieselben Regeln')
    return text if text.endswith(('.', ':', '?')) else text + '.'


PART2_LABEL = 'Teil 2'   # on screen: "2. Teil des Experiments"; shortened like PART1_LABEL
PART2_SHOWN = [shown_screen(p) if not p.startswith('2. Teil') else PART2_LABEL for p in PART2 if not p.startswith('Warten')]
# The expectation's entry label is in the first person ("Ich glaube, dass Spieler B folgenden Betrag an mich
# transferiert:"); the text uses the second person (rule 5).
EXPECTATION_LABEL = 'Ich glaube, dass Spieler B folgenden Betrag an mich transferiert:'
EXPECTATION = 'Sie glauben, dass Spieler B folgenden Betrag an Sie transferiert:'
EXPECTATION_OPTIONS = 'whole number from 0 to 10 (Taler)'
DECISION = 'Bitte geben Sie nun ein wie viele von Ihren 10 zur Verfügung stehenden Talern Sie dem anderen Spieler ' \
           'abgeben möchten:'
DECISION_OPTIONS = 'whole number from 0 to 10 (Taler)'
RESULT_LINES = ['Ergebnisse',   # the screen said "Ergebnisse der Runde <n>"; the round is already named above
                'Sie haben {own} abgegeben. Das entspricht einem Betrag von {own2}',
                'Spieler B hat {other} abgegeben. Das entspricht einem Betrag von {other2}',
                'Ihr Taler-Einkommen aus dieser Runde: {income}']
SCREENS = list(ANNOUNCE.values()) + PART2 + [EXPECTATION_LABEL, DECISION] + ['Ergebnisse der Runde'] + [line.split(' {')[0] for line in RESULT_LINES[1:]]

# ---- Closeness questionnaire (paper, seven overlapping-circle pictures), three times: before the experiment,
# after part 1 and at the end. The Bonn version names Universität Bonn; the Erfurt version is not shared, so the
# lab name follows the participant's lab.
CLOSENESS_QUESTION = ('Bitte wählen Sie von den 7 Bildern das Bild aus, welches Ihrer Meinung nach die Nähe der beiden '
                      'Personengruppen bzw. Personen am besten beschreibt!')
CLOSENESS_OPTIONS = 'pictures 1 to 7 (overlapping circles; images not available)'
WE = 'Wir in diesem Experimentallabor, Studierende der Universität {uni}'
THEM = 'Personen in dem anderen Experimentallabor, Studierende einer anderen Universität'
SELF = 'Ich selbst'
# (column suffix, first group, second group)
CLOSENESS_ITEMS = [('we_them', WE, THEM), ('i_we', SELF, WE), ('i_them', SELF, THEM)]
CLOSENESS_STAGES = {'closeness_before': 1, 'closeness_between': 2, 'closeness_end': 3}


def closeness_question(first, second, uni):
    return f'{CLOSENESS_QUESTION} - {first.format(uni=uni)} / {second.format(uni=uni)}'


HERE = Path(__file__).resolve().parent
EXPERIMENTS = {'exp1.csv': 'dorrough2015_repeated_pd_exp1', 'exp2.csv': 'dorrough2015_repeated_pd_exp2'}
FIELDS = standard_fields(['participant_id', 'participant_type', 'session_id', 'treatment', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'feedback'])
GAME_STAGES = ('transfer',)
CHECK_STAGES = ('expectation',)
QUESTIONNAIRE_STAGES = tuple(CLOSENESS_STAGES)
RESULT_STAGES = ('result',)
GAMES = 20


def in_prompt_text(row):
    """True for game responses (the 20 transfers), which are ordered and marked; False for every other row."""
    phase = row['stage']
    if phase in GAME_STAGES:
        return True
    if phase in CHECK_STAGES or phase in QUESTIONNAIRE_STAGES or phase in RESULT_STAGES:
        return False
    raise ValueError(f'Unmapped stage {phase}')


def university(row):
    return row['participant_type'].split('=', 1)[1]


def expectations_by_game(rows):
    return {int(r['game']): r for r in rows if r['stage'] in CHECK_STAGES}


def expectation_screen(row):
    """The expectation asked before each transfer, with the participant's answer, marked as a guess."""
    return f'{EXPECTATION} {shared.guess(row)} Taler.'


def feedback_text(row, expected):
    """The round-results screen, with the values the participant saw, then the next round's expectation."""
    labelled = parts(row['feedback'])
    partner = next(k for k in labelled if k.startswith('partner_'))
    game = int(partner.split('_')[1])
    own, other, income = int(labelled['item_1']), int(labelled[partner]), int(labelled['item_2'])
    values = dict(round=game, own=own, own2=2 * own, other=other, other2=2 * other, income=income)
    screen = '\n'.join(line.format(**values) + ('' if k == 0 else ' Taler.') for k, line in enumerate(RESULT_LINES))
    if game == 10 and row['stage'] == 'transfer':
        # The part-2 screens follow the results of round 10. The shared renderer prints screens from before()
        # ahead of the feedback, so they are attached here to keep the order the participant saw.
        screen = '\n\n'.join([screen] + PART2_SHOWN + [shown_screen(ANNOUNCE[ingroup(row)])])
    if row['stage'] == 'transfer':
        # The next round starts with its number; its expectation is asked before the transfer.
        screen += '\n\n' + ROUND_LABEL.format(game + 1) + '\n\n' + expectation_screen(expected[game + 1])
    return screen


def preamble(rows):
    return list(INSTRUCTIONS)


def constructed(rows):
    return [(f'Sie studieren an der Universität {university(rows[0])}.',
             'Participants sat in the laboratory of their own university (Bonn or Erfurt); the instructions refer to '
             '"Ihre Universität" without naming it.')]


def before(event, previous, rows):
    game = int(event['game'])
    if game == 1:
        return [PART1_LABEL, shown_screen(ANNOUNCE[ingroup(event)]), ROUND_LABEL.format(1),
                expectation_screen(expectations_by_game(rows)[1])]
    return []   # part 2 (game 11) is announced after the round-10 results: see feedback_text


def ingroup(row):
    """'1' when the partner studies at the participant's university, else '0'."""
    return '1' if row['partner_type'] == row['participant_type'] else '0'


SENTENCES = {'transfer': lambda r: f"Sie geben {mark(r['response'])} Taler ab."}


def validate(rows):
    for f in ('participant_type', 'session_id', 'treatment'):
        if len({r[f] for r in rows}) != 1:
            raise ValueError(f'{f} must be constant within a participant')
    game = [r for r in rows if r['stage'] in GAME_STAGES]
    if [int(r['game']) for r in game] != list(range(1, GAMES + 1)):
        raise ValueError('Twenty transfers in round order required')
    first = rows[0]['treatment'] == 'ingroup_first'
    for r in game:
        same = ingroup(r) == '1'
        if same != (first == (int(r['game']) <= 10)):
            raise ValueError('Partner group must follow the block order')
        if not r['response'].isdigit() or not 0 <= int(r['response']) <= 10:
            raise ValueError('Transfer must be 0-10 Taler')


def fields(rows):
    closeness = {stage: {} for stage in CLOSENESS_STAGES}
    for r in rows:
        if r['stage'] in CLOSENESS_STAGES:
            closeness[r['stage']][r['question_id'][:-1]] = item(
                r, int(r['response']) if r['response'] else None)
    return {'expectations': [dict(item(r, int(r['response'])), game=int(r['game']))
                             for r in rows if r['stage'] == 'expectation'],
            **closeness,
            'questionnaire_text': questionnaire_text(
                [(r['question'], r['response_set'], r['response']) for r in rows if r['stage'] in CLOSENESS_STAGES],
                heading=None)}


OMISSIONS = [
    'participant code entry at the start of the program (identifier)',
    'written comprehension questions on the instruction sheet (answers not recorded)',
    'on-screen check of the announced partner group and its reminder (answers not recorded)',
    'Skype conference of about 2 minutes between the laboratories before the game',
    'closeness questionnaire (paper): in fields, not text',
    'screens in the shared program that are not reflected in the data (see README): a second-order belief each '
    'round, beliefs about ingroup and outgroup players before each part, a reminder line before each decision and '
    'the final total-earnings screen',
]


def metadata(rows):
    exp2 = rows[0]['participant_id'].startswith('RPD2')
    notes = list(OMISSIONS)
    if exp2:
        notes.append('Experiment 2 instructions named the partner\'s city and university; that version is not shared, '
                     'so the text uses the Experiment 1 instructions')
    return {'session_designation': 'full session',
            'text_contents': 'instructions (part 1), part announcements, 20 rounds with the expectation (marked as a guess), the transfer '
                             'and the round results',
            'language': 'de',
            'incentive_type': 'real', 'economic_choices': GAMES,
            'supervised_targets': 'game responses (the 20 transfers) and the 20 expectations (guesses)', 'omissions': notes,
            'worded_by_us': [f'"{PART1_LABEL}" before part 1 and "Runde <n>" at the start of each round',
                             f'"{PART2_LABEL}" for the heading "2. Teil des Experiments"',
                             '"Ergebnisse" for the results heading "Ergebnisse der Runde <n>", because each round already starts with its number',
                             f'the expectation in the second person: "{EXPECTATION} <<...>> Taler." (on screen: '
                             f'"{EXPECTATION_LABEL}")',
                             'full stops and "Taler" added to the program screens; "die Selben Regeln" -> "dieselben '
                             'Regeln"; a comma in "Bitte geben Sie nun ein, wie viele ..."'],
            'omissions_navigation': ['"Warten Sie nun auf die Instruktionen der Versuchsleiter" before part 2'],
            'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}


def study(experiment, rows):
    expected = expectations_by_game(rows)
    return shared.Study(experiment=experiment, sentences=SENTENCES, preamble=preamble, before=before,
                        constructed=constructed, feedback_text=lambda row: feedback_text(row, expected),
                        question=lambda r: r['question'].replace('Sie nun ein wie viele', 'Sie nun ein, wie viele'),
                        question_sep={'transfer': '\n\n'}, shown_stages=CHECK_STAGES,
                        validate=validate, fields=fields, metadata=metadata,
                        private_values=lambda rows: [rows[0]['session_id'], rows[0]['treatment']])


def build_records():
    records = []
    for filename, experiment in EXPERIMENTS.items():
        records += shared.build(HERE / 'processed_data' / filename, lambda rows: study(experiment, rows))
    return records


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    print(f'Generated {len(generate())} records; training and publication remain disabled.')
