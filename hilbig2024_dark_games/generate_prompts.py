"""Hilbig & Thielmann: dark personality and ten hypothetical one-shot games: the study-specific part of the prompts.
The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Ten online studies in German, each with a new sample and one hypothetical game. The text is German, typed from the
authors' verbatim German game instructions (original_data/studies1-10_materials_complete.pdf, "Game instructions";
text in italics, such as the game names, was not displayed), with the bullet glyphs written as "* ". The data hold
one binary variable per person, GAME (1 = the prosocial choice). Eight games had two options and are converted; the
dictator game with nine options (Study 1) and the retaliation game with four options (Study 5) are recorded only as
prosocial or not, so the choice cannot be given and they are left out.
"""
from pathlib import Path
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'hilbig2024_dark_games'
FIELDS = standard_fields(['participant_id', 'session_status', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response', 'age', 'gender',
                          'country_of_residence'])

HEADING = [
    'Wie würden Sie entscheiden?',
    'Stellen Sie sich kurz folgende Situation vor: Wir wählen aus der Bevölkerung zufällig eine fremde Person aus, die '
    'wir im Folgenden einfach Person X nennen. Person X ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht '
    'wissentlich begegnen.']
AB_INTRO = ('Sie und Person X haben die Wahl zwischen zwei Optionen, A und B. Sie beide wählen unabhängig von einander, '
            'd.h. Sie wissen beide nicht, ob der/die jeweils andere A oder B gewählt hat. Je nachdem, wie Sie beide '
            'gewählt haben, ergeben sich unterschiedliche (hypothetische) Gewinne:')
AB_ASK = ('Bitte geben Sie an, ob Sie in dieser Situation A oder B wählen würden (wie gesagt: ohne zu wissen, wer Person '
          'X ist und ob er/sie sich für A oder B entscheidet).')
AB_QUESTION = 'Würden Sie A oder B wählen?'
AB_OPTIONS = ('Ich würde A wählen', 'Ich würde B wählen')


def ab_payoffs(aa, ab_me, ab_x, ba_me, ba_x, bb):
    return (AB_INTRO + '\n'
            f'* Wenn Sie A wählen und Person X auch A wählt, erhalten Sie beide jeweils {aa}€\n'
            f'* Wenn Sie A wählen und Person X dagegen B wählt, erhalten Sie {ab_me}€ und Person X erhält {ab_x}€\n'
            f'* Wenn Sie B wählen und Person X dagegen A wählt, erhalten Sie {ba_me}€ und Person X erhält {ba_x}€\n'
            f'* Wenn Sie B wählen und Person X auch B wählt, erhalten Sie beide jeweils {bb}€')


RETALIATION_SPLIT = [
    'Person X hat 40€ von uns erhalten und kann diese 40€ nun beliebig zwischen sich selbst und Ihnen aufteilen. Das '
    'heißt, Person X kann frei entscheiden, wie viel der verfügbaren 40€ er/sie für sich behalten möchte und wie viel '
    'er/sie Ihnen abgibt.',
    'Person X hat sich entschieden, die 40€ wie folgt aufzuteilen: Person X behält 30€ und gibt Ihnen 10€ ab.']

