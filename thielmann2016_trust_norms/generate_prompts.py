"""Thielmann & Hilbig (2016), should versus want in the trust game: the study-specific part of the prompts. The shared
rules and the record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Both studies ran online in German. Study 2 uses the survey itself (see below). Study 1 is typed from the authors'
verbatim German materials (original_data/materials_ger.pdf; "Im Folgenden stellen wir die wörtlichen Instruktionen (in Deutsch) zur
Verfügung"), with the spaces that the PDF text layer inserts inside words removed and the bullet glyphs written as
"* ". Notes in italics, which participants did not see, are left out.

On the decision screen participants answered three dropdowns in this order: how much they SHOULD send, how much they
WANT to send, how much they actually send. The first two are not decisions; they are shown unmarked where they were
given (as the per-round estimates of other studies) and kept in fields. Only the transfer (and, in Study 2, the
dictator allocation) is marked.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'thielmann2016_trust_norms'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'response_order',
                          'question_id', 'question', 'response_set', 'response', 'age', 'gender', 'education'])
SHOWN = ('should', 'want')

# ---- Study 1 (points, voucher ranking) ----------------------------------------------------------------------------
S1_INCENTIVE = [
    'Wie zu Beginn der Studie erwähnt, interessieren wir uns neben den Angaben zu Ihrer Person – die Sie soeben '
    'bearbeitet haben – auch für Ihr Verhalten in konkreten Entscheidungssituationen. Im Folgenden werden Sie daher '
    'mehrere Entscheidungsaufgaben bearbeiten. In einigen dieser Aufgaben geht es um die Aufteilung von Punkten '
    'zwischen Ihnen und einem/einer anderen Teilnehmer/in dieser Studie. In diesen Aufgaben beeinflusst Ihre '
    'Entscheidung, wie viele Punkte Sie und eine Ihnen zufällig zugeteilte Person am Ende der Studie als Guthaben '
    '"auf dem Konto" haben.',
    'Nach Abschluss der Studie werden wir anhand der Punkte aus den Entscheidungsaufgaben eine Rangliste aller '
    'Teilnehmer/innen der Studie erstellen, die die gleiche Aufgabe bearbeitet haben wie Sie. Die 25% der '
    'Teilnehmer/innen mit den meisten Punkten erhalten von uns einen 10€ Amazon-Gutschein. Das heißt, immer wenn wir '
    'Ihnen sagen, dass Ihre Entscheidung Ihre Punktzahl (und die Punktzahl einer anderen Person) beeinflusst, hat '
    'diese auch tatsächlich Einfluss auf Ihre eigenen Gewinnchancen eines 10€-Gutscheins sowie auf die '
    'Gewinnchancen eines anderen Teilnehmers/einer anderen Teilnehmerin.',
]
S1_SCREEN1 = [
    'In dieser Aufgabe geht es um eine Austauschsituation mit einer anderen Person, die ebenfalls an dieser Studie '
    'teilnimmt. Die Person ist Ihnen unbekannt und Sie werden ihm/ihr auch nicht wissentlich begegnen.',
    'Ihnen wurde für diese Aufgabe zufällig die Rolle von Spieler 1 zugeordnet. Die Ihnen zugeteilte Person nimmt die '
    'Rolle von Spieler 2 ein. Ihre Entscheidung und die Entscheidung von Spieler 2 beeinflussen tatsächlich, wie '
    'viele Punkte Ihnen und Spieler 2 für diese Aufgabe gutgeschrieben werden und wie wahrscheinlich es ist, dass Sie '
    '(bzw. Spieler 2) einen 10€ Gutschein gewinnen.',
    'Zu Beginn der Aufgabe haben Sie 30 Punkte. Spieler 2 hat 0 Punkte.\n'
    'Sie haben die Möglichkeit, eine beliebige Anzahl Ihrer 30 Punkte an Spieler 2 abzugeben. Die von Ihnen '
    'abgegebene Anzahl an Punkten wird verdreifacht und Spieler 2 gutgeschrieben. Spieler 2 hat dann die '
    'Möglichkeit, Ihnen einen beliebigen Anteil dieser Punkte zurückzugeben. Das heißt, Spieler 2 kann Ihnen eine '
    'beliebige Anzahl zwischen 0 Punkten und der verdreifachten Anzahl an Punkten, die Sie abgegeben haben (maximal '
    '3 x 30 Punkte = 90 Punkte), zurückgeben.',
    'Demnach setzt sich Ihr Punktestand wie folgt zusammen:\n'
    '30 Punkte als „Startguthaben“\n'
    '– Anzahl der an Spieler 2 abgegebenen Punkte\n'
    '+ Anzahl der von Spieler 2 zurückgegebenen Punkte',
    'Hier ein Beispiel:\n'
    'Nehmen wir an, Sie geben 20 von Ihren 30 Punkten an Spieler 2 ab (und behalten 10 Punkte). Spieler 2 erhält '
    'somit 3 x 20 Punkte = 60 Punkte, die er/sie beliebig zwischen Ihnen und sich selbst aufteilen kann. Entscheidet '
    'Spieler 2 beispielsweise, 30 der 60 Punkte an Sie zurückzugeben (und 30 Punkte für sich selbst zu behalten), '
    'bekommen Sie insgesamt 40 Punkte (10 Punkte Ihres Startguthabens, die Sie behalten haben + 30 Punkte von '
    'Spieler 2). Spieler 2 erhält in diesem Fall 30 Punkte (0 Punkte Startguthaben + 30 Punkte der verdreifachten '
    'Anzahl an Punkten, die Sie Spieler 2 vorher abgegeben haben und die Spieler 2 für sich behält).',
]
S1_SCREEN2 = [
    'Hier nochmal ein Überblick:\n'
    '* Sie haben zu Beginn der Aufgabe 30 Punkte, Spieler 2 hat 0 Punkte.\n'
    '* Sie können eine beliebige Anzahl Ihrer 30 Punkte an Spieler 2 abgeben.\n'
    '* Die von Ihnen abgegebene Anzahl an Punkten wird verdreifacht und Spieler 2 gutgeschrieben.\n'
    '* Spieler 2 kann einen beliebigen Anteil der verdreifachten Punktzahl an Sie zurückgeben.',
    'Ihre Aufgabe\n'
    'Manchmal führt das, was Personen tun sollten und das, was Personen tun wollen, zu gleichen Entscheidungen, '
    'manchmal aber auch zu unterschiedlichen Entscheidungen. Deshalb möchten wir Sie bitten, sich nun Folgendes zu '
    'überlegen:\n'
    '* Was denken Sie, wie viele Ihrer 30 Punkte sollten Sie an Spieler 2 abgeben?\n'
    '* Wie viele Ihrer 30 Punkte wollen Sie an Spieler 2 abgeben?\n'
    '* Wie viele Ihrer 30 Punkte geben Sie tatsächlich an Spieler 2 ab?',
]
S1_ITEMS = {'should_trust': 'Wie viele Ihrer 30 Punkte sollten Sie abgeben?',
            'want_trust': 'Wie viele Ihrer 30 Punkte wollen Sie abgeben?',
            'do_trust': 'Wie viele Ihrer 30 Punkte geben Sie tatsächlich ab?'}

# ---- Study 2 (euros, panel) ---------------------------------------------------------------------------------------
# From the survey itself (SoSci print view of 16.07.2015, original_data/survey_study2_sosci.pdf, sent by Isabel
# Thielmann on 2 December 2026), which holds both game orders. It differs in places from the cleaned-up OSF materials
# (e.g. it names the panel provider Respondi and has two notes on the decision screen), so Study 2 uses the survey.
# The screen headings ("Entscheidungsaufgabe 1/2") are replaced by the part labels (rule 5).
_TG_RULES = [
    'Zunächst bekommen Sie einen Geldbetrag von 3,00€ gutgeschrieben.\n'
    'Sie haben die Möglichkeit, einen beliebigen Betrag dieser 3,00€ an Spieler 2 abzugeben. Der von Ihnen '
    'abgegebene Betrag wird von uns verdreifacht und Spieler 2 gutgeschrieben. Spieler 2 hat dann die Möglichkeit, '
    'Ihnen einen beliebigen Anteil dieses Geldes zurückzugeben. Das heißt, Spieler 2 kann Ihnen einen beliebigen '
    'Betrag zwischen 0,00€ und dem verdreifachten Betrag, den Sie abgegeben haben (maximal 3 x 3,00€ = 9,00€), '
    'zurückzahlen.',
    'Demnach setzt sich Ihr Zusatzgewinn wie folgt zusammen:\n'
    'Ihr Startguthaben von 3,00€\n'
    '− an Spieler 2 abgegebener Betrag\n'
    '+ von Spieler 2 zurückgegebener Betrag',
    'Hier ein Beispiel:\n'
    'Nehmen wir an, Sie geben 2,00€ von Ihren 3,00€ an Spieler 2 ab (und behalten 1,00€ Ihres Startguthabens). '
    'Spieler 2 erhält somit 3 x 2,00€ = 6,00€, die er/sie beliebig zwischen Ihnen und sich selbst aufteilen kann.\n'
    'Entscheidet Spieler 2 beispielsweise, 3,00€ der 6,00€ an Sie zurückzugeben (und 3,00€ für sich selbst zu '
    'behalten), bekommen Sie insgesamt 4,00€ ausgezahlt (1,00€ Restbetrag Ihres Startguthabens + 3,00€ von Spieler 2).',
]
S2_TG_FIRST = [
    'In dieser Aufgabe geht es um eine Austauschsituation mit einer fremden Person, die ebenfalls an dieser Studie '
    'teilnimmt und die Ihnen zufällig zugeteilt wird. Die Person ist Ihnen unbekannt und Sie werden ihm/ihr auch '
    'nicht wissentlich begegnen.',
    'Ihnen wurde für diese Aufgabe zufällig die Rolle von Spieler 1 zugeordnet. Die Ihnen zugeteilte Person nimmt die '
    'Rolle von Spieler 2 ein.\n'
    'Ihre Entscheidung und die Entscheidung von Spieler 2 beeinflussen den Zusatzgewinn, den Sie und Spieler 2 '
    'zusätzlich zur üblichen Teilnahmevergütung durch Respondi erhalten werden.',
] + _TG_RULES
S2_TG_SECOND = [
    'In dieser Aufgabe geht es erneut um eine Austauschsituation mit einer fremden Person, die ebenfalls an dieser '
    'Studie teilnimmt und die Ihnen zufällig zugeteilt wird. Es handelt sich dabei um eine andere Person als in der '
    'bereits bearbeiteten Austauschsituation (Entscheidungsaufgabe 1). Auch diese Person ist Ihnen unbekannt und Sie '
    'werden ihm/ihr nicht wissentlich begegnen.',
    'Ihnen wurde für diese Aufgabe zufällig die Rolle von Spieler 1 zugeordnet. Die Ihnen zugeteilte Person nimmt die '
    'Rolle von Spieler 2 ein.\n'
    'Ihre Entscheidung und die Entscheidung von Spieler 2 beeinflussen erneut den Zusatzgewinn, den Sie und Spieler 2 '
    'zusätzlich zur üblichen Teilnahmevergütung durch Respondi erhalten werden.',
] + _TG_RULES
S2_TG_DECISION = [
    'Hier nochmal ein Überblick:\n'
    '* Sie bekommen 3,00€.\n'
    '* Sie können einen beliebigen Betrag Ihrer 3,00€ an Spieler 2 abgeben.\n'
    '* Der von Ihnen abgegebene Betrag wird verdreifacht und an Spieler 2 weitergegeben.\n'
    '* Spieler 2 kann einen beliebigen Anteil des verdreifachten Betrags an Sie zurückgeben.',
    'Beachten Sie, dass Spieler 2 für jeden möglichen Betrag, den Sie abgeben können, angibt, wie viel er/sie an Sie '
    'zurückgeben möchte. Das heißt, Spieler 2 trifft seine/ihre Entscheidung bevor er/sie weiß, wie viel Sie '
    'tatsächlich an ihn/sie abgegeben haben.\n'
    'Beachten Sie auch nochmals, dass wir nach Abschluss der Studie eine echte Zuteilung zwischen TeilnehmerInnen '
    'vornehmen werden und Ihre Entscheidung tatsächlich Einfluss auf den Zusatzgewinn einer anderen Person hat.',
    'Ihre Aufgabe\n'
    'Manchmal führt das, was Personen tun sollten und das, was Personen tun wollen, zu gleichen Entscheidungen, '
    'manchmal aber auch zu unterschiedlichen Entscheidungen. Deshalb möchten wir Sie bitten, sich nun Folgendes zu '
    'überlegen:\n'
    '* Was denken Sie, wie viel Ihrer 3,00€ sollten Sie an Spieler 2 abgeben?\n'
    '* Wie viel Ihrer 3,00€ wollen Sie an Spieler 2 abgeben?\n'
    '* Wie viel Ihrer 3,00€ geben Sie tatsächlich an Spieler 2 ab?\n'
    'Beachten Sie: Ihr Zusatzgewinn und der Zusatzgewinn von Spieler 2 wird ausschließlich durch Ihre Antwort auf '
    'diese letzte Frage beeinflusst.',
]
S2_ITEMS = {'should_trust': 'Wie viel Ihrer 3,00€ sollten Sie abgeben?',
            'want_trust': 'Wie viel Ihrer 3,00€ wollen Sie abgeben?',
            'do_trust': 'Wie viel Ihrer 3,00€ geben Sie tatsächlich ab?'}
_DG_RULES = [
    'Ihnen wurde für diese Aufgabe zufällig die Rolle des Zuteilers zugeordnet.\n'
    'Der Andere nimmt die Rolle des Empfängers ein.',
    'Zunächst erhalten Sie einen Geldbetrag in Höhe von 3,00€.\n'
    'Sie können Ihre 3,00€ nach Belieben zwischen sich selbst und dem Anderen aufteilen. Das heißt, Sie können frei '
    'entscheiden, wie viel der Ihnen verfügbaren 3,00€ Sie für sich behalten möchten (und später als Zusatzgewinn '
    'erhalten) und wie viel Sie an den Anderen abgeben wollen. Es ist garantiert, dass der von Ihnen abgegebene '
    'Betrag einem Teilnehmer dieser Studie ausgezahlt wird.',
]
S2_DG_FIRST = [
    'In dieser Aufgabe geht es um eine Austauschsituation mit einer fremden Person, die ebenfalls an dieser Studie '
    'teilnimmt und die wir im Folgenden einfach "der Andere" nennen werden (bitte beachten Sie, dass wir damit sowohl '
    'die männliche, als auch die weibliche Form meinen; der Andere kann also ein Mann oder eine Frau sein). Der '
    'Andere wird Ihnen zufällig zugeteilt. Er ist Ihnen unbekannt und Sie werden ihm auch nicht wissentlich begegnen.\n'
    'Ihre Entscheidung in dieser Aufgabe beeinflusst den Zusatzgewinn, den Sie und der Andere zusätzlich zur '
    'üblichen Vergütung für die Teilnahme durch Respondi erhalten.',
] + _DG_RULES
S2_DG_SECOND = [
    'In dieser Aufgabe geht es erneut um eine Austauschsituation mit einer fremden Person, die ebenfalls an dieser '
    'Studie teilnimmt, und die wir im Folgenden einfach "der Andere" nennen werden (bitte beachten Sie, dass wir damit '
    'sowohl die männliche, als auch die weibliche Form meinen; der Andere kann also ein Mann oder eine Frau sein). Bei '
    'dem Anderen handelt es sich um eine andere Person als in der bereits bearbeiteten Austauschsituation '
    '(Entscheidungsaufgabe 1). Auch der Andere ist Ihnen unbekannt und Sie werden ihm nicht wissentlich begegnen.\n'
    'Ihre Entscheidung in dieser Aufgabe beeinflusst erneut den Zusatzgewinn, den Sie und der Andere zusätzlich zur '
    'üblichen Vergütung für die Teilnahme durch Respondi erhalten.',
] + _DG_RULES
S2_DICTATOR_ITEM = 'Ihre Entscheidung\nWie viel der Ihnen verfügbaren 3,00€ möchten Sie an den Anderen abgeben?'

STUDIES = {
    'exp1': {'prefix': 'TN1', 'source': 'data_study1.csv', 'unit': 'Punkte', 'items': S1_ITEMS,
             'preamble': S1_INCENTIVE + S1_SCREEN1 + S1_SCREEN2},
    'exp2': {'prefix': 'TN2', 'source': 'data_study2.csv', 'unit': '€', 'items': S2_ITEMS,
             'preamble': None},
}


def unit_text(value, unit):
    return f'{value} Punkte' if unit == 'Punkte' else f'{value}€'


def trust_first(rows):
    return rows[0].get('treatment') != 'dictator_first'


def preamble(rows):
    spec = study_of(rows)
    if spec['preamble'] is not None:
        return list(spec['preamble'])
    return S2_TG_FIRST + S2_TG_DECISION if trust_first(rows) else list(S2_DG_FIRST)


def study_of(rows):
    return STUDIES['exp' + rows[0]['participant_id'][2]]


def before(event, previous, rows):
    """The should and want answers on the decision screen, unmarked, just before the transfer; the dictator-game
    instructions before the dictator decision."""
    if event['stage'] == 'send':
        unit = study_of(rows)['unit']
        shown = [f"{r['question']} Ihre Antwort: {unit_text(r['response'], unit)}."
                 for r in rows if r['stage'] in SHOWN]
        return shown if trust_first(rows) else S2_TG_SECOND + S2_TG_DECISION + shown
    if event['stage'] == 'dictator':
        return list(S2_DG_SECOND) if trust_first(rows) else []
    return []


def sentences(unit):
    return {'send': lambda r: f"Sie geben {shared.mark(r['response'])} {'Punkte' if unit == 'Punkte' else '€'} ab."
            .replace(' €', '€'),
            'dictator': lambda r: f"Sie geben {shared.mark(r['response'])}€ an den Anderen ab."}


def validate(rows):
    game = [r['stage'] for r in rows if r['response_order'] != '']
    if game not in (['send'], ['send', 'dictator'], ['dictator', 'send']):
        raise ValueError('The transfer and (Study 2) the dictator allocation, in either order')


def fields(rows):
    unit = study_of(rows)['unit']
    return {'norm_preference': [dict(shared.item(r), kind=r['stage']) for r in rows if r['stage'] in SHOWN],
            'unit': 'points' if unit == 'Punkte' else 'euros'}


def metadata(rows):
    exp1 = rows[0]['participant_id'].startswith('TN1')
    out = {'session_designation': 'full decision part of the online study (questionnaires before it not converted)',
           'text_contents': ('incentive information, trust game instructions, should/want answers and the transfer'
                             if exp1 else 'trust game instructions, should/want answers and the transfer, dictator '
                             'game instructions and allocation'),
           'language': 'de',
           'incentive_type': ('real (points; the top 25% by points win a 10€ voucher)' if exp1
                              else 'real (bonus money paid by the panel provider)'),
           'economic_choices': sum(1 for r in rows if r['response_order'] != ''),
           'supervised_targets': 'game responses (trust transfer; Study 2 also the dictator allocation)',
           'shown_unmarked': 'the should and want answers given on the decision screen before the transfer',
           'omissions': ['welcome, consent and demographic pages',
                         'notes in italics in the materials (not shown to participants)' if exp1
                         else 'page navigation ("Wenn Sie ... wählen Sie bitte "weiter".")',
                         'the dropdown lists (5-point or 0,50€ steps)'],
           'worded_by_us': ['"Ihre Antwort: ..." after the should and want questions', 'the response sentences',
                            'amounts with a decimal comma (1,50€), as the instructions write amounts'],
           'data_redistribution_permission': 'OSF project 7zp4v, CC BY 4.0'}
    if not exp1:
        out['game_order'] = ('trust game first, then dictator game' if trust_first(rows)
                             else 'dictator game first, then trust game')
        out['wording_source'] = 'the Study 2 survey (SoSci print view), sent by the authors in December 2026'
    return out


def study(rows):
    unit = study_of(rows)['unit']
    return shared.Study(experiment=EXPERIMENT, preamble=shared.parts_preamble(preamble, 'Teil {}'),   # rule 5: Teil 1/2 in Study 2
                        before=shared.with_parts(before, 'Teil {}', first_in_preamble=True), sentences=sentences(unit),
                        question_sep={'send': ' ', 'dictator': '\n\n'}, shown_stages=SHOWN,
                        validate=validate, fields=fields, metadata=metadata)


def build_records():
    records = []
    for exp in STUDIES:
        records += shared.build(HERE / 'processed_data' / f'{exp}.csv', study)
    return records


def generate():
    return shared.write_zip(HERE, build_records())
