"""Thielmann & Hilbig, Prosocial Personality Project, wave 6: the study-specific part of the prompts. The shared rules
and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Participants answered an online survey in German. The text is German and uses the wording of the authors'
materials (original_data/Items & Materials.xlsx, column "Instructions (German)", read by ppp_materials.py): the
instructions of the participant's game and its decision screen(s). Only the response sentences are worded by us;
each replaces the first-person answer label of the screen ("Ich sende:") with its second-person form ("Sie senden:").

Trustee: the six return decisions (strategy method) are in the order the materials list them, from 0.50€ sent to
3.00€ sent. The materials give this fixed order and nothing says it was randomized, so it is the order shown; they
do not say whether the six decisions shared one page.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from ppp_materials import comprehension, screens

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'thielmann2020_prosocial_personality'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response', 'feedback', 'age', 'gender',
                          'education'])
PARADIGM = {'public_goods': 'Public Goods Game', 'trust_trustor': 'Trust Game (Trustor)',
            'trust_trustee': 'Trust Game (Trustee)', 'spite_proposer': 'Spite Game Proposer',
            'spite_responder': 'Spite Game Responder', 'volunteers_dilemma': "Volunteer's Dilemma"}
# The answer label printed under the dropdown (first person) -> the response sentence (second person).
LABELS = {
    'contribution': ('Ich möchte den folgenden Betrag beitragen:', 'Sie möchten den folgenden Betrag beitragen: {}€.'),
    'send': ('Ich sende:', 'Sie senden: {}€.'),
    'offer': ('Ich sende:', 'Sie senden: {}€.'),
    'minimum_offer': ('Das kleinste Angebot, das ich annehmen würde, sind',
                      'Das kleinste Angebot, das Sie annehmen würden, sind {}€.'),
}
SENTENCES = {stage: sentence for stage, (_, sentence) in LABELS.items()}
SENTENCES['return'] = 'Sie geben {}€ zurück.'
SENTENCES['volunteer'] = 'Sie wählen {}.'
_screens = None


def paradigm_screens(rows):
    global _screens
    if _screens is None:
        _screens = screens()
    return _screens[PARADIGM[rows[0]['treatment']]]


def preamble(rows):
    """The game's instruction screen (the first screen of the paradigm, which has no variable)."""
    first = paradigm_screens(rows)[0]
    assert first['variables'] == ''
    return [first['text']]


def question(row):
    """The decision screen without its answer label, which the response sentence restates in the second person."""
    text = row['question']
    if row['stage'] in LABELS:
        label = LABELS[row['stage']][0]
        assert text.endswith('\n\n' + label), row['question_id']
        text = text[:-len(label)].rstrip()
    # The volunteer options are in the first person on screen; the text puts them in the second person.
    return text.replace('Ja, ich möchte', 'Ja, Sie möchten').replace('Nein, ich möchte nicht', 'Nein, Sie möchten nicht')


def sentence(stage):
    return lambda row: SENTENCES[stage].format(shared.mark(row['response']))


def validate(rows):
    for f in ('treatment', 'role', 'session_status'):
        if len({r[f] for r in rows}) != 1:
            raise ValueError(f'{f} must be constant within a participant')
    game = [r for r in rows if r['response_order'] != '']
    expected = 6 if rows[0]['treatment'] == 'trust_trustee' else 1
    if len(game) != expected or len({r['stage'] for r in game}) != 1:
        raise ValueError('One decision, or six return decisions for the trustee')


def correct_option(rows):
    """Every participant with a record ended with the correct option; the data count the wrong answers before it."""
    (check,) = [r for r in rows if r['stage'] == 'comprehension']
    (page,) = [p for p in paradigm_screens(rows) if p['variables'].startswith(check['question_id'].removesuffix('_n'))]
    question, options, correct = comprehension(page['text'], check['question_id'].split('_')[0])
    assert question == check['question'] and ' | '.join(options) == check['response_set']
    return options[correct]