# Each game: study number, source file, role, the paragraphs, the question, the options as shown (in order), and the
# option coded GAME = 1 (prosocial).
GAMES = {
    'exp1': dict(
        study=2, source='dg2.csv', name='dictator game (binary)', role='dictator',
        text=['Wir haben 40€ zufällig unter Ihnen und Person X aufgeteilt und zwar hat Person X 10€ von uns erhalten '
              'und Sie haben 30€ von uns erhalten. Nun dürfen Sie entscheiden, ob die Aufteilung so bleiben soll oder '
              'Sie 10€ an Person X abgeben möchten.'],
        question='Ich würde...', options=('die Aufteilung so lassen', '10€ an Person X abgeben'),
        prosocial='10€ an Person X abgeben'),
    'exp2': dict(
        study=3, source='ug1.csv', name='ultimatum game (proposer)', role='proposer',
        text=['Angenommen Sie haben 40€ von uns erhalten und können nun einen Vorschlag machen, wie diese 40€ zwischen '
              'Ihnen und Person X aufgeteilt werden sollen. Sie können dabei eine von zwei möglichen Aufteilungen '
              'wählen:\n'
              '* Aufteilung im Verhältnis 50:50, d.h. 20€ für Sie und 20€ für Person X\n'
              '* Aufteilung im Verhältnis 80:20, d.h. 32€ für Sie und 8€ für Person X',
              'Nachdem Sie sich für einen Vorschlag entscheiden haben, darf Person X wiederum entscheiden, ob er/sie '
              'diese Vorschlag zur Aufteilung annehmen oder ablehnen möchte.\n'
              '* Nimmt Person X den Vorschlag an, wird das Geld wie von Ihnen vorgeschlagen aufgeteilt.\n'
              '* Lehnt Person X den Vorschlag ab, erhalten beide (also Person X und Sie) gar kein Geld (d.h. die 40€ '
              'sind "verloren").'],
        question='Welchen Aufteilungsvorschlag würden Sie machen?',
        options=('20€ für mich und 20€ für Person X', '32€ für mich und 8€ für Person X'),
        prosocial='20€ für mich und 20€ für Person X'),
    'exp3': dict(
        study=4, source='ug.csv', name='ultimatum game (responder)', role='responder',
        text=['Person X hat 40€ von uns erhalten und macht Ihnen einen Vorschlag, wie diese 40€ aufgeteilt werden '
              'sollen. Das heißt, Person X kann vorschlagen, wie viel der verfügbaren 40€ er/sie für sich behalten '
              'möchte und wie viel er/sie Ihnen abgibt.',
              'Sie wiederum können entscheiden, ob Sie diese Vorschlag zur Aufteilung annehmen oder ablehnen.\n'
              '* Nehmen Sie den Vorschlag an, wird das Geld wie von Person X vorgeschlagen aufgeteilt.\n'
              '* Lehnen Sie den Vorschlag ab, erhalten beide (Person X und Sie) gar kein Geld (d.h. die 40€ sind '
              '"verloren").',
              'Person X kennt diese Regeln und schlägt nun vor, die 40€ wie folgt aufzuteilen: Person X behält 32€ und '
              'gibt Ihnen 8€ ab. Nun können Sie entscheiden, ob Sie diesen Vorschlag annehmen (dann erhält Person X 32€ '
              'und Sie erhalten 8€) oder ablehnen (dann erhalten Sie beide 0€).'],
        question='Nehmen Sie den Vorschlag (32€ zu 8€) an?',
        options=('Ja, ich nehme den Vorschlag (32€ für Person X und 8€ für mich) an',
                 'Nein, ich lehne den Vorschlag ab (beide gehen leer aus)'),
        prosocial='Ja, ich nehme den Vorschlag (32€ für Person X und 8€ für mich) an'),
    'exp4': dict(
        study=6, source='urg2.csv', name='uncostly retaliation game (responder, binary)', role='responder',
        text=RETALIATION_SPLIT + [
            'Nun können Sie entscheiden, ob Person X die 30€ tatsächlich behalten darf; Sie können Person X sozusagen '
            'die 30€ wegnehmen, allerdings bekommen nicht Sie das Geld (für Sie bleibt es bei den 10€, die Person X '
            'abgegeben hat), sondern es geht zurück an uns.'],
        question='Darf Person X die 30€ behalten?',
        options=('Er/Sie darf die 30€ behalten', 'Er/Sie darf nichts (0€) behalten und geht leer aus'),
        prosocial='Er/Sie darf die 30€ behalten'),
    'exp5': dict(
        study=7, source='fg.csv', name='faith game', role='trustor',
        text=['Person X hat 60€ von uns erhalten und kann diese 60€ nun beliebig zwischen sich selbst und Ihnen '
              'aufteilen. Das heißt, Person X kann frei entscheiden, wie viel der verfügbaren 60€ er/sie für sich '
              'behalten möchte und wie viel er/sie Ihnen abgibt.',
              'Sie haben nun zwei Möglichkeiten und müssen sich zwischen diesen entscheiden, ohne zu wissen, wie viel '
              'der 60€ Person X an Sie abgibt:\n'
              '1. Sie nehmen den Betrag, den Person X an Sie abgegeben hat, egal wie hoch dieser ist.\n'
              '2. Sie erhalten einen festen Betrag von 20€, egal welche Aufteilung Person X sich überlegt hat'],
        question='Für welche Möglichkeit entscheiden Sie sich?',
        options=('Ich nehme den Betrag, den Person X an mich abgegeben hat', 'Ich nehme den festen Betrag von 20€'),
        prosocial='Ich nehme den Betrag, den Person X an mich abgegeben hat'),
    'exp6': dict(study=8, source='pdg.csv', name="prisoner's dilemma", role='player',
                 text=[ab_payoffs(10, 0, 20, 20, 0, 5), AB_ASK], question=AB_QUESTION, options=AB_OPTIONS,
                 prosocial=AB_OPTIONS[0]),
    'exp7': dict(study=9, source='cg.csv', name='chicken game', role='player',
                 text=[ab_payoffs(10, 5, 20, 20, 5, 0), AB_ASK], question=AB_QUESTION, options=AB_OPTIONS,
                 prosocial=AB_OPTIONS[0]),
    'exp8': dict(study=10, source='shg.csv', name='stag hunt game', role='player',
                 text=[ab_payoffs(20, 0, 10, 10, 0, 10), AB_ASK], question=AB_QUESTION, options=AB_OPTIONS,
                 prosocial=AB_OPTIONS[0]),
}
PREFIX = {exp: f"DG{spec['study']:02d}" for exp, spec in GAMES.items()}


