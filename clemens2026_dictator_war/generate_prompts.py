"""Clemens, Siol, Grigoryan, Glöckner & Dorrough (2026), "Prosociality in times of war" (OSF c4xhy). Studies 1 and 3
are further below; first Study 2 (exp1.csv):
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
import html
import json
from pathlib import Path
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import mark

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'clemens2026_dictator_war_study2'
EXPERIMENTS = {'exp1.csv': EXPERIMENT, 'exp2.csv': 'clemens2026_dictator_war_study1',
               'exp3.csv': 'clemens2026_dictator_war_study3'}
FIELDS = standard_fields(['participant_id', 'participant_type', 'session_status', 'treatment', 'role', 'game',
                          'stage', 'response_order', 'partner_type', 'question_id', 'question', 'response_set',
                          'response', 'age', 'gender'])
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


ANSWER_LABEL = {'de': 'Ihre Antwort', 'sr': 'Vaš odgovor'}   # worded by us
S1_ROUND = {'de': 'Runde {}', 'sr': 'Krug {}'}   # round headings, worded by us from the instructions


def shown_with_options(row, label):
    """A shown (unmarked) answer: the question, its options one per line in the order shown, then the answer."""
    options = '\n'.join(f'- {o}' for o in row['response_set'].split(' | '))
    return f"{row['question']}\n{options}\n{label}: {row['response']}"


def preamble(rows):
    shown = [shown_with_options(r, ANSWER_LABEL[language(rows)]) for r in rows if r['stage'] in SHOWN_STAGES]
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
            'worded_by_us': [f'the colon after the slider label "{SLIDER_LABEL[lang]}" before each transfer',
                             f'the label "{ANSWER_LABEL[lang]}:" before the answer to the nationality and opinion '
                             'questions, whose options are listed one per line'],
            'omissions': list(OMISSIONS),
            'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}


def study(rows):
    lang = language(rows)
    return shared.Study(experiment=EXPERIMENT, preamble=preamble, before=before,
                        sentences={'dictator': lambda r: f"{SLIDER_LABEL[lang]}: {mark(r['response'])}"},
                        question_sep={'dictator': '\n\n'}, validate=validate, fields=fields, metadata=metadata,
                        shown_stages=SHOWN_STAGES)


# ---------------------------------------------------------------------------------------------------------------
# Study 1 (exp2.csv): six hypothetical dictator games, Germany and Serbia, 2023. The partner is from Russia,
# Germany or Serbia and holds Russia's military actions in Ukraine to be justified or unjustified. The wording is
# transcribed from the two print versions in original_data/print/ (screenshots: the German print is an export of
# the Qualtrics survey, the Serbian print a recorded live run). The German game screens are also checked against
# the question labels of the authors' raw export. The game order is RECORDED (original_data/display_order_study1.csv).

STUDY1 = 'clemens2026_dictator_war_study1'
S1_GROUPS = {1: ('Russia', 'pro'), 2: ('Russia', 'contra'), 3: ('Germany', 'pro'), 4: ('Germany', 'contra'),
             5: ('Serbia', 'pro'), 6: ('Serbia', 'contra')}          # codebook "group" 1-6
S1_BLOCKS = {'Pro_Russian': 1, 'Contra_Russian': 2, 'Pro_German': 3, 'Contra_German': 4, 'Pro_Serbian': 5,
             'Contra_Serbian': 6}                                    # Qualtrics block names in DictatorGame_DO
S1_NATIONALITY = {
    'de': ('Bitte geben Sie an, aus welchem Land Sie kommen:',
           {'Germany': 'aus Deutschland', 'Serbia': 'aus Serbien', 'other': 'aus einem anderen Land'}),
    'sr': ('Molimo vas da navedete iz koje ste zemlje:',
           {'Germany': 'iz Nemačke', 'Serbia': 'iz Srbije', 'other': 'iz druge zemlje'}),
}
S1_OPINION = {
    'de': ('Bitte geben Sie an, welcher dieser Positionen Sie eher zustimmen würden:',
           {'pro': 'Russlands militärische Handlungen in der Ukraine sind gerechtfertigt',
            'contra': 'Russlands militärische Handlungen in der Ukraine sind ungerechtfertigt'}),
    'sr': ('Molimo vas da navedete sa kojim stavom biste više bili saglasni:',
           {'pro': 'Ruske vojne radnje u Ukrajini su opravdane.',
            'contra': 'Ruske vojne radnje u Ukrajini su neopravdane.'}),
}
S1_INSTRUCTIONS = {
    'de': [
        'Im Folgenden werden Sie an einem hypothetischen Entscheidungsspiel teilnehmen. Ihre Entscheidungen haben '
        'keinerlei Auswirkungen auf Ihre reale Auszahlung für die Studienteilnahme. Aber bitte entscheiden Sie so, '
        'als würde es sich in der Situation um reales Geld handeln.',
        'Bei diesem Spiel gibt es zwei mögliche Rollen: Rolle A und Rolle B. Die Person, die Rolle A spielt, hat '
        'die Möglichkeit, 100 Taler zwischen sich und der Person in Rolle B aufzuteilen.',
        'Die Person in Rolle A kann zwischen 0 und 100 Taler an die Person in Rolle B transferieren.\n'
        'Die Person in Rolle B erhält zwischen 0 und 100 Taler, die von der Person in Rolle A transferiert wurden.',
        'Stellen Sie sich bitte vor, dass 10 Taler einem Euro entsprechen. 100 Taler entsprächen also 10 Euro.',
        'Sie übernehmen Rolle A in allen folgenden Entscheidungssituationen.\n'
        'Je weniger Taler Sie der Person in Rolle B transferieren, desto mehr Taler behalten Sie selbst. Je mehr '
        'Taler Sie der Person in Rolle B transferieren, desto weniger Taler behalten Sie dementsprechend für sich.',
        'Rolle B ist in diesem Fall ein hypothetisches Gegenüber, das sich über die Entscheidungsrunden hinweg '
        'verändert. Bitte stellen Sie sich Rolle B so vor wie in der jeweiligen Entscheidungssituation beschrieben.',
        'Hier zwei Beispiele zur Verdeutlichung der Entscheidungssituation:\n'
        'Sie als Spieler*in in Rolle A verfügen über 100 Taler, von welchen Sie (in Zehner-Schritten) eine '
        'beliebige Anzahl zwischen 0 und 100 Talern an die Person in Rolle B transferieren können.',
        'Im folgenden Fall behalten Sie 80 Taler für sich (= 100-20) und Rolle B 20 Taler:',
        'Im folgenden Fall behalten Sie 20 Taler für sich (= 100-80) und Rolle B 80 Taler:',
        'Nun folgen Ihre Entscheidungen. Sie können in jeder Entscheidung 100 Taler zwischen Ihnen und der Person '
        'in Rolle B aufteilen.',
    ],
    'sr': [
        'U nastavku ćete učestvovati u hipotetičnoj igri odlučivanja. Vaše odluke nemaju nikakav uticaj na stvarnu '
        'isplatu vaše naknade za učešće u studiji. Međutim, molimo vas da odluke donosite kao da se u datim '
        'situacijama radi o stvarnom novcu.',
        'U ovoj igri postoje dve različite uloge: uloga A i uloga B. Osoba koja igra ulogu A ima mogućnost da '
        'podeli 100 talira između sebe i osobe u ulozi B.',
        'Osoba u ulozi A može osobi u ulozi B da prenese između 0 i 100 talira.\n'
        'Osoba u ulozi B dobija između 0 i 100 talira čiji je prenos izvršila osoba A.',
        'Zamislite da 10 talira odgovara jednom evru. Dakle, 100 talira odgovaraju vrednosti od 10 evra.',
        'Vi ste u ulozi A u svim sledećim situacijama odlučivanja.\n'
        'Što manje talira prenesete osobi u ulozi B, utoliko više talira zadržavate za sebe. Što više talira '
        'prenesete osobi u ulozi B, utoliko manje talira zadržavate za sebe.',
        'Uloga B je u tom slučaju hipotetična druga osoba koja se menja od kruga do kruga donošenja odluka. Molimo '
        'vas da zamislite ulogu B onako kako je opisano u datoj situaciji odlučivanja.',
        'Ovde imamo dva primera koji ilustruju situaciju odlučivanja:\n'
        'Vi kao igrač/igračica u ulozi A raspolažete sa 100 talira, od kojih možete (u deseticama) osobi u ulozi B '
        'preneti bilo koji iznos između 0 i 100 talira.',
        'U sledećem slučaju vi zadržavate 80 talira za sebe (= 100-20), a uloga B dobija 20 talira:',
        'U sledećem slučaju vi zadržavate 20 talira za sebe (= 100-80), a uloga B dobija 80 talira:',
        'Sada slede vaše odluke. U svakoj odluci možete da podelite 100 talira između sebe i osobe u ulozi B.',
    ],
}
S1_PARTNER = {
    'de': ('Stellen Sie sich nun vor, die Person in Rolle B ist {country} und hält Russlands militärische '
           'Handlungen in der Ukraine für {position}.',
           {'Russia': 'aus Russland', 'Germany': 'aus Deutschland', 'Serbia': 'aus Serbien'},
           {'pro': 'gerechtfertigt', 'contra': 'ungerechtfertigt'}),
    'sr': ('Sada zamislite da je osoba u ulozi B {country} i da ruske vojne radnje u Ukrajini smatra {position}.',
           {'Russia': 'iz Rusije', 'Germany': 'iz Nemačke', 'Serbia': 'iz Srbije'},
           {'pro': 'opravdanim', 'contra': 'neopravdanim'}),
}
S1_KEEP = {'de': '(Sie behalten jeden Taler, den Sie nicht abgeben, für sich.)',
           'sr': '(Svaki talir kog ne prenesete zadržavate za sebe.)'}
S1_TRANSFER = {'de': 'Bitte transferieren Sie einen Betrag zwischen 0 und 100 Talern an Rolle B.',
               'sr': 'Molimo vas da prenesete iznos između 0 i 100 talira ulozi B.'}
# The Serbian live run shows one game screen with other words (partner from Russia, justified).
S1_TRANSFER_SR_RUSSIA_PRO = 'Molimo vas da izvršite prenos iznosa između 0 i 100 talira ulozi B.'
S1_LANGUAGE = {'DE': 'de', 'SR': 'sr'}                              # Qualtrics UserLanguage
S1_IDENTITY = {'DictatorGame|Identity': 'identity_after_games',
               'Identity|DictatorGame': 'identity_before_games'}     # FL_13_DO


def s1_partner_text(lang, group):
    template, countries, positions = S1_PARTNER[lang]
    country, position = S1_GROUPS[group]
    return template.format(country=countries[country], position=positions[position])


def s1_question(lang, group):
    transfer = S1_TRANSFER_SR_RUSSIA_PRO if (lang, group) == ('sr', 1) else S1_TRANSFER[lang]
    return f'{transfer}\n{S1_KEEP[lang]}'


def s1_lang(rows):
    """The survey language, read from the wording of the first question (one German participant answered the
    Serbian version)."""
    return 'de' if rows[0]['question'] == S1_NATIONALITY['de'][0] else 'sr'


def s1_study(rows):
    lang = s1_lang(rows)

    def preamble(rows):
        shown = [shown_with_options(r, ANSWER_LABEL[lang]) for r in rows if r['stage'] in SHOWN_STAGES]
        return shown + S1_INSTRUCTIONS[lang]

    def before(event, previous, rows):
        return [s1_partner_text(lang, int(event['game']))]

    def validate(rows):
        game = [r for r in rows if r['response_order'] != '']
        if sorted(int(r['game']) for r in game) != list(S1_GROUPS):
            raise ValueError('Six dictator games, one with each partner group')

    def fields(rows):
        return {'opinions': [{'question': r['question'], 'options': r['response_set'], 'answer': r['response']}
                             for r in rows if r['stage'] in SHOWN_STAGES]}

    def metadata(rows):
        identity = rows[0]['treatment']
        return {'session_designation': 'full session',
                'text_contents': 'country and position on Russia\'s military actions in Ukraine with the '
                                 'participant\'s answers, the dictator game instructions, and six transfers to '
                                 'partners described by country and position',
                'language': lang, 'incentive_type': 'hypothetical', 'economic_choices': len(S1_GROUPS),
                'supervised_targets': 'six dictator transfers (0-100 Taler in steps of 10)',
                'decision_order': 'RECORDED: the six games in the order shown (Qualtrics display order '
                                  'DictatorGame_DO from the authors\' raw export)',
                'source_text': 'transcribed from screenshots ('
                               + ('German survey print, checked against the raw export\'s question labels'
                                  if lang == 'de' else 'Serbian live-run print') + ')',
                'worded_by_us': [f'the colon after the slider label "{SLIDER_LABEL[lang]}" before each transfer',
                                 f'the label "{ANSWER_LABEL[lang]}:" before the answer to the country and '
                                 'position questions, whose options are listed one per line'],
                'omissions': ['consent and data protection information']
                + (['the section heading "Dictator Game" above the instructions'] if lang == 'de' else [])
                + ['gender, age and the question whether the participant knows about Russia\'s '
                              'military actions in Ukraine (background fields; all answered yes)',
                              'the two example sliders after the two examples (images of a slider set to 20 and '
                              'to 80)',
                              'the identity questionnaire (centrality and strength of national, European and '
                              'opinion-group identities), shown ' + identity.split('_')[1] + ' the games '
                              '(recorded): in the shared data only'],
                'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no '
                                                  'license'}

    # The instructions call the six decisions rounds ("Entscheidungsrunden", "od kruga do kruga"): rule 5.
    rounds = shared.with_rounds(before, S1_ROUND[lang], ('dictator',))
    return shared.Study(experiment=STUDY1, preamble=preamble, before=rounds,
                        sentences={'dictator': lambda r: f"{SLIDER_LABEL[lang]}: {mark(r['response'])}"},
                        question_sep={'dictator': '\n\n'}, validate=validate, fields=fields, metadata=metadata,
                        shown_stages=SHOWN_STAGES)


# ---------------------------------------------------------------------------------------------------------------
# Study 3 (exp3.csv): four incentivized dictator games on the fictional planet Erion, UK (Prolific), 2025. Each
# participant is assigned to the Brown or Purple nation, to a war in which the Greens attack the Blues or the reverse,
# and to the group that holds the attacker's military actions justified or unjustified (2 x 2 x 2). Every screen
# text is read from the authors' Qualtrics file original_data/alien_Study3.qsf (sent by Jasper Siol on 9 December
# 2026; last modified 2025-10-24 02:42, before the first response), converted from HTML to plain text (tags
# removed, line breaks and list items kept, pictures left out) with the condition fields piped in. The game order
# and the order of the check answers are RECORDED (original_data/display_order_study3.csv).

STUDY3 = 'clemens2026_dictator_war_study3'
S3_GROUPS = {1: ('Brown', 'justified'), 2: ('Brown', 'unjustified'), 3: ('Purple', 'justified'),
             4: ('Purple', 'unjustified')}                          # codebook "group" 1-4
S3_BLOCKS = {'Pro_Brown': 1, 'Contra_brown': 2, 'Pro_purple': 3, 'Contra_purple': 4}   # FL_90_DO
S3_GAME_TAG = {1: 'Pro_brown', 2: 'Contra_brown', 3: 'Pro_purple', 4: 'Contra_purple'}  # question export tags
S3_SLIDER = 'transferred Talers'
S3_SHOWN = ('check',)


def s3_plain(markup):
    """Qualtrics HTML -> the text on the screen: line breaks, paragraphs and list items kept, pictures dropped."""
    text = re.sub(r'<img[^>]*>', '', markup.replace('\r', '').replace('\n', ' '))
    text = re.sub(r'<li[^>]*>', '\n- ', text, flags=re.I)
    text = re.sub(r'<br\s*/?>|</div>|</p>|</ul>', '\n', text, flags=re.I)
    text = html.unescape(re.sub(r'<[^>]+>', '', text)).replace('\xa0', ' ')
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in text.split('\n')]
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()


def s3_questions():
    survey = json.loads((HERE / 'original_data' / 'alien_Study3.qsf').read_text(encoding='utf-8'))
    return {e['Payload']['DataExportTag']: e['Payload'] for e in survey['SurveyElements'] if e['Element'] == 'SQ'}


S3_QSF = s3_questions()


# Grammar and second-person fixes to the survey's own wording (PROMPT_RULES.md rule 5), listed in metadata.
S3_FIXES = [('indicate to which group memberships you have been assigned to:',
             'indicate to which group memberships you have been assigned:'),
            ('I am member of the...', 'You are a member of the...'),
            ('I am a member of the group that considers', 'You are a member of the group that considers'),
            ('Imagine, you are a member', 'Imagine you are a member'),
            ('between 0 and 100 Taler to this individual', 'between 0 and 100 Talers to this individual')]


def s3_screen(tag, fields):
    text = s3_plain(S3_QSF[tag]['QuestionText'])
    for old, new in S3_FIXES:
        text = text.replace(old, new)
    text = re.sub(r'\$\{e://Field/([a-z_]+)\}', lambda m: fields[m.group(1)], text)
    if '${' in text:
        raise ValueError(f'Unpiped field in {tag}')
    return text


def s3_fields(rows):
    """The condition fields, from participant_type (own nation, own position) and treatment (attacker)."""
    own = dict(part.split('=') for part in rows[0]['participant_type'].split('; '))
    attacking, attacked = rows[0]['treatment'].split('_attacks_')
    return {'own_nation': own['type_1'], 'own_opinion': own['type_2'], 'attacking_nation': attacking.title(),
            'attacked_nation': attacked.title()}


def s3_correct(rows):
    fields = s3_fields(rows)
    checks = {r['question_id']: r['response'] for r in rows if r['stage'] == 'check'}
    return (checks['group_rep_nation'] == f"{fields['own_nation']} nation"
            and checks['group_rep_opinion'] == fields['own_opinion'])


def s3_question(group, fields):
    return s3_screen(S3_GAME_TAG[group], fields)


def s3_study(rows):
    fields = s3_fields(rows)

    def preamble(rows):
        nation = 'text_brown' if fields['own_nation'] == 'Brown' else 'text_purple'
        position = 'cond_justified' if fields['own_opinion'] == 'justified' else 'cond_unjustified'
        feedback = 'feedback_correct' if s3_correct(rows) else 'feedback_incorrect'
        checks = [shown_with_options(r, 'Your answer') for r in rows if r['stage'] == 'check']
        tags = ['Instructions', 'Example', 'Intro_Erion_1', 'Intro_Erion_2', nation, 'nation_condition_2',
                'Intro_Erion_3', position]
        return ([s3_screen(t, fields) for t in tags] + [s3_screen('intro_group_rep', fields)] + checks
                + [s3_screen(feedback, fields), s3_screen('Intro_Decisions', fields)])

    def validate(rows):
        game = [r for r in rows if r['response_order'] != '']
        if sorted(int(r['game']) for r in game) != list(S3_GROUPS):
            raise ValueError('Four dictator games, one with each partner group')

    def s3_fields_out(rows):
        return {'checks': [{'question': r['question'], 'options': r['response_set'], 'answer': r['response']}
                           for r in rows if r['stage'] == 'check'],
                'ratings': [{'question': r['question'], 'options': r['response_set'], 'answer': r['response']}
                            for r in rows if r['stage'] == 'rating']}

    def metadata(rows):
        return {'session_designation': 'full session',
                'text_contents': 'the dictator game instructions, the story of planet Erion and its conflict, the '
                                 'position page, the group check with the participant\'s answers and the feedback, '
                                 'and four transfers to aliens described by nation and position',
                'language': 'en', 'incentive_type': 'real', 'economic_choices': len(S3_GROUPS),
                'supervised_targets': 'four dictator transfers (0-100 Talers in steps of 10)',
                'decision_order': 'RECORDED: the four games in the order shown (Qualtrics display order FL_90_DO '
                                  'from the authors\' raw export); the two check questions\' options in the order '
                                  'shown (group_rep_nation_DO, group_rep_opinion_DO)',
                'source_text': 'the authors\' Qualtrics file (alien_Study3.qsf), condition fields piped in',
                'worded_by_us': [f'the colon after the slider label "{S3_SLIDER}" before each transfer',
                                 'the label "Your answer:" before the answer to the two group check questions, '
                                 'whose options are listed one per line in the order shown'],
                'corrected_in_text': [f'"{old}" -> "{new}"' for old, new in S3_FIXES],
                'omissions': ['consent and data protection information',
                              'the pictures: the two example sliders (set to 20 and to 80), the map of Erion, the '
                              'alien of the participant\'s nation, and the partner on each game screen',
                              'the two ratings of the attacker\'s military actions (how morally justified, how '
                              'caring), asked after the position page and before the group check: in field ratings',
                              'the identity questions, demographics, moral values and the question about '
                              'real-world conflicts after the games: in the shared data only'],
                'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no '
                                                  'license'}

    return shared.Study(experiment=STUDY3, preamble=preamble,
                        sentences={'dictator': lambda r: f"{S3_SLIDER}: {mark(r['response'])}"},
                        question_sep={'dictator': '\n\n'}, validate=validate, fields=s3_fields_out,
                        metadata=metadata, shown_stages=S3_SHOWN)


STUDIES = {'exp1.csv': study, 'exp2.csv': s1_study, 'exp3.csv': s3_study}


def build_records():
    records = []
    for filename, study_for in STUDIES.items():
        records += shared.build(HERE / 'processed_data' / filename, study_for)
    return records


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    generate()