def fields(rows):
    (check,) = [r for r in rows if r['stage'] == 'comprehension']
    (mind,) = [r for r in rows if r['stage'] == 'mindgame']
    return {
        'comprehension': {'question': check['question'], 'options': check['response_set'],
                          'correct_answer': correct_option(rows), 'wrong_answers': int(check['response'])},
        'mindgame': {'question': mind['question'], 'options': mind['response_set'],
                     'number_shown': int(mind['feedback'].split('=', 1)[1]), 'answer': mind['response'],
                     'position_in_session': 'not known (before or after the game)'},
    }


OMISSIONS = [
    'the start of the wave-6 survey (consent, demographics, the page that announced the tasks and the comprehension '
    'check): not in the materials',
    'the comprehension question after the instructions (in the field "comprehension"; the data record how many wrong '
    'answers came before the correct one)',
    "the dropdown under each decision (the materials give only its range, e.g. '0€-4€ in 0.50€ Schritten')",
    'the mind game (a cheating task with no other player, in the same survey; order relative to the game not known): '
    'in the field "mindgame"',
    'personality questionnaires of waves 1-5 (other sessions); the wave-5 SVO is exp2',
]


def metadata(rows):
    game = [r for r in rows if r['response_order'] != '']
    out = {'session_designation': 'wave 6 of a six-wave panel study; the economic game only',
           'text_contents': 'instructions of the assigned game and the decision(s), in German',
           'language': 'de', 'incentive_type': 'real', 'economic_choices': len(game),
           'supervised_targets': 'game responses',
           'treatment_known_from': 'source column game (assigned at random)',
           'omissions': list(OMISSIONS),
           'worded_by_us': ['the response sentences, each the second-person form of the answer label on the screen '
                            '(the return and volunteer decisions have no label)',
                            'the volunteer options in the second person (on screen: "Ja, ich möchte für die Gruppe '
                            'einspringen." / "Nein, ich möchte nicht ...")',
                            'amounts written with two decimals and a point (e.g. 1.50), as the instructions write '
                            'the steps ("in 0.50€ Schritten"); the dropdown labels are not in the materials'],
           'data_redistribution_permission': 'shared by the data owner for this project; terms not yet confirmed. '
                                             'Materials: OSF project m2abp, CC BY 4.0'}
    if rows[0]['treatment'] == 'trust_trustee':
        out['decision_order'] = ('fixed order from the materials: the six return decisions as the materials list '
                                 'them (0.50€ to 3.00€ sent), with nothing saying they were randomized; whether '
                                 'they shared one page is not stated')
    return out


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=preamble, sentences={s: sentence(s) for s in SENTENCES},
                        question=question,
                        question_sep={'contribution': '\n\n', 'send': '\n\n', 'offer': '\n\n',
                                      'minimum_offer': '\n\n', 'volunteer': '\n\n'},
                        validate=validate, fields=fields, metadata=metadata,
                        private_values=lambda rows: [rows[0]['treatment']])


