"""Thielmann, Heck & Hilbig: trust game with direct and indirect questioning: the study-specific part of the prompts.
The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Online panel study in German. The text is German, typed from the authors' verbatim German materials
(original_data/materials_german.pdf), with the spaces the PDF text layer inserts inside words removed and the bullet
glyphs written as "* ". Two of the three between-subjects versions are converted: the hypothetical and the
incentivized direct question. The third (randomized response) asks whether one agrees with both or neither of two
statements, one about the decision and one about the birth month, so the recorded answer is not the decision.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'thielmann2016_trust_anonymity'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response', 'age', 'gender', 'education'])
RULES = (
    '* Wenn Sie die 3,00€ behalten, bekommen sowohl Sie, als auch Spieler 2 jeweils 3,00€ ausgezahlt.\n'
    '* Wenn Sie die 3,00€ weitergeben, wird der Betrag auf 9,00€ verdreifacht und Spieler 2 gutgeschrieben. Spieler 2 '
    'hat dann die Möglichkeit, Ihnen einen beliebigen Anteil dieses Geldes (d.h. einen Betrag zwischen 0,00€ und '
    '9,00€) zurückzugeben. Sie bekommen in diesem Fall den Anteil der 9,00€ ausgezahlt, den Spieler 2 an Sie '
    'zurückgibt. Spieler 2 bekommt seine/ihre 3,00€ Startguthaben plus den Betrag der 9,00€, den er/sie für sich '
    'behält.')
INSTRUCTIONS = {
    'hypothetical': [
        'Stellen Sie sich vor, dass Ihnen für diese Aufgabe zufällig eine fremde Person zugeteilt wurde. Diese Person '
        'ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht wissentlich begegnen. Ihnen wurde für diese Aufgabe '
        'zufällig die Rolle von Spieler 1 zugeordnet. Die andere Person nimmt die Rolle von Spieler 2 ein.',
        'Stellen Sie sich weiterhin vor, dass sowohl Sie, als auch Spieler 2 zu Beginn der Aufgabe einen Geldbetrag '
        'von jeweils 3,00€ erhalten. Sie können entscheiden, ob Sie Ihre 3,00€ für sich behalten oder an Spieler 2 '
        'weitergeben möchten.\n' + RULES,
    ],
    'incentivized': [
        'In dieser Aufgabe geht es um eine Austauschsituation mit einer anderen Person, die ebenfalls an dieser '
        'Studie teilnimmt. Diese Person ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht wissentlich begegnen. '
        'Ihnen wurde für diese Aufgabe zufällig die Rolle von Spieler 1 zugeordnet. Die andere Person nimmt die Rolle '
        'von Spieler 2 ein.',
        'Ihre Entscheidung und die Entscheidung von Spieler 2 beeinflussen, welchen Geldbetrag Sie und Spieler 2 für '
        'diese Aufgabe nach Abschluss der Studie zusätzlich zu Ihrer üblichen Vergütung durch den Panelprovider '
        'ausgezahlt bekommen.',
        'Sowohl Sie, als auch Spieler 2 erhalten zu Beginn der Aufgabe einen Geldbetrag von jeweils 3,00€. Sie können '
        'entscheiden, ob Sie Ihre 3,00€ für sich behalten oder an Spieler 2 weitergeben möchten.\n' + RULES,
    ],
}
QUESTION = ('Ihre Entscheidung\n'
            'Bitte entscheiden Sie nun, was Sie mit den Ihnen verfügbaren 3,00€ tun möchten.\n'
            '* Sie behalten die 3,00€ für sich.\n'
            '* Sie geben die 3,00€ an Spieler 2 weiter. Spieler 2 hat dann die Möglichkeit, Ihnen einen beliebigen '
            'Anteil des verdreifachten Betrags zurückzugeben.')
# Rule 5: on screen the two options are in the first person ("Ich behalte die 3,00€ für mich." / "Ich gebe die 3,00€
# an Spieler 2 weiter. ... mir ..."); the text puts them in the second person.


def validate(rows):
    if [r['stage'] for r in rows] != ['trust']:
        raise ValueError('One binary trust decision')


def metadata(rows):
    hypothetical = rows[0]['treatment'] == 'hypothetical'
    return {'session_designation': 'the trust game of the online study (questionnaires not converted)',
            'text_contents': 'trust game instructions and the binary decision', 'language': 'de',
            'incentive_type': 'hypothetical' if hypothetical else 'real (bonus paid by the panel provider)',
            'economic_choices': 1, 'supervised_targets': 'the trust decision (behalten or weitergeben)',
            'omissions': ['welcome, consent, demographic and questionnaire pages',
                          'notes in italics in the materials (not shown to participants)']
                         + (['the trustee question that followed in the hypothetical version (its wording is not in '
                             'the materials; the answers are in the source column return_tg)'] if hypothetical else []),
            'worded_by_us': ['the response sentence "Sie wählen: <<...>>." with the short labels behalten and '
                             'weitergeben for the two options shown',
                             'the two options in the second person (on screen: "Ich behalte die 3,00€ für mich." and '
                             '"Ich gebe die 3,00€ an Spieler 2 weiter. ... mir ...")'],
            'data_redistribution_permission': 'OSF project h7p5t, CC BY 4.0'}


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=lambda rows: list(INSTRUCTIONS[rows[0]['treatment']]),
                        sentences={'trust': lambda r: f"Sie wählen: {shared.mark(r['response'])}."},
                        question_sep={'trust': '\n\n'}, validate=validate, metadata=metadata,
                        private_values=lambda rows: [rows[0]['treatment']])


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study)


def generate():
    return shared.write_zip(HERE, build_records())
