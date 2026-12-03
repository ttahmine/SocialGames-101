"""Clemens, Siol, Grigoryan, Glöckner & Dorrough (2026), "Prosociality in times of war", Study 2 (OSF c4xhy):
eight incentivized dictator games with partners who differ in nationality (Germany, Serbia) and in their position
on Europe's weapon deliveries to Ukraine or on Europe's sanctions against Russia. The shared rules and the record
format are in scripts/render_prompts.py. Standard library only; never trains a model.

German participants saw the survey in German, Serbian participants in Serbian (Latin script). The wording below
is transcribed from the two print versions in original_data/print/, which are screenshots (no text layer):
the German print is an export of the Qualtrics survey, the Serbian print a recorded live run. Each paragraph was
read from the page images and checked against them. Only the answer label before each marker ("abgegebene
Taler:", "predati taliri:", the slider's own label with a colon) is formatted by us.

ORDER ASSUMED. The shared data store every participant's eight games in one order (partner groups 1-8), which is
also the order of the German print; the Serbian live run shows another order, so the games were shown in random
order, which is not recorded. The text uses groups 1-8 in turn. The two opinion questions are printed in the
German print's order (weapon deliveries, then sanctions); the Serbian run shows them the other way round.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import mark

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'clemens2026_dictator_war_study2'
EXPERIMENTS = {'exp1.csv': EXPERIMENT}
FIELDS = standard_fields(['participant_id', 'participant_type', 'session_status', 'role', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'age', 'gender'])
TEXT_STAGES = ('dictator',)
SHOWN_STAGES = ('nationality', 'opinion')
LANGUAGE = {'Germany': 'de', 'Serbia': 'sr'}

# The questions answered before the games (shown unmarked, since the partner descriptions refer to them).
NATIONALITY = {
    'de': ('Bitte geben Sie an, aus welchem Land Sie kommen:', {'Germany': 'aus Deutschland', 'Serbia': 'aus Serbien'}),
    'sr': ('Navedite iz koje ste zemlje:', {'Germany': 'iz Nemačke', 'Serbia': 'iz Srbije'}),
}
OPINION = {
    'de': ('Mit welcher dieser Personengruppen identifizieren Sie sich eher?', {
        'weapons': {'pro': 'Personen, die Europas Waffenlieferungen an die Ukraine befürworten',
                    'contra': 'Personen, die Europas Waffenlieferungen an die Ukraine ablehnen'},
        'sanctions': {'pro': 'Personen, die Europas wirtschaftliche Sanktionen gegen Russland befürworten',
                      'contra': 'Personen, die Europas wirtschaftliche Sanktionen gegen Russland ablehnen'}}),
    'sr': ('Sa kojom od ovih grupa se više identifikujete?', {
        'weapons': {'pro': 'Licima koja zagovaraju evropske isporuke oružja Ukrajini',
                    'contra': 'Licima koja odbijaju evropske isporuke oružja Ukrajini'},
        'sanctions': {'pro': 'Licima koja zagovaraju evropske ekonomske sankcije protiv Rusije',
                      'contra': 'Licima koji se protive evropskim ekonomskim sankcijama protiv Rusije'}}),
}

INSTRUCTIONS = {
    'de': [
        'Im Folgenden werden Sie einige Entscheidungssituationen durchlaufen. Ihre Entscheidungen können reale '
        'Auswirkungen auf Ihre Bonuszahlung für die Studienteilnahme haben.',
        'Bei diesen Entscheidungssituationen gibt es zwei mögliche Rollen: Rolle A und Rolle B. Die Person, die '
        'Rolle A übernimmt, hat die Möglichkeit, 100 Taler zwischen sich und der Person in Rolle B aufzuteilen.',
        'Die Person in Rolle A kann zwischen 0 und 100 Taler an die Person in Rolle B transferieren.\n'
        'Die Person in Rolle B erhält zwischen 0 und 100 Taler, die von der Person in Rolle A transferiert wurden.',
        'Ein Taler entspricht dabei 0,5 Cent. 100 Taler entsprechen also 50 Cent. Am Ende der Studie werden wir '
        'auslosen, ob für Ihre Bonuszahlung Entscheidungen in der Rolle A oder in der Rolle B relevant sind. Sie '
        'können bis zu 50 Cent als Bonuszahlung für Ihre Teilnahme erhalten.',
        'Hinweis Bonuszahlung\n'
        'In den folgenden Entscheidungssituationen interagieren Sie mit verschiedenen Teilnehmer*innen aus dieser '
        'Studie. Nach Ihrer Teilnahme wird Ihnen ein*e zufällige*r andere*r Studienteilnehmer*in zugeordnet. '
        'Zwischen Ihnen und dieser anderen Person wird eine Entscheidungssituation zufällig ausgewählt und als '
        'Bonus ausgezahlt. Weiterhin wird zufällig ausgewählt, ob Sie in dieser Entscheidungssituation die Person '
        'in Rolle A oder die Person in Rolle B sind. Je nachdem bestimmen dann entweder Ihre Entscheidung oder die '
        'Entscheidung der anderen Teilnehmer*in die Bonuszahlung.\n'
        'Das bedeutet, dass Ihre Entscheidungen Auswirkungen auf Ihre Bonuszahlung haben können. Entscheiden Sie '
        'sich daher bitte so, wie Sie es im echten Leben tun würden.',
        'Sie übernehmen Rolle A in allen folgenden Entscheidungssituationen.\n'
        'Je weniger Taler Sie der Person in Rolle B transferieren, desto mehr Taler behalten Sie selbst. Je mehr '
        'Taler Sie der Person in Rolle B transferieren, desto weniger Taler behalten Sie dementsprechend für sich.',
        'Hier zwei Beispiele zur Verdeutlichung der Entscheidungssituation:\n'
        'Sie als Person in Rolle A verfügen über 100 Taler, von welchen Sie (in Zehner-Schritten) eine beliebige '
        'Anzahl zwischen 0 und 100 Talern an die Person in Rolle B transferieren können.',
        'Im folgenden Fall behalten Sie 80 Taler für sich (= 100-20) und die Person in Rolle B erhält 20 Taler:',
        'Im folgenden Fall behalten Sie 20 Taler für sich (= 100-80) und die Person in Rolle B erhält 80 Taler:',
        'Nun folgen Ihre Entscheidungen. Sie können in jeder Entscheidungssituation 100 Taler zwischen sich selbst '
        'und der Person in Rolle B aufteilen. Bitte denken Sie daran, dass Ihre Entscheidungen die Bonuszahlungen '
        'von Ihnen und von der Person in Rolle B beeinflussen können.',
    ],
    'sr': [
        'U nastavku ćete proći kroz neke situacije odlučivanja. Vaše odluke mogu imati realan uticaj na vaš bonus '
        'za učešće u studiji.',
        'U ovim situacijama donošenja odluka postoje dve moguće uloge: uloga A i uloga B. Osoba koja preuzima '
        'ulogu A ima mogućnost da podeli 100 talira između sebe i osobe u ulozi B.',
        'Osoba u ulozi A može preneti između 0 i 100 talira na osobu u ulozi B.\n'
        'Osoba u ulozi B dobija između 0 i 100 talira koje je prenela osoba u ulozi A.',
        'Jedan talir odgovara 0,5 centi. 100 talira je stoga 50 centi. Na kraju studije ćemo izvući žreb kako '
        'bismo utvrdili da li su odluke u ulozi A ili ulozi B relevantne za vašu isplatu bonusa. Možete da '
        'dobijete do 50 centi kao bonus za svoje učešće.',
        'Napomena o bonusu\n'
        'U sledećim situacijama odlučivanja ćete komunicirati sa različitim učesnicima iz ove studije. Nakon vašeg '
        'učešća biće vam nasumično dodeljen drugi učesnik studije. Između vas i ove druge osobe nasumično će biti '
        'izabrana situacija donošenja odluke i isplaćuje se kao bonus. Pored toga, nasumično se bira da li ste vi '
        'osoba u ulozi A ili osoba u ulozi B u ovoj situaciji odlučivanja. Zavisno od toga zatim ili vaša odluka '
        'ili odluka drugih učesnika određuje isplatu bonusa.\n'
        'To znači da vaše odluke mogu uticati na vaš bonus. Zato vas molimo da odlučujete kako biste to radili u '
        'stvarnom životu.',
        'Preuzimate ulogu A u svim sledećim situacijama odlučivanja.\n'
        'Što manje talira prenesete na osobu u ulozi B, to više talira zadržavate za sebe. Što više talira '
        'prenesete na osobu u ulozi B, to ćete manje talira zadržati za sebe.',
        'Evo dva primera koji ilustruju situaciju odlučivanja:\n'
        'Vi kao osoba u ulozi A imate 100 talira, od kojih (u koracima po deset) možete preneti bilo koji broj '
        'između 0 i 100 talira osobi u ulozi B.',
        'U sledećem slučaju zadržavate 80 talira za sebe (= 100-20), a osoba u ulozi B dobija 20 talira:',
        'U sledećem slučaju zadržavate 20 talira za sebe (= 100-80), a osoba u ulozi B dobija 80 talira:',
        'Sada slede vaše odluke. U bilo kojoj situaciji odlučivanja možete podeliti 100 talira između sebe i osobe '
        'u ulozi B. Imajte na umu da vaše odluke mogu uticati na vaš bonus i osobe u ulozi B.',
    ],
}

# Partner groups 1-8 (codebook "group"): nationality, issue, position.
GROUPS = {1: ('Germany', 'weapons', 'pro'), 2: ('Germany', 'weapons', 'contra'), 3: ('Serbia', 'weapons', 'pro'),
          4: ('Serbia', 'weapons', 'contra'), 5: ('Germany', 'sanctions', 'pro'),
          6: ('Germany', 'sanctions', 'contra'), 7: ('Serbia', 'sanctions', 'pro'),
          8: ('Serbia', 'sanctions', 'contra')}
PARTNER = {
    'de': ('Die Person in Rolle B kommt aus {country} und gehört der Personengruppe an, die {position}.',
           {'Germany': 'Deutschland', 'Serbia': 'Serbien'},
           {('weapons', 'pro'): 'die Waffenlieferungen aus Europa an die Ukraine befürwortet',
            ('weapons', 'contra'): 'die Waffenlieferungen aus Europa an die Ukraine ablehnt',
            ('sanctions', 'pro'): 'Europas wirtschaftliche Sanktionen gegen Russland befürwortet',
            ('sanctions', 'contra'): 'Europas wirtschaftliche Sanktionen gegen Russland ablehnt'}),
    'sr': ('Osoba u ulozi B dolazi iz {country} i pripada grupi ljudi koji {position}.',
           {'Germany': 'Nemačke', 'Serbia': 'Srbije'},
           {('weapons', 'pro'): 'zagovaraju snabdevanje oružjem iz Evrope za Ukrajinu',
            ('weapons', 'contra'): 'odbijaju snabdevanje oružjem iz Evrope za Ukrajinu',
            ('sanctions', 'pro'): 'zagovaraju ekonomske sankcije Evrope protiv Rusije',
            ('sanctions', 'contra'): 'odbijaju ekonomske sankcije Evrope protiv Rusije'}),
}
TRANSFER_QUESTION = {'de': 'Bitte transferieren Sie einen Betrag zwischen 0 und 100 Talern an die Person in Rolle B.',
                     'sr': 'Prenesite iznos između 0 i 100 talira osobi u ulozi B.'}
SLIDER_LABEL = {'de': 'abgegebene Taler', 'sr': 'predati taliri'}


def language(rows):
    return LANGUAGE[rows[0]['participant_type'].split('=', 1)[1]]


def partner_text(lang, group):
    template, countries, positions = PARTNER[lang]
    country, issue, position = GROUPS[group]
    return template.format(country=countries[country], position=positions[(issue, position)])


def in_prompt_text(row):
    return row['stage'] in TEXT_STAGES


def preamble(rows):
    shown = [f"{r['question']} {r['response']}" for r in rows if r['stage'] in SHOWN_STAGES]
    return shown + INSTRUCTIONS[language(rows)]


def before(event, previous, rows):
    return [partner_text(language(rows), int(event['game']))]


def validate(rows):
    game = [r for r in rows if r['response_order'] != '']
    if [r['game'] for r in game] != [str(g) for g in GROUPS]:
        raise ValueError('Eight dictator games, partner groups 1-8 in the assumed order')


def fields(rows):
    return {'opinions': [{'question': r['question'], 'options': r['response_set'], 'answer': r['response']}
                         for r in rows if r['stage'] in SHOWN_STAGES]}


OMISSIONS = [
    'consent and data protection information',
    'gender, age and the question whether the participant knows about Russia\'s military actions in Ukraine '
    '(background fields; all answered yes)',
    'the two example sliders after "... erhält 20 Taler:" / "... dobija 20 talira:" and "... 80 Taler:" / '
    '"... 80 talira:" (images of a slider set to 20 and to 80)',
    'the identity questionnaire (centrality and strength of national, European and opinion-group identities), '
    'shown before or after the games (the Serbian live run shows it before, the German print after; not recorded), '
    'and the closing ratings of how moral and how emotional the two issues are: in the shared data only',
]


def metadata(rows):
    lang = language(rows)
    return {'session_designation': 'full session',
            'text_contents': 'nationality and the two opinion questions with the participant\'s answers, the '
                             'dictator game instructions, and eight transfers to partners described by '
                             'nationality and position on weapon deliveries to Ukraine or sanctions against Russia',
            'language': lang, 'incentive_type': 'real', 'economic_choices': len(GROUPS),
            'supervised_targets': 'eight dictator transfers (0-100 Taler in steps of 10)',
            'decision_order': 'ORDER ASSUMED: the eight games were shown in random order, not recorded; the text '
                              'uses partner groups 1-8 (the German print\'s order). The two opinion questions '
                              'are printed weapon deliveries first, as in the German print.',
            'source_text': 'transcribed from screenshots ('
                           + ('German survey print' if lang == 'de' else 'Serbian live-run print') + ')',
            'worded_by_us': [f'the colon after the slider label "{SLIDER_LABEL[lang]}" before each transfer'],
            'omissions': list(OMISSIONS),
            'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}


def study(rows):
    lang = language(rows)
    return shared.Study(experiment=EXPERIMENT, preamble=preamble, before=before,
                        sentences={'dictator': lambda r: f"{SLIDER_LABEL[lang]}: {mark(r['response'])}"},
                        question_sep={'dictator': '\n\n'}, validate=validate, fields=fields, metadata=metadata,
                        shown_stages=SHOWN_STAGES)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study)


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    generate()