# ---- Wave 5: SVO Slider Measure (exp2) ----------------------------------------------------------------------------
# German, as on the wave-5 screens (print view of the SoSci survey, sent by Isabel Thielmann on 2 December 2026:
# original_data/ppp_wave5_svo_screens.pdf). The six items were shown in a fixed order, which is not the standard order
# of the measure: screens 1-6 ("Aufteilung 1 von 6" ...) show items 6, 3, 4, 2, 5 and 1 (see SVO_SCREEN_ORDER in
# preprocess_data.py). Each screen's options run left to right as in the data's option list.
SVO_INSTRUCTIONS = [
    'Entscheidungsaufgabe',
    'Vielen Dank für Ihre Angaben bisher. Sie haben nun alle Selbstbeschreibungen bearbeitet.',
    'Im Folgenden geht es um Ihr Verhalten in einer Entscheidungsaufgabe. Lesen Sie die folgenden Regeln dazu bitte '
    'aufmerksam! Sie können echtes Geld verdienen, das Ihnen zusätzlich zu Ihrer üblichen Vergütung durch mingle nach '
    'Abschluss der Studie ausgezahlt wird.',
    'Für diese Entscheidungsaufgabe werden Sie zufällig einer anderen Person zugeordnet, die wir im Folgenden einfach '
    '"der/die Andere" nennen werden. Die Person ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht wissentlich '
    'begegnen.',
    'Es gibt einen Sender und einen Empfänger. Sie werden insgesamt sechs Entscheidungen in der Rolle des Senders '
    'treffen. Der Sender entscheidet über die Aufteilung von Punkten zwischen sich selbst und dem Empfänger. Ihre '
    'Aufgabe besteht also darin, für jede der folgenden sechs Fragen anzugeben, welche Aufteilung der Punkte Sie '
    'bevorzugen. Es gibt keine richtigen oder falschen Antworten – es geht ausschließlich um Ihre persönliche Präferenz.',
    'Hier ein Beispiel:',
    'Wie Sie an dem Kreuz erkennen können, würden Sie (als Sender) in diesem Beispiel 50 Punkte erhalten, während '
    'der/die Andere (als Empfänger) 40 Punkte erhalten würde. Ihre Entscheidung als Sender beeinflusst also die Punkte, '
    'die Sie selbst und der/die Andere erhalten.',
    'Zur Erinnerung: Die aufzuteilenden Punkte sind Geld wert. Es gilt: 10 Punkte = 0,20 Euro.\n'
    'Nach Abschluss der Studie werden wir zufällig die Hälfte aller Teilnehmer/innen entsprechend ihrer Antworten als '
    'Sender auszahlen. Dazu werden wir genau eine der sechs Entscheidungen zufällig auswählen, die für den Sender und '
    'einen zufällig zugeteilten Empfänger durch mingle ausgezahlt wird. Jede der folgenden sechs Entscheidungen kann '
    'also potentiell bestimmen, wie viel Geld Sie für Ihre Teilnahme erhalten.',
]
SVO_QUESTION = ('Welche Verteilung der Punkte präferieren Sie? Bitte setzen Sie ein Kreuz an der entsprechenden Stelle, '
                'indem Sie die Skala anklicken.')
# The scale's row labels are "Sie erhalten" and "Der/Die Andere erhält"; the option list and the response sentence
# are ours.
SVO_WORDS = {'options': 'Optionen (Sie erhalten / Der/Die Andere erhält): ', 'choose': 'Sie wählen {}.'}
SVO_OMISSIONS = [
    'the rest of the wave-5 survey (consent, demographics, belief and attitude questionnaires): not converted',
    'the example picture (described in the instructions) and the slider layout (options listed in words)',
    'page navigation ("Wenn Sie ... gelesen und verstanden haben, wählen Sie bitte "weiter" ...")',
]


def svo_question(row):
    screen = int(row['question'].split('screen ')[1])
    return (f"Aufteilung {screen}\n\n{SVO_QUESTION}\n"
            f"{SVO_WORDS['options']}{row['response_set'].replace(' | ', ', ')}.")


def svo_validate(rows):
    game = [r for r in rows if r['response_order'] != '']
    if not 1 <= len(game) <= 6 or any(r['stage'] != 'svo' for r in game):
        raise ValueError('Up to six SVO items')


def svo_metadata(rows):
    answered = [r['question_id'] for r in rows if r['response_order'] != '']
    out = {'session_designation': 'wave 5 of a six-wave panel study; the SVO Slider Measure only',
           'text_contents': 'SVO instructions and the six SVO screens in the order shown',
           'language': 'de', 'incentive_type': 'real (one of the six decisions paid for half of the participants)',
           'economic_choices': len(answered), 'supervised_targets': 'game responses (SVO choices)',
           'decision_order': 'fixed screen order from the survey: items 6, 3, 4, 2, 5, 1 of the standard measure',
           'omissions': list(SVO_OMISSIONS),
           'worded_by_us': ['the option list of each item', 'the response sentence'],
           'data_redistribution_permission': 'shared by the data owner for this project, who agreed to sharing. '
                                             'Materials: OSF project m2abp, CC BY 4.0'}
    missing = [f'svo{k}' for k in range(1, 7) if f'svo{k}' not in answered]
    if missing:
        out['unanswered_items'] = missing
    return out


def svo_study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=lambda rows: list(SVO_INSTRUCTIONS),
                        sentences={'svo': lambda row: SVO_WORDS['choose'].format(shared.mark(row['response']))},
                        question=svo_question, validate=svo_validate, metadata=svo_metadata)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study) + \
        shared.build(HERE / 'processed_data' / 'exp2.csv', svo_study)


def generate():
    return shared.write_zip(HERE, build_records())