def game_of(rows):
    return next(spec for exp, spec in GAMES.items() if rows[0]['participant_id'].startswith(PREFIX[exp] + '_'))


# Rule 5: the answer options are worded in the first person on screen ("Ich würde A wählen", "20€ für mich und
# 20€ für Person X"); the text puts them, and the question stem "Ich würde...", in the second person.
SECOND_PERSON = [(r'\bIch würde\b', 'Sie würden'), (r'\b[Ii]ch nehme\b', 'Sie nehmen'), (r'\bich lehne\b', 'Sie lehnen'),
                 (r'\bfür mich\b', 'für Sie'), (r'\ban mich\b', 'an Sie')]


def second_person(text):
    for pattern, replacement in SECOND_PERSON:
        text = re.sub(pattern, replacement, text)
    return text


def question_text(spec):
    return spec['question'] + '\n' + '\n'.join(f'* {option}' for option in spec['options'])


def validate(rows):
    spec = game_of(rows)
    if len(rows) != 1 or rows[0]['response'] not in spec['options']:
        raise ValueError('One choice among the two options shown')


def metadata(rows):
    spec = game_of(rows)
    return {'session_designation': f"Study {spec['study']}: {spec['name']} (one hypothetical game per study)",
            'text_contents': 'the game description, the question with its two options and the choice',
            'language': 'de', 'incentive_type': 'hypothetical', 'economic_choices': 1,
            'supervised_targets': 'the chosen option',
            'omissions': ['consent and demographic pages', 'the dark-factor (D70) and short dark tetrad (SD4) '
                          'questionnaires (their position relative to the game is not stated)',
                          'the game name (in italics in the materials, not displayed)'],
            'worded_by_us': ['the response sentence "Sie wählen: <<...>>."',
                             'the question stem and the two options in the second person (on screen in the first '
                             'person, e.g. "Ich würde A wählen" -> "Sie würden A wählen")'],
            'data_redistribution_permission': 'OSF project 5vjws, CC BY 4.0'}


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=lambda rows: HEADING + list(game_of(rows)['text']),
                        sentences={'choice': lambda r: f"Sie wählen: {shared.mark(second_person(r['response']))}."},
                        question=lambda r: second_person(r['question']), answer_text=second_person,
                        question_sep={'choice': '\n\n'}, validate=validate, metadata=metadata)


def build_records():
    records = []
    for exp in GAMES:
        records += shared.build(HERE / 'processed_data' / f'{exp}.csv', study)
    return records


def generate():
    return shared.write_zip(HERE, build_records())
