"""Hilbig, Thielmann, Klein & Henninger: the two faces of cooperation (forgiveness versus retaliation): the
study-specific part of the prompts. The shared rules and the record format are in scripts/render_prompts.py.
Standard library only; never trains a model.

Both studies ran in the lab in German. The game is an uncostly retaliation game: an allocator splits 10 Euro and
gives the other person either 5 Euro (fair) or 2,50 Euro (unfair); the recipient then takes 7,50, 5, 2,50 Euro or
nothing from the allocator's payoff, at no cost to themselves.

Study 1 (exp1): the German z-Tree screens (original_data/study1_ztree_screens_german.pdf, sent by Isabel Thielmann on
2026-12-02). The screenshots show the unfair branch of the recipient's decision screen and of the allocator's
feedback screen; the fair branch is the same screen with the amounts of the fair branch in the Study 2 document.
Study 2 (exp2): the German instructions document (original_data/study2_instructions_german.odt, same date): first
the 15 items of the SVO Slider Measure, then the same game, with one added sentence for the recipient.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'hilbig2016_forgiveness_retaliation'
FIELDS = standard_fields(['participant_id', 'session_status', 'role', 'game', 'stage', 'round', 'response_order',
                          'partner_id', 'question_id', 'question', 'response_set', 'response', 'feedback', 'age',
                          'gender', 'education'])

# The 15 items of the SVO Slider Measure (Murphy, Ackermann & Handgraaf, 2011): nine (you, other) allocations each.
# The end points are those of the measure; the options between them are rounded half up, which reproduces every
# allocation in the data.
SVO_ENDS = [((85, 85), (85, 15)), ((85, 15), (100, 50)), ((50, 100), (85, 85)), ((50, 100), (85, 15)),
            ((100, 50), (50, 100)), ((100, 50), (85, 85)), ((100, 50), (70, 100)), ((90, 100), (100, 90)),
            ((100, 70), (50, 100)), ((90, 100), (100, 70)), ((70, 100), (100, 70)), ((50, 100), (100, 90)),
            ((50, 100), (100, 50)), ((100, 90), (70, 100)), ((90, 100), (100, 50))]


def _half_up(x):
    return int(x + 0.5)


SVO_ITEMS = [[(_half_up(a + (c - a) * k / 8), _half_up(b + (d - b) * k / 8)) for k in range(9)]
             for (a, b), (c, d) in SVO_ENDS]

# ---- Study 2: SVO (study2_instructions_german.odt). The navigation lines ("Bitte drücken Sie die Leertaste, ...")
# are left out (rule 5).
S2_SVO = [
    'Herzlich willkommen zu dieser Studie!',
    'Wir beginnen mit einer Entscheidungssituation, die aus mehreren Durchgängen besteht.',
    'Für jeden Durchgang dieser Entscheidungsaufgabe werden Sie zufällig jeweils einer anderen Person in diesem Raum '
    'zugeordnet, die wir im Folgenden erneut einfach der/die Andere nennen werden.\n'
    'Der/die Andere ist in jedem Durchgang eine andere Person. Die Person ist Ihnen jeweils unbekannt und Sie werden '
    'nicht erfahren, wer aus diesem Raum die andere Person ist.\n'
    'Jegliche Kommunikation unter den Teilnehmern ist untersagt.',
    'Es gibt jeweils einen Sender und einen Empfänger.\n'
    'Sie werden insgesamt 15 Entscheidungen in der Rolle des Senders treffen.\n'
    'Der Sender entscheidet über die Aufteilung von Punkten zwischen sich selbst und dem Empfänger.\n'
    'Ihre Aufgabe besteht also darin, für jede der folgenden 15 Fragen anzugeben, welche Punkteaufteilung Sie am '
    'meisten präferieren.\n'
    'Es gibt keine richtigen oder falschen Antworten - es geht ausschließlich um Ihre persönliche Präferenz.',
    'Hier ein Beispiel:',
    'Wie Sie an dem Kreuz erkennen können, würden Sie (als Sender) in diesem Beispiel 50 Punkte erhalten, während '
    'der/die Andere (als Empfänger) 40 Punkte erhält.\n'
    'Ihre Entscheidung als Sender beeinflusst also die Punkte, die Sie selbst und der/die Andere erhalten.',
    'Die aufzuteilenden Punkte sind Geld wert. Es gilt: 100 Punkte = 1,00€.\n'
    'Am Ende der Studie wird zufällig eine Entscheidung ausgewählt, die für Sie in der Rolle des Senders '
    'auszahlungsrelevant wird.\n'
    'Zusätzlich nehmen Sie die Rolle des Empfängers in einem anderen Durchgang ein und erhalten das Geld, das eine '
    'andere Person Ihnen zugeteilt hat.',
]
SVO_OPTIONS = 'Optionen (Sie erhalten / Der/Die Andere erhält): '
S2_SWITCH = 'Wir wechseln nun zu einer anderen Entscheidungsaufgabe. Diese besteht nur aus einem Durchgang.'

# ---- The game. Study 1 wording (z-Tree screens); Study 2 differences are applied in s2().
TITLE = 'Entscheidung in Dyaden'
ALLOCATOR = [
    'Für diese Aufgabe wurde Ihnen eine andere Person zufällig zugeteilt, die wir im Folgenden einfach "die/der '
    'Andere" nennen werden. Diese andere Person ist Ihnen unbekannt und Sie werden nicht erfahren, wer aus diesem '
    'Raum, die andere Person ist. Jegliche Kommunikation zwischen den Teilnehmern ist untersagt.',
    'Ihnen stehen 10 Euro zur Verfügung, die Sie zwischen sich selbst und der/dem Anderen aufteilen sollen.',
    'Dabei können Sie frei entscheiden, ob Sie von diesen 10 Euro der/dem Anderen entweder 5 Euro abgeben (und 5 Euro '
    'selbst behalten) möchten oder der/dem Anderen 2,50 Euro abgeben (und 7,50 Euro selbst behalten).',
]
# On screen the options are in the first person ("Ich gebe 5 Euro ab und behalte 5 Euro für mich").
ALLOCATOR_QUESTION = ('Wie entscheiden Sie sich?\n'
                      '* Sie geben 5 Euro ab und behalten 5 Euro für sich.\n'
                      '* Sie geben 2,50 Euro ab und behalten 7,50 Euro für sich.')
KEPT = {'5': '5', '2,50': '7,50'}
RECIPIENT = [
    'Für diese Aufgabe wurde Ihnen eine andere Person zufällig zugeteilt, die wir im Folgenden einfach "der/die '
    'Andere" nennen werden. Diese andere Person ist Ihnen unbekannt und Sie werden nicht erfahren, wer aus diesem '
    'Raum, die andere Person ist. Jegliche Kommunikation zwischen den Teilnehmern ist untersagt.',
    'Der/dem Anderen stehen 10 Euro zur Verfügung, die sie/er zwischen sich selbst und Ihnen aufteilen soll.',
    'Dabei kann die/der Andere frei entscheiden, ob sie/er von diesen 10 Euro Ihnen entweder 5 Euro abgeben (und 5 '
    'Euro selbst behalten) möchte oder Ihnen 2,50 Euro abgeben (und 7,50 Euro selbst behalten) möchte.',
]
S2_RECIPIENT_ADDED = ' Der/die Andere weiß nicht, was nach seiner/ihrer Aufteilung passiert.'
# The recipient's decision screen, by the amount received: (what the other keeps, the payoffs after 7,50/5/2,50/0).
RECEIVED = {'5': ('5', ['–2,50', '0', '2,50', '5,00']), '2,50': ('7,50', ['0', '2,50', '5,00', '7,50'])}
DEDUCTIONS = ['7,50', '5,00', '2,50']
RECIPIENT_RULES = ('Sie können nun entscheiden, ob Sie Einfluss darauf nehmen wollen, welchen Auszahlungsbetrag '
                   'die/der Andere endgültig erhalten soll.\n\n'
                   'Wenn Sie sich dafür entscheiden, der/dem Anderen Geld abzuziehen, so wandert dies zurück in die '
                   'Kasse. Entscheiden Sie sich dafür, der/dem Anderen kein Geld abzuziehen, bleibt es bei der jetzigen '
                   'Auszahlung.')
RECIPIENT_OPTIONS = ('Wie entscheiden Sie sich?\n'
                     '* Der/dem Anderen sollen 7,50 Euro abgezogen werden\n'
                     '* Der/dem Anderen sollen 5 Euro abgezogen werden\n'
                     '* Der/dem Anderen sollen 2,50 Euro abgezogen werden\n'
                     '* Der/dem Anderen soll kein Geld abgezogen werden')   # on screen: "sollen kein Geld"
ALLOCATOR_FEEDBACK = ('Feedback\n'
                      'Sie haben der/dem Anderen {GIVEN} Euro abgegeben, Sie selbst behalten somit {KEPT} Euro.\n\n'
                      'Nun kann die/der Andere entscheiden, ob sie/er Einfluss darauf nehmen möchte, welchen Betrag '
                      'Sie endgültig erhalten.\n\n'
                      'Die/der Andere kann sich entscheiden, ob Ihnen von Ihrem Auszahlungsbetrag 7,50 Euro, 5 Euro, '
                      '2,50 Euro oder gar nichts abgezogen werden soll. Das Geld, das Ihnen abgezogen wird, wandert '
                      'zurück in die Kasse.')
# Study 1 payoff screens (z-Tree prints amounts with a point). "Bitte warten Sie bis die Versuchsleitung ..." is left
# out (rule 5).
RESULT_ALLOCATOR = ('Auszahlungsbetrag\n'
                    'Die/der Andere hat sich dafür entschieden, Ihnen {DEDUCTED} Euro abzuziehen.\n'
                    'Somit beträgt Ihr Auszahlungsbetrag für dieses Teilexperiment {PAYOFF} Euro.')
RESULT_RECIPIENT = ('Auszahlungsbetrag\n'
                    'Sie haben sich dafür entschieden, der/dem Anderen {DEDUCTED} Euro abzuziehen.\n'
                    'Ihr eigener Auszahlungsbetrag für dieses Teilexperiment beträgt {PAYOFF} Euro.')


def fill(template, **values):
    for key, value in values.items():
        template = template.replace('{' + key + '}', str(value))
    return template


def study2(rows):
    return rows[0]['participant_id'].startswith('HT2_')


def recipient_question(received, s2=False):
    """The recipient's decision screen after the amount received (which is the feedback line). The Study 2 document
    writes the second deduction of the unfair branch as "5 Euro"; everywhere else it is "5,00 Euro"."""
    kept, payoffs = RECEIVED[received]
    deductions = ['7,50', '5', '2,50'] if s2 and received == '2,50' else DEDUCTIONS
    lines = [f'Entscheiden Sie sich dazu, der/dem Anderen {d} Euro abzuziehen, beträgt ihr/sein Auszahlungsbetrag '
             f'{p} Euro.' for d, p in zip(deductions, payoffs)]
    lines.append(f'Entscheiden Sie sich dazu, der/dem Anderen nichts abzuziehen, beträgt ihr/sein Auszahlungsbetrag '
                 f'{payoffs[3]} Euro.')
    return RECIPIENT_RULES + '\n\n' + '\n'.join(lines) + '\n\n' + RECIPIENT_OPTIONS


def feedback_text(row):
    values = shared.parts(row['feedback'])
    if row['stage'] == 'deduction':
        received = values['partner_1_item_1']
        lead = '' if row['participant_id'].startswith('HT2_') else 'Feedback\n'
        return (f'{lead}Sie haben von der/dem Anderen {received} Euro erhalten. Der/dem Anderen bleiben somit '
                f'{RECEIVED[received][0]} Euro.')
    if row['role'] == 'allocator':
        return fill(RESULT_ALLOCATOR, DEDUCTED=values['partner_1_item_1'], PAYOFF=values['item_1'])
    return fill(RESULT_RECIPIENT, DEDUCTED=values['item_1'], PAYOFF=values['item_2'])


def question(row):
    if row['stage'] == 'svo':
        return SVO_OPTIONS + row['response_set'].replace(' | ', ', ') + '.'
    if row['stage'] == 'allocation':
        return ALLOCATOR_QUESTION
    return recipient_question(shared.parts(row['feedback'])['partner_1_item_1'], row['participant_id'].startswith('HT2_'))


def before(event, previous, rows):
    if event['stage'] == 'svo':
        return []
    intro = list(ALLOCATOR if event['role'] == 'allocator' else RECIPIENT)
    if study2(rows):
        if event['role'] == 'recipient':
            intro[-1] += S2_RECIPIENT_ADDED
        intro[0] = intro[0].replace('"die/der Andere"', 'die/der Andere').replace('"der/die Andere"', 'die/der Andere')
        return [S2_SWITCH] + intro
    return [TITLE] + intro


def after(event, rows):
    if event['stage'] != 'allocation':
        return []
    return [fill(ALLOCATOR_FEEDBACK, GIVEN=event['response'], KEPT=KEPT[event['response']])]


def sentence(row):
    if row['stage'] == 'svo':
        return f"Sie wählen {shared.mark(row['response'])}."
    if row['stage'] == 'allocation':
        return f"Sie geben {shared.mark(row['response'])} Euro ab und behalten {KEPT[row['response']]} Euro für sich."
    return f"Der/dem Anderen sollen {shared.mark(row['response'])} Euro abgezogen werden."


def validate(rows):
    stages = [r['stage'] for r in rows if r['response_order']]
    game = stages[-1:]
    if game not in (['allocation'], ['deduction']):
        raise ValueError('One game decision, as allocator or as recipient')
    if stages[:-1] != (['svo'] * 15 if study2(rows) else []):
        raise ValueError('Study 2: the 15 SVO items before the game; Study 1: the game only')


def metadata(rows):
    s2 = study2(rows)
    role = [r for r in rows if r['response_order']][-1]['role']
    result = any(r['stage'] == 'result' for r in rows)
    out = {'session_designation': ('Study 2: SVO Slider Measure (15 items), then the uncostly retaliation game' if s2
                                   else 'Study 1: the uncostly retaliation game'),
           'text_contents': (('SVO instructions and the 15 slider choices, then ' if s2 else '')
                             + ('the allocator screen, the decision and the screen after it' if role == 'allocator'
                                else 'the recipient screens and the decision')
                             + (' and the payoff screen' if result else '')),
           'language': 'de', 'incentive_type': 'real (lab, paid in cash)',
           'economic_choices': 16 if s2 else 1,
           'supervised_targets': ('the 15 SVO choices and ' if s2 else '') + (
               'the amount given (5 or 2,50 Euro)' if role == 'allocator' else 'the amount taken from the allocator'),
           'omissions': ['the HEXACO-60 questionnaire (online, before the lab session)',
                         'the participant number screen', 'lines that only say to wait or to press a key'],
           'worded_by_us': ['the response sentences ("Sie geben <<5>> Euro ab und behalten 5 Euro für sich.", '
                            '"Der/dem Anderen sollen <<2,50>> Euro abgezogen werden."; "kein Geld" is written as 0 '
                            'Euro)',
                            'the allocator options in the second person (on screen: "Ich gebe 5 Euro ab und behalte 5 '
                            'Euro für mich")',
                            'the option lists, written as lines starting with "* "'],
           'data_redistribution_permission': 'OSF project ntmhv (public; no license stated); the authors agreed'}
    out['corrections'] = ['"Der/dem Anderen sollen kein Geld abgezogen werden" -> "soll kein Geld" (recipient option)']
    if s2:
        out['worded_by_us'] += ['each SVO item\'s nine allocations, written "Optionen (Sie erhalten / Der/Die Andere '
                                'erhält): 85/85, ..." (the slider was a picture)', '"Sie wählen <<85/85>>." for each '
                                'SVO item', '"Runde N" before each SVO item (the instructions call them Durchgänge)',
                                'the game options and the recipient\'s screen title are taken from the Study 1 screens '
                                '(the Study 2 document gives only "Wie entscheiden Sie sich?")']
        out['item_order'] = ('ORDER ASSUMED: the 15 SVO items were shown in random order, which the data do not '
                             'record; the text uses the standard order 1-15')
        out['corrections'].append('"Aufteilug" -> "Aufteilung" (typo in the SVO instructions)')
        out['omissions'] = out['omissions'] + ['the example picture of the SVO instructions',
                                               'the payoff screen (it also reports the SVO payoffs, which are not in '
                                               'the data, and the partner\'s decision is not linked)']
    else:
        out['reconstructed'] = ('the screenshots show the unfair branch only; for a fair offer the recipient\'s '
                                'decision screen and the allocator\'s feedback screen use the fair-branch amounts '
                                'of the Study 2 document')
        if role == 'allocator' and not result:
            out['omissions'] = out['omissions'] + ['the payoff screen (the partner is not in the data)']
    return out


def study(rows):
    before_ = shared.with_rounds(before, 'Runde {}', ('svo',)) if study2(rows) else before
    if study2(rows):
        before_ = shared.with_parts(before_, 'Teil {}', part_of=lambda r: r['stage'] == 'svo', first_in_preamble=True)
    return shared.Study(
        experiment=EXPERIMENT,
        preamble=(shared.parts_preamble(lambda rows: list(S2_SVO), 'Teil {}', part_of=lambda r: r['stage'] == 'svo')
                  if study2(rows) else (lambda rows: [])),
        before=before_, after=after, question=question, question_sep={'allocation': '\n\n', 'deduction': '\n\n'},
        sentences={'svo': sentence, 'allocation': sentence, 'deduction': sentence}, feedback_text=feedback_text,
        validate=validate, metadata=metadata)


def build_records():
    records = []
    for exp in ('exp1', 'exp2'):
        records += shared.build(HERE / 'processed_data' / f'{exp}.csv', study)
    return records


def generate():
    return shared.write_zip(HERE, build_records())
