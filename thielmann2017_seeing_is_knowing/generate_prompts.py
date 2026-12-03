"""Thielmann, Zimmermann, Leising & Hilbig: self and informant reports and the dictator game: the study-specific part
of the prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never
trains a model.

Both studies ran in German. The text is German, typed from the German column of the authors' verbatim materials
(original_data/materials & instructions.pdf: "verbatim instructions in German (which was the original language of
the studies) and English"), with the bullet glyphs written as "* ". Notes in italics are left out. In Study 1 the
dictator game was the first of three games in a fixed order (the ultimatum and public goods games that followed are
not shared). In Study 2 the dictator game came before or after a cheating quiz (order 1 or 2); the quiz report is
kept as a field.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'thielmann2017_seeing_is_knowing'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response'])

S1_PREAMBLE = [
    'Im Folgenden werden Sie gebeten, mehrere Entscheidungsaufgaben zu bearbeiten. In all diesen Aufgaben geht es um '
    'die Aufteilung von echtem Geld zwischen Ihnen und anderen TeilnehmerInnen dieser Studie. Das heißt:\n'
    '* Nach Abschluss der Studie werden Sie pro Aufgabe zufällig anderen TeilnehmerInnen dieser Studie zugeordnet.\n'
    '* Ihre Entscheidungen und die Entscheidungen der Ihnen zugeordneten TeilnehmerInnen beeinflussen den '
    'Geldbetrag, den Sie (und die anderen TeilnehmerInnen) potentiell in bar ausgezahlt bekommen.\n'
    '* Demnach handelt es sich bei den im Folgenden genannten Geldbeträgen um echtes Geld, das wir 50 '
    'TeilnehmerInnen in bar auszahlen – in Abhängigkeit der getroffenen Entscheidungen.',
    'Wir garantieren, dass alle Informationen, die Sie im Folgenden erhalten, der Wahrheit entsprechen. Die '
    'Entscheidungen involvieren echtes Geld und echte Personen!',
    'In dieser Aufgabe geht es um eine Austauschsituation mit einer anderen Person, die ebenfalls an dieser Studie '
    'teilnimmt und die wir im Folgenden einfach Person X nennen werden. Die Person ist Ihnen unbekannt und Sie werden '
    'ihm bzw. ihr nicht wissentlich begegnen.',
    'Sie erhalten einen Geldbetrag in Höhe von 10€, den Sie beliebig zwischen sich selbst und Person X aufteilen '
    'können. Das heißt, Sie können frei entscheiden, wie viel der Ihnen verfügbaren 10€ Sie für sich behalten und wie '
    'viel Sie Person X abgeben wollen.',
    'Beachten Sie: Ihre Entscheidung bestimmt die Höhe des Geldbetrags, den Sie und Person X nach Abschluss der '
    'Studie potentiell ausgezahlt bekommen.']
S1_QUESTION = 'Ihre Entscheidung\nWie viel der Ihnen verfügbaren 10€ möchten Sie an Person X abgeben?'

S2_INTRO = [
    'In dieser Aufgabe geht es um eine Austauschsituation mit einer anderen Person, die wir im Folgenden einfach '
    'der/die Andere nennen werden. Wir werden diese Person zufällig auswählen und Sie werden ihm bzw. ihr nicht '
    'wissentlich begegnen.',
    'Sie erhalten einen Geldbetrag in Höhe von 5,00€, den Sie beliebig zwischen sich selbst und dem/der Anderen '
    'aufteilen können. Das heißt, Sie können frei entscheiden, wie viel der Ihnen verfügbaren 5,00€ Sie für sich '
    'behalten und wie viel Sie abgeben möchten. Wir werden genau den Betrag an den/die Andere/n auszahlen, den Sie '
    'unten festlegen.']
S2_AFTER_QUIZ = ('Beachten Sie: Es handelt sich nicht um den Geldbetrag, um den es in der vorherigen Aufgabe ging, '
                 'sondern um einen davon unabhängigen (neuen) Betrag von 5,00€.')
S2_ANONYMOUS = (
    'Selbstverständlich wird der Versuchsleitung am Ende dieses Teilexperiments nur Ihr finaler Auszahlungsbetrag '
    'angezeigt, der sich mitunter auch aus den anderen Aufgaben in diesem Teilexperiment ergibt. Das heißt, die '
    'Versuchsleitung kann nicht erkennen, wie viel Sie in dieser Aufgabe abgegeben haben. Ihre Entscheidung ist also '
    'vollkommen anonym und die Versuchsleitung kann anhand Ihres Auszahlungsbetrags keinerlei Rückschlüsse auf Ihr '
    'Antwortverhalten ziehen.')
S2_QUESTION = 'Ihre Entscheidung\nWie viel der Ihnen verfügbaren 5,00€ möchten Sie an den/die Andere/n abgeben?'
QUIZ_QUESTION = 'Ich habe ___ der 15 Aufgaben richtig beantwortet.'


def preamble(rows):
    if rows[0]['participant_id'].startswith('SK1'):
        return list(S1_PREAMBLE)
    return S2_INTRO + ([S2_AFTER_QUIZ] if rows[0].get('treatment') == 'quiz_first' else []) + [S2_ANONYMOUS]


def sentence(row):
    if row['participant_id'].startswith('SK1'):
        return f"Sie geben {shared.mark(row['response'])}€ an Person X ab."
    return f"Sie geben {shared.mark(row['response'])}€ an den/die Andere/n ab."


def validate(rows):
    if [r['stage'] for r in rows if r['response_order']] != ['dictator']:
        raise ValueError('One dictator decision')


def fields(rows):
    quiz = [r for r in rows if r['stage'] == 'quiz']
    if not quiz:
        return {}
    return {'quiz': {'question': quiz[0]['question'], 'reported_correct_of_15': int(quiz[0]['response']),
                     'note': 'cheating paradigm: 5€ for reporting at least 12; the true score was not checked'}}


def metadata(rows):
    study1 = rows[0]['participant_id'].startswith('SK1')
    return {'session_designation': ('Study 1, time 2: the dictator game (the first of three games)' if study1 else
                                    'Study 2, time 2: the dictator game and the cheating quiz'),
            'text_contents': 'dictator game instructions and the allocation', 'language': 'de',
            'incentive_type': 'real (cash, paid to 50 participants)' if study1 else 'real (cash)',
            'economic_choices': 1, 'supervised_targets': 'the amount given away',
            'omissions': ['the HEXACO-60 and other questionnaires at time 1; the informants\' reports',
                          'notes in italics in the materials (not shown to participants)']
                         + (['the ultimatum and public goods games that followed (not shared by the authors)']
                            if study1 else
                            ['the cheating quiz (15 items, before or after the game; the reported score is in the '
                             'field "quiz")', 'the visibility ratings']),
            'worded_by_us': ['the response sentence "Sie geben <<...>>€ ... ab."'],
            'data_redistribution_permission': 'OSF project m35b8, CC BY 4.0'}


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=preamble, sentences={'dictator': sentence},
                        question_sep={'dictator': '\n\n'}, validate=validate, fields=fields, metadata=metadata,
                        private_values=lambda rows: [rows[0].get('treatment', '')])


def build_records():
    return (shared.build(HERE / 'processed_data' / 'exp1.csv', study)
            + shared.build(HERE / 'processed_data' / 'exp2.csv', study))


def generate():
    return shared.write_zip(HERE, build_records())
