"""Mischkowski, Siol & Thielmann: negotiating public good cooperation (lab part): the study-specific part of the
prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never
trains a model.

Lab study in Germany (oTree, German), part 2 of a two-part study. Groups of four (Person A-D) played a public goods
game (800 cents each, contributions doubled and shared equally) after an optional negotiation. Each person first
decided whether to join the negotiation and said how many of the other three they expected to join (a guess).
Negotiators then had three minutes to post proposals for a minimum contribution, which every negotiator saw at once,
then made a final proposal. Treatment (between groups): common commitment (the lowest final proposal binds every
negotiator) or individual commitment (each negotiator is bound by their own final proposal). Then everyone
contributed and saw the results.

Every screen text is read from the authors' oTree project (original_data/otree_T2), with the page logic filled in for
each person: tags removed, pictures left out. The negotiation is written in the order the server logged the
proposals: each proposal by another negotiator as a line "Vorschlag von Person A: 300 Cent." before the
participant's next own proposal (marked).
"""
import csv
import html
from pathlib import Path
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'mischkowski2022_negotiation_pgg'
OTREE = HERE / 'original_data' / 'otree_T2'
FIELDS = standard_fields(['participant_id', 'session_id', 'session_status', 'treatment', 'role', 'game', 'stage',
                          'response_order', 'group_id', 'question_id', 'question', 'response_set', 'response',
                          'feedback'])
APP = {'common commitment': 'cc_game', 'individual commitment': 'ic_game'}
PREFIX = {'cc_game': 'CC_', 'ic_game': 'IC_'}
ROLES = {'1': 'Person A', '2': 'Person B', '3': 'Person C', '4': 'Person D'}
SHOWN = ('belief',)
INLINE = r'</?(b|i|u|span|em|strong)(\s[^>]*)?>'
# Typos on the screens, corrected (rule 5); listed in metadata.
FIXES = [('von welchem sie ', 'von welchem Sie '), ('ihrer Verhandlungsgruppe', 'Ihrer Verhandlungsgruppe'),
         ('Bitte geben sie den Betrag (in Cent) an, den sie beisteuern wollen:',
          'Bitte geben Sie den Betrag (in Cent) an, den Sie beisteuern wollen:'),
         ('Verhandlungsablaufs::', 'Verhandlungsablaufs:'), ('Wenn Jede*r seine', 'Wenn jede*r seine'),
         ('Im folgenden sehen Sie', 'Im Folgenden sehen Sie')]


def template(path):
    return (OTREE / path).read_text(encoding='utf-8')


def fill(markup, conditions=None, values=None):
    """oTree template -> the page one participant saw: {{ if X }}...{{ else }}...{{ endif }} decided by
    conditions[X], {{ name }} replaced by values[name]."""
    conditions, values = conditions or {}, values or {}
    block = re.compile(r'\{\{\s*if\s+([^}]*?)\s*\}\}((?:(?!\{\{\s*(?:if|endif)\b).)*?)\{\{\s*endif\s*\}\}', re.S)
    while True:
        m = block.search(markup)
        if not m:
            break
        body = re.split(r'\{\{\s*else\s*\}\}', m.group(2))
        keep = body[0] if conditions[m.group(1).strip()] else (body[1] if len(body) > 1 else '')
        markup = markup[:m.start()] + keep + markup[m.end():]
    return re.sub(r'\{\{\s*([\w.()]+)\s*\}\}', lambda v: values.get(v.group(1), v.group(0)), markup)


def plain(markup):
    """The content block as paragraphs: styles, scripts, pictures and buttons removed, tags stripped."""
    m = re.search(r'\{\{\s*block content\s*\}\}(.*?)\{\{\s*endblock\s*\}\}', markup, re.S)
    text = m.group(1) if m else markup
    text = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', text, flags=re.S)
    text = re.sub(r'<img[^>]*>', '', text)
    text = re.sub(r'\{\{\s*(next_button|formfields|formfield_errors[^}]*|form\.\w+)\s*\}\}', '', text)
    text = re.sub(INLINE, '', text)
    text = re.sub(r'(<br\s*/?>\s*){2,}|</?p[^>]*>|</?div[^>]*>|</?tr[^>]*>|</?table[^>]*>', '\n\n', text)
    text = re.sub(r'<br\s*/?>', ' ', text)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', text)).replace('\xa0', ' ')
    paragraphs = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', text)]
    out = []
    for p in paragraphs:
        p = re.sub(r' ([.,:;!?])', r'\1', p)
        for old, new in FIXES:
            p = p.replace(old, new)
        if p:
            out.append(p)
    return out


def page(path, conditions=None, values=None):
    return plain(fill(template(path), conditions, values))


def label(app, field):
    """The label of an oTree form field, from the app's models."""
    source = template(f'{app}/__init__.py')
    m = re.search(rf'\n    {field} = models\.\w+\((.*?)\n    \w+ = ', source, re.S)
    return re.search(r'label=\s*"([^"]+)"', m.group(1)).group(1).strip()


def cents(value):
    """oTree prints a currency amount with POINTS_CUSTOM_NAME 'Cent'."""
    return f'{value} Cent'


def euros(value_cents):
    """A real-world amount as oTree prints EUR for LANGUAGE_CODE 'de' ("12,00 €", as on the authors' screenshot)."""
    value = int(value_cents)
    return f'{value // 100},{value % 100:02d} €'


# The pages before the first decision.
WELCOME = page('Beginn/Begruessung.html')
assert WELCOME[2].startswith('Im Folgenden informieren wir Sie zunächst über das Ziel der Studie und datenschutz')
INTRO = [WELCOME[0], WELCOME[1], WELCOME[3], WELCOME[4]] + page('Beginn/Ueberleitung.html')
PGG = page('Beginn/Pgg_instructions.html')
assert PGG[-1].startswith('Auf den nächsten Seiten werden Ihnen zum besseren Verständnis Abbildungen gezeigt')
PGG = PGG[:-1] + [p for k in (1, 2, 3) for p in page(f'Beginn/Pgg_scenario{k}.html')]
NEGOTIATION = {app: page(f'{app}/{PREFIX[app]}instructions.html') + page(f'{app}/{PREFIX[app]}example.html')
               for app in APP.values()}
PARTICIPATION = page('cc_game/Verhandlungsteilnahme.html')
assert PARTICIPATION == page('ic_game/Verhandlungsteilnahme.html')
assert PARTICIPATION[2].startswith('Bitte geben Sie auf dem folgenden Schieberegler')
PARTICIPATION_QUESTION = PARTICIPATION[5]
WILLINGNESS_QUESTION = f'{PARTICIPATION[2]} ({PARTICIPATION[3]} - {PARTICIPATION[4]})'
BELIEF = page('cc_game/Beliefs.html')
assert BELIEF == page('ic_game/Beliefs.html')
assert BELIEF[1] == 'Ich erwarte, dass sich' and BELIEF[3].startswith('der anderen Personen aus meiner Gruppe')
# The answer sentence in the second person (rule 5): "Ich erwarte ... meiner Gruppe" -> "Sie erwarten ... Ihrer Gruppe".
BELIEF_SENTENCE = 'Sie erwarten, dass sich {} ' + BELIEF[3].replace('meiner Gruppe', 'Ihrer Gruppe')
OWN_PROPOSAL = {'cc_game': 'Der gemeinsame Mindestbeitrag sollte bei {} Cent liegen.',
                'ic_game': 'Ihr persönlicher Mindestbeitrag sollte bei {} Cent liegen.'}
assert 'Der gemeinsame Mindestbeitrag sollte bei' in template('cc_game/CC_Chat.html')
assert 'Mein persönlicher Mindestbeitrag sollte bei' in template('ic_game/IC_Chat.html')
LAST = {'cc_game': (page('cc_game/Last_proposal.html')[0], label('cc_game', 'last_proposal')),
        'ic_game': (page('ic_game/IC_Last_proposal.html')[0],
                    label('ic_game', 'last_proposal').replace('ist mein Mindestbeitrag', 'ist Ihr Mindestbeitrag'))}
assert label('ic_game', 'last_proposal') == 'Dieser Wert ist mein Mindestbeitrag (in Cent):'
CONTRIBUTE_LABEL = {app: label(app, 'contribution') for app in APP.values()}
for old, new in FIXES:
    CONTRIBUTE_LABEL = {k: v.replace(old, new) for k, v in CONTRIBUTE_LABEL.items()}
SERIOUS = page('Ende/Seriousness_check.html')
SERIOUSNESS = {'effort': f'{SERIOUS[1]} Ich habe mir ... {SERIOUS[3]}',
               'attention': f'{SERIOUS[4]} Ich habe dieser Studie ... {SERIOUS[6]}',
               'use_data': re.search(r'label="([^"]+)"', SERIOUS[7]).group(1)}
assert SERIOUS[2] == '{{ formfield \'effort\' label="Ich habe mir" }}' and SERIOUS[3].startswith('Mühe')
NAVIGATION = ' Sie werden nun zu der'
# Rule 8: a proposal sent with an empty entry field (logged as NA) gets no marker.
EMPTY_PROPOSAL = 'Sie senden einen Vorschlag ohne Betrag.'


def participated(negotiators, me=None):
    """oTree conditions of the form 'p1_participated' and 'player.id_in_group != 1 and p1_participated'."""
    out = {}
    for k, person in enumerate(('Person A', 'Person B', 'Person C', 'Person D'), 1):
        out[f'p{k}_participated'] = person in negotiators
        out[f'player.id_in_group != {k} and p{k}_participated'] = person in negotiators and person != me
        out[f'player.id_in_group == {k}'] = person == me
    return out


def with_names(paragraphs, header):
    """The paragraph starting with `header` and the list of group members after it, printed one per line on screen
    (the page logic leaves line breaks of varying length), as one line: 'header Person B, Person C.'"""
    start = next(i for i, p in enumerate(paragraphs) if p.startswith(header))
    pieces = [paragraphs[start][len(header):].strip()]
    end = start + 1
    while end < len(paragraphs) and re.fullmatch(r'Person [A-D]( Person [A-D])*', paragraphs[end]):
        pieces.append(paragraphs[end])
        end += 1
    listed = ' '.join(p for p in pieces if p)
    assert re.fullmatch(r'Person [A-D]( Person [A-D])*', listed), paragraphs
    return paragraphs[:start] + [f"{header} {listed.replace(' Person', ', Person')}."] + paragraphs[end:]


def chat_intro(app, me, negotiators):
    """The negotiation screen above the proposal table."""
    name = f'{app}/{PREFIX[app]}Chat.html'
    screen = page(name, participated(negotiators, me), {'player.role': me, 'C.ENDOWMENT': cents(800)})
    screen = with_names(screen, f'Sie sind {me}. Weitere teilnehmende Personen sind:')
    assert screen[2] == 'Person Vorschlag' and screen[1].startswith('Jede Person verfügt'), screen
    return f'{screen[0]}\n\n{screen[1]}'


def skipped(app, joined, n):
    """The page shown when fewer than two group members joined the negotiation, without the navigation line."""
    if n >= 2:
        return []
    name = f'{app}/{"IC_" if app == "ic_game" else ""}One_neg.html' if n == 1 else f'{app}/No_neg.html'
    text = page(name, {'player.teilnahme == True': joined, 'player.teilnahme == False': not joined})[0]
    assert NAVIGATION in text
    return [text[:text.index(NAVIGATION)]]


def contribution_question(app, joined, negotiators, lowest, own_last):
    """The contribution page for this person, ending with the entry field's label."""
    n = len(negotiators)
    conditions = participated(negotiators)
    conditions.update({'player.teilnahme == False and player.group.num_negotiators >= 1': not joined and n >= 1,
                       'player.teilnahme == True and player.group.num_negotiators >= 2': joined and n >= 2})
    values = {'C.ENDOWMENT': cents(800), 'group.lowest_proposal': cents(lowest) if lowest else '',
              'player.last_proposal': cents(own_last) if own_last else ''}
    name = 'cc_game/Contribute.html' if app == 'cc_game' else 'ic_game/IC_Contribute.html'
    paragraphs = page(name, conditions, values)
    if not joined and n >= 1:   # the list of negotiators is printed as one line
        paragraphs = with_names(paragraphs, 'Die folgenden Mitglieder Ihrer Gruppe haben sich für eine Verhandlung '
                                            'entschieden:')
    return '\n\n'.join(paragraphs + [CONTRIBUTE_LABEL[app]])


def results(app, value):
    """The results screen, from the recorded payoffs."""
    v = shared.parts(value)
    v = {'contribution': v['item_1'], 'group_total': v['item_2'], 'share': v['item_3'], 'payoff': v['item_4'],
         'T1_payoff': v['item_5'], 'others': [(ROLES[k.split('_')[1]], amount) for k, amount in v.items()
                                              if k.startswith('partner_')]}
    others = v['others']
    values = {'player.contribution': cents(v['contribution']), 'group.total_contribution': cents(v['group_total']),
              'player.group.public_good_total': cents(2 * int(v['group_total'])),
              'player.group.publgood_total': cents(2 * int(v['group_total'])),
              'group.individual_share': cents(v['share']), 'player.T2_payoff': cents(v['payoff']),
              'T2_payoff_euro': euros(v['payoff']), 'T1_payoff_euro': euros(v['T1_payoff']),
              'participant.payoff_plus_participation_fee()': euros(int(v['payoff']) + int(v['T1_payoff']))}
    markup = template(f'{app}/Results.html')
    loop = re.search(r'\{\{\s*for other in others\s*\}\}.*?\{\{\s*endfor\s*\}\}', markup, re.S)
    table = ' NEWLINE '.join(f'{role}: {cents(amount)}' for role, amount in others)
    markup = markup[:loop.start()] + table + markup[loop.end():]
    paragraphs = plain(fill(markup, {}, values))
    assert paragraphs[2] == 'Person Ertrag' and '{{' not in ''.join(paragraphs)
    return '\n\n'.join(paragraphs[:2] + paragraphs[3:]).replace(' NEWLINE ', '\n')


def app_of(rows):
    return APP[rows[0]['treatment']]


def preamble(rows):
    app = app_of(rows)
    return INTRO + PGG + NEGOTIATION[app] + [PARTICIPATION[0]]


def before(event, previous, rows):
    out = []
    if previous is not None and previous['stage'] == 'participation':
        belief = next(r for r in rows if r['stage'] == 'belief')
        out.append(f"{BELIEF[0]}\n{BELIEF_SENTENCE.format(shared.guess(belief))}")
        if event['stage'] in ('proposal', 'final_proposal'):
            out.append(chat_intro(app_of(rows), rows[0]['role'], negotiating(rows)))
    if event['stage'] == 'contribution':
        out += skipped(app_of(rows), joined(rows), len(negotiating(rows)))
    return out


def joined(rows):
    return next(r for r in rows if r['stage'] == 'participation')['response'] == 'Ja'


def negotiating(rows):
    """The group members who joined the negotiation (all members learned this before contributing)."""
    return [n for n in next(r for r in rows if r['stage'] == 'negotiators')['response'].split(',') if n]


def question(row):
    if row['stage'] == 'participation':
        return PARTICIPATION_QUESTION
    if row['stage'] == 'final_proposal':
        text, field = LAST[APP[row['treatment']]]
        return f'{text}\n\n{field}'
    return row['question']


def feedback_text(row):
    if row['stage'] == 'result':
        return results(APP[row['treatment']], row['feedback'])
    return '\n'.join(f'Vorschlag von {person}: {cents(amount)}.' if amount != 'NA' else
                     f'Vorschlag von {person}: ohne Betrag.'
                     for person, amount in (p.split(': ') for p in row['feedback'].split(' | ')))


SENTENCES = {'participation': lambda r: f"Ihre Antwort: {shared.mark(r['response'])}.",
             'proposal': lambda r: (OWN_PROPOSAL[APP[r['treatment']]].format(shared.mark(r['response']))
                                    if r['response'] else EMPTY_PROPOSAL),
             'final_proposal': lambda r: f"Ihre Antwort: {shared.mark(r['response'])}.",
             'contribution': lambda r: f"Ihre Antwort: {shared.mark(r['response'])}."}


def validate(rows):
    stages = [r['stage'] for r in rows if r['response_order']]
    if stages[0] != 'participation' or stages[-1] != 'contribution':
        raise ValueError('Participation first, contribution last')
    if any(s not in ('proposal', 'final_proposal') for s in stages[1:-1]):
        raise ValueError('Only proposals between participation and contribution')
    if ('final_proposal' in stages) != (joined(rows) and len(negotiating(rows)) >= 2):
        raise ValueError('A final proposal exactly when a negotiation took place with this person')
    for r in rows:
        if r['response_order'] and r['stage'] != 'participation' and r['response'] and int(r['response']) % 10:
            raise ValueError('Amounts in steps of 10 cents')


def in_authors_sample():
    with (HERE / 'original_data' / 'T2_lab_data.csv').open(encoding='utf-8', newline='') as stream:
        return {f"NG_{int(r['row']):03d}": r['in_authors_sample'] == '1' for r in csv.DictReader(stream)}


AUTHORS_SAMPLE = in_authors_sample()


def fields(rows):
    by_stage = {}
    for r in rows:
        by_stage.setdefault(r['stage'], []).append(r)
    comprehension = {r['question_id']: {'answers': [a for a in r['response'].split(' | ') if a],
                                        'correct': int(r['response_set'].split('=')[1])}
                     for r in by_stage.get('comprehension', [])}
    out = {'comprehension': comprehension,
           'payoff_simulator': {r['question_id']: r['response'] or None for r in by_stage.get('simulation', [])},
           'willingness': {'question': WILLINGNESS_QUESTION, 'options': '0 to 100',
                           'answer': int(by_stage['willingness'][0]['response'])},
           'belief': {'question': f'{BELIEF[0]} {BELIEF[1]} ... {BELIEF[3]}', 'options': '0 | 1 | 2 | 3',
                      'answer': int(by_stage['belief'][0]['response'])}}
    if 'negotiation_aim' in by_stage:
        app = app_of(rows)
        name = f'{app}/{PREFIX[app]}Verhandlungsziel.html'
        screen = page(name, {}, {'C.ENDOWMENT': '800'})
        out['negotiation_aim'] = {'question': '\n\n'.join(screen + [label(app, 'verhandlungsziel')]),
                                  'answer': int(by_stage['negotiation_aim'][0]['response'])}
    out['seriousness_check'] = [shared.item(r) for r in by_stage.get('questionnaire', [])]
    return out


def metadata(rows):
    app = app_of(rows)
    return {'treatment_source': 'participant.treatment in the authors\' data (oTree app cc_game or ic_game)',
            'in_authors_analysis_sample': AUTHORS_SAMPLE[rows[0]['participant_id']],
            'session_designation': 'lab part (T2) of a two-part study; the online part (T1) is in exp2 (ON_ records)',
            'online_part_participant_id': ONLINE_ID.get(rows[0]['participant_id']),
            'text_contents': 'welcome, public goods instructions and scenarios, negotiation instructions and '
                             'example, participation decision, the guess how many others join, the negotiation '
                             '(own proposals marked, the others\' proposals as they arrived), the final proposal, '
                             'the contribution and the results',
            'language': 'de', 'incentive_type': 'real (cents of 800 per person; paid in cash)',
            'supervised_targets': 'participation decision, own negotiation proposals, final proposal, contribution; '
                                  'the guess how many others join (marked, guess: true)',
            'omissions': ['consent, data protection and personal-code pages; the line announcing them',
                          'the line announcing the scenario pictures, and all pictures (scenarios, negotiation '
                          'examples with their proposals)',
                          'the payoff simulator (answers in the field payoff_simulator)',
                          'the comprehension questions, up to three tries (field comprehension)',
                          'the willingness slider on the participation page (field willingness)',
                          'the negotiation aim page before the negotiation (field negotiation_aim)',
                          'the timer, the proposal table header and the "Senden" button of the negotiation page',
                          '"Sie werden nun zu ... weitergeleitet." on the page shown when no negotiation took place',
                          'the free-text reasons for not negotiating and the final comments (not shared)',
                          'the seriousness check after the game (field seriousness_check)', 'wait pages'],
            'worded_by_us': ['"Ihre Antwort: <<...>>." after the participation question, the final proposal and '
                             'the contribution',
                             '"Sie erwarten, dass sich <<2>> der anderen Personen aus Ihrer Gruppe ..." for the '
                             'screen\'s first-person "Ich erwarte, dass sich [2] ... meiner Gruppe ..."',
                             'own proposals as the screen\'s input sentence, '
                             + ('"Der gemeinsame Mindestbeitrag sollte bei <<300>> Cent liegen."' if app == 'cc_game'
                                else '"Ihr persönlicher Mindestbeitrag sollte bei <<300>> Cent liegen." (screen: '
                                     '"Mein persönlicher ...")'),
                             'each proposal of another negotiator as "Vorschlag von Person A: 300 Cent." (the '
                             'screen updated a table "Person | Vorschlag")',
                             'the results table "Person | Ertrag" as lines "Person B: 900 Cent"',
                             'lists of group members, one per line on screen, as "Person B, Person C."',
                             'euro amounts written "8,00 €" (oTree\'s EUR format for German, as on the authors\' '
                             'screenshot of the results page)']
                            + (['"Dieser Wert ist Ihr Mindestbeitrag (in Cent):" for the screen\'s "Dieser Wert ist '
                                'mein Mindestbeitrag (in Cent):"'] if app == 'ic_game' else []),
            'corrected_on_screen': [f'{old} -> {new}' for old, new in FIXES],
            'data_redistribution_permission': 'OSF project sx5b2 (public); oTree screens sent by the first author '
                                              'for inclusion (4 December 2026), checked against her screenshots '
                                              '(7 December 2026)'}


STUDY = shared.Study(experiment=EXPERIMENT, preamble=preamble, before=before, sentences=SENTENCES,
                     question=question, question_sep={'participation': ' ', 'final_proposal': '\n\n',
                                                      'contribution': '\n\n', 'proposal': ' '},
                     feedback_text=feedback_text, validate=validate, fields=fields, metadata=metadata,
                     shown_stages=SHOWN)


# ---------------------------------------------------------------------------------------------------------------
# The online part (T1, exp2). Its screens come from the screenshots Dorothee Mischkowski sent on 7 December 2026
# (original_data/ComCom_Study1_Screenshots T1.pdf), transcribed by hand; the oTree copy of T1 sent on
# 4 December belongs to a later study (2 € endowment, other SVO values) and is not used. The four blocks (HEXACO,
# reciprocity scale, public goods game with strategy method, SVO Slider Measure) came in a random order per person
# (task_order); only the two decision situations are in the text.
# ---------------------------------------------------------------------------------------------------------------
T1_DATA = HERE / 'original_data' / 'T1_online_data.csv'
T1_WELCOME = ['Liebe Teilnehmerin, lieber Teilnehmer!',
              'Vielen Dank, dass Sie unser Forschungsprojekt unterstützen!\nInsgesamt wird dieser erste Teil der '
              'Studie ca. 40 Minuten dauern. Der zweite Teil der Studie wird im Decision Lab des Max-Planck-Instituts '
              'zur Erforschung von Gemeinschaftsgütern stattfinden. Sie erhalten in diesem ersten Studienteil '
              'zwischen 4 € und 12 € für Ihre Teilnahme. Bitte lesen Sie sich die Instruktionen genau durch.',
              'Vielen Dank!',
              'Das Forscherteam\nDr. Dorothee Mischkowski, Jasper Siol & Dr. Isabel Thielmann']
T1_INTRO = ['Im Folgenden präsentieren wir Ihnen zwei Entscheidungssituationen, in denen Ihre Entscheidungen die '
            'Auszahlung von Ihnen und anderen Studienteilnehmer*innen beeinflussen können. Außerdem bitten wir Sie, '
            'zwei Fragebögen auszufüllen.',
            'Welche der beiden Entscheidungssituationen auszahlungsrelevant ist, wird zufällig entschieden.']
# The screenshots show one order (SVO first, public goods game second). The ordinal of the SVO page and the word
# "erneut" on the public goods page are filled in for the other order (metadata.inferred_text).
T1_SVO_INTRO = ('Es folgt nun die {} der beiden Entscheidungssituationen.\nIhre Entscheidungen können sich auf die '
                'Höhe der Auszahlungen von Ihnen sowie anderen Versuchsteilnehmer*innen auswirken, im Falle, dass '
                'diese Entscheidungssituation für Ihre Auszahlung ausgewählt wird.')
T1_SVO = ['In dieser Aufgabe werden Sie bestimmen, wie Sie bestimmte Geldbeträge zwischen sich selbst und einer '
          'anderen Person aufteilen möchten. Die andere Person ist ein*e andere*r, Ihnen unbekannte*r '
          'Studienteilnehmer*in. Sie werden gegenseitig anonym bleiben. All Ihre Entscheidungen sind vollumfänglich '
          'vertraulich.',
          'Es gibt eine sendende und eine empfangende Person (hier „andere Person“ genannt). Sie werden insgesamt 15 '
          'Entscheidungen in der Rolle der sendenden Person treffen. Die sendende Person entscheidet aber die '
          'Aufteilung von Geldeinheiten für sich selbst und der empfangenden Person. Ihre Aufgabe besteht also '
          'darin, für jede der folgenden 15 Fragen anzugeben, welche Aufteilung Sie bevorzugen.',
          'Ihre Entscheidungen werden jeweils sowohl Geld für Sie als auch für die andere Person generieren. Im '
          'untenstehenden Beispiel hat sich eine Person entschieden, das Geld so aufzuteilen, dass sie selbst 45 '
          'Geldeinheiten erhält, während die anonyme andere Person 50 Geldeinheiten erhält. Eine Geldeinheit '
          'entspricht dabei einem Cent.',
          'Es gibt keine richtigen und falschen Antworten in dieser Aufgabe, es geht hier ausschließlich um Ihre '
          'persönlichen Präferenzen. Wenn Sie Ihre Entscheidung gefällt haben, wählen Sie die entsprechende Option '
          'aus. Sie können pro Frage nur eine Position markieren.',
          'Im Falle, dass diese Aufgabe für Ihre Auszahlung ausgewählt wird, berechnet sich Ihre Auszahlung nach dem '
          'folgenden Prinzip: Nach Abschluss dieses ersten Studienteils wird für eine zufällig ausgewählte Hälfte '
          'aller Teilnehmer*innen eine Entscheidung als sendende Person auszahlungsrelevant. Die andere Hälfte der '
          'Teilnehmer*innen erhält die zugehörige Auszahlung als empfangende Person. Hierfür wird genau eine der 15 '
          'Entscheidungen zufällig ausgewählt. Jede der folgenden 15 Entscheidungen kann also potenziell bestimmen, '
          'wie viel Geld Sie für Ihre Teilnahme erhalten.']
# The SVO Slider Measure (Murphy, Ackermann & Handgraaf, 2011), 15 items in the standard order, values times 7
# (session config svo_file = SVO_Fullx7.csv; the screenshot shows items 1-4 with these values).
SVO_BASE = [
    ([85] * 9, [85, 76, 68, 59, 50, 41, 33, 24, 15]),
    ([85, 87, 89, 91, 93, 94, 96, 98, 100], [15, 19, 24, 28, 33, 37, 41, 46, 50]),
    ([50, 54, 59, 63, 68, 72, 76, 81, 85], [100, 98, 96, 94, 93, 91, 89, 87, 85]),
    ([50, 54, 59, 63, 68, 72, 76, 81, 85], [100, 89, 79, 68, 58, 47, 36, 26, 15]),
    ([100, 94, 88, 81, 75, 69, 63, 56, 50], [50, 56, 63, 69, 75, 81, 88, 94, 100]),
    ([100, 98, 96, 94, 93, 91, 89, 87, 85], [50, 54, 59, 63, 68, 72, 76, 81, 85]),
    ([100, 96, 93, 89, 85, 81, 78, 74, 70], [50, 56, 63, 69, 75, 81, 88, 94, 100]),
    ([90, 91, 93, 94, 95, 96, 98, 99, 100], [100, 99, 98, 96, 95, 94, 93, 91, 90]),
    ([100, 94, 88, 81, 75, 69, 63, 56, 50], [70, 74, 78, 81, 85, 89, 93, 96, 100]),
    ([100, 99, 98, 96, 95, 94, 93, 91, 90], [70, 74, 78, 81, 85, 89, 93, 96, 100]),
    ([70, 74, 78, 81, 85, 89, 93, 96, 100], [100, 96, 93, 89, 85, 81, 78, 74, 70]),
    ([50, 56, 63, 69, 75, 81, 88, 94, 100], [100, 99, 98, 96, 95, 94, 93, 91, 90]),
    ([50, 56, 63, 69, 75, 81, 88, 94, 100], [100, 94, 88, 81, 75, 69, 63, 56, 50]),
    ([100, 96, 93, 89, 85, 81, 78, 74, 70], [90, 91, 93, 94, 95, 96, 98, 99, 100]),
    ([90, 91, 93, 94, 95, 96, 98, 99, 100], [100, 94, 88, 81, 75, 69, 63, 56, 50])]
SVO_FACTOR = 7
SVO_ITEMS = [[f'{SVO_FACTOR * a}/{SVO_FACTOR * b}' for a, b in zip(top, bottom)] for top, bottom in SVO_BASE]
assert SVO_ITEMS[0][:2] == ['595/595', '595/532'] and SVO_ITEMS[3][-1] == '595/105'
SVO_ROWS = ('Sie erhalten', 'Die andere Person erhält')
T1_PGG_INTRO = ('Vielen Dank!\nIm nun folgenden Teil der Studie bitten wir Sie{}, einige Entscheidungen zu treffen.\n'
                'Diese Entscheidungen können sich auf die Höhe der Auszahlungen von Ihnen sowie anderen '
                'Versuchsteilnehmer*innen auswirken, im Falle, dass diese Entscheidungssituation für Ihre Auszahlung '
                'ausgewählt wird.')
T1_PGG = ['Sie interagieren im Folgenden mit drei anderen, zufällig ausgewählten Studienteilnehmer*innen. Sie bleiben '
          'dabei anonym, genauso wie die drei Gruppenmitglieder Ihnen gegenüber anonym bleiben werden. Jedes '
          'Gruppenmitglied erhält dieselben Instruktionen.',
          'Bitte beachten Sie: Die Auszahlung für diese Entscheidungssituation liegt zwischen 2,- € und 10,- € (im '
          'Falle, dass diese Entscheidungssituation für Ihre Auszahlung ausgewählt wird). Die Höhe Ihrer Auszahlung '
          'hängt von Ihren Entscheidungen und denen Ihrer Gruppenmitglieder ab.',
          'Die Entscheidungssituation ist zweigeteilt in Teil A und Teil B. Im Folgenden stellen wir Ihnen zunächst '
          'Teil A der Entscheidungssituation vor.',
          'Jede Person in Ihrer Gruppe erhält einen Startbetrag von 4,- € für diese Interaktion.\nSie entscheiden, wie '
          'viel Sie von diesen 4,- € behalten wollen und wie viel (wenn überhaupt) Sie zu einem gemeinsamen '
          'Gruppenprojekt beitragen wollen. Die gesamte, von allen Gruppenmitgliedern zum gemeinsamen Projekt '
          'beigetragene Geldsumme wird verdoppelt und in gleicher Höhe unter den 4 Gruppenmitgliedern aufgeteilt.\n'
          'Entsprechend bekommt jedes Gruppenmitglied pro 2€, die zu dem gemeinsamen Projekt beigetragen worden sind, '
          '1€ ausgezahlt.\nWenn Jede*r seine gesamten 4,- € zu dem gemeinsamen Projekt beiträgt, wird das Geld von '
          'allen Gruppenmitgliedern verdoppelt: Jede*r von Ihnen verdient dann 8,- €.',
          'Wenn alle anderen Gruppenmitglieder 4,- € beitragen, aber Sie behalten Ihre 4,- €, verdienen Sie 10,- €, '
          'während die anderen nur 6,- € erhalten.\nWenn jedoch Sie als einzige*r 4,- € beitragen und die anderen '
          'Gruppenmitglieder behalten Ihre 4,- €, verdienen Sie nur 2,- €, während die anderen 6,- € erhalten.',
          'Die anderen Personen sind REAL und werden tatsächlich eine Entscheidung treffen, die sich auf Ihren '
          'Auszahlungsbetrag auswirkt (im Falle, dass diese Interaktion für Ihre Auszahlung ausgewählt wird).',
          'Szenario 1: Wenn jeder seine gesamten 4,- € zu dem gemeinsamen Projekt beiträgt, wird das Geld von allen '
          'Gruppenmitgliedern verdoppelt: Jeder von Ihnen verdient 8,- €.',
          'Szenario 2: Wenn alle anderen Gruppenmitglieder 4,- € beitragen, aber Sie Ihre 4,- € behalten, verdienen '
          'Sie 10,- €, während die anderen nur 6,- € erhalten.',
          'Szenario 3: Wenn jedoch Sie als einziger 4,- € beitragen und die anderen Gruppenmitglieder behalten Ihre '
          '4,- €, verdienen Sie nur 2,- €, während die anderen 6,- € erhalten.']
T1_COMPREHENSION = {
    'compr_1': 'Bitte beantworten Sie folgende Fragen: Wie viel müssen Sie beitragen (in Cent), um die höchste '
               'Auszahlung für die gesamte Gruppe zu erreichen?',
    'compr_2': 'Bitte beantworten Sie folgende Fragen: Wie viel müssen Sie beitragen (in Cent), um Ihr persönliches '
               'Einkommen zu maximieren?'}
T1_CORRECT = {'compr_1': 400, 'compr_2': 0}
T1_CONTRIBUTION = ('Nun folgt die eigentliche Entscheidung.\n\nBitte geben Sie die Höhe des Betrags an (in '
                   '10-Cent-Schritten – 0, 10, 20, 30, ... 390, 400 Cent), den Sie beisteuern wollen:')
T1_PART_B = ['Nun folgt Teil B der Entscheidungssituation.',
             'Im Folgenden sehen Sie mögliche Beiträge, die Ihre Gruppenmitglieder im Durchschnitt zum Gruppenprojekt '
             'beigetragen haben können. Bitte geben Sie die Höhe des Betrags an (in 10-Cent-Schritten - 0, 10, 20, '
             '30, ... 390, 400 Cent), den Sie beisteuern würden, wenn der jeweilige Betrag tatsächlich dem '
             'durchschnittlichen Beitrag Ihrer Gruppenmitglieder entsprechen würde. D.h. Sie geben an, wie viel Sie '
             'beitragen möchten, wenn Ihre Gruppenmitglieder durchschnittlich 0, 20, 40, ... 400 Cent beigetragen '
             'haben.',
             'Nachdem alle Gruppenmitglieder ihre Entscheidung getroffen haben, wird eine Person in der Gruppe '
             'zufällig ausgewählt und der Durchschnitt der Beiträge der anderen Gruppenmitglieder berechnet. Die '
             'ausgewählte Person trägt den Betrag zum Gruppenprojekt bei, den sie für das Feld, das dem '
             'Durchschnittswert am nächsten kommt, angegeben hat. Im Falle, dass z.B. Ihre Gruppenmitglieder in Teil A '
             'durchschnittlich 80 Cent beigetragen haben, wird der Betrag für die Person auszahlungsrelevant, den Sie '
             'in Teil B in das Feld „80 Cent“ eingegeben hat.',
             'Bitte geben Sie den Betrag an, den Sie beitragen möchten, wenn Ihre Gruppenmitglieder durchschnittlich '
             'den darüberstehenden Betrag beisteuern würden.']
T1_SERIOUSNESS = {
    'effort': 'Damit ist diese Studie weitestgehend abgeschlossen, vielen Dank! Im Folgenden bitten wir Sie, uns noch '
              'folgende, kurze Fragen zu beantworten: Für den Erfolg unserer Untersuchung ist es entscheidend, dass sie '
              'nur Angaben von Menschen enthält, die der Studie ihre volle Aufmerksamkeit gewidmet haben. Andernfalls '
              'könnten jahrelange Anstrengungen (von Wissenschaftler*innen und die Zeit anderer Teilnehmer*innen) '
              'umsonst gewesen sein. Sie bekommen auf jeden Fall Ihre Auszahlung, egal wie Sie im Folgenden antworten. '
              'Bitte teilen Sie uns daher ehrlich mit, wie viel Mühe Sie sich bei der Bearbeitung dieser Studie gegeben '
              'haben. Ich habe mir ... Mühe bei der Bearbeitung gegeben.',
    'attention': 'Außerdem gibt es bei der Bearbeitung von Studien oft Ablenkungen (andere Menschen, Fernsehen, Musik, '
                 'etc.). Bitte geben Sie an, wie viel Aufmerksamkeit Sie der Studie gewidmet haben. Nochmals, Sie '
                 'bekommen auf jeden Fall Ihre Auszahlung. Vielen Dank für Ihre Ehrlichkeit! Ich habe dieser Studie '
                 '... Aufmerksamkeit gewidmet.',
    'use_data': 'Ganz ehrlich, sollten wir Ihre Daten bei der Analyse unserer Studie verwenden? Die Antwort beeinflusst '
                'nicht Ihre Auszahlung!'}
# Errors on the screens, corrected (rule 5); listed in metadata.
T1_FIXES = [('Die sendende Person entscheidet aber die Aufteilung von Geldeinheiten für sich selbst und der '
             'empfangenden Person.',
             'Die sendende Person entscheidet über die Aufteilung von Geldeinheiten für sich selbst und die '
             'empfangende Person.'),
            ('Wenn Jede*r seine', 'Wenn jede*r seine'),
            ('die anderen Gruppenmitglieder behalten Ihre 4,- €', 'die anderen Gruppenmitglieder behalten ihre 4,- €'),
            ('den Sie in Teil B in das Feld', 'den sie in Teil B in das Feld')]
ORDINAL = {1: 'erste', 2: 'zweite'}


def t1_fixed(paragraphs):
    out = []
    for p in paragraphs:
        for old, new in T1_FIXES:
            p = p.replace(old, new)
        out.append(p)
    return out


def t1_order(rows):
    """'svo' or 'pgg' first: the decision situation each game number stands for."""
    return {r['game']: ('svo' if r['stage'] == 'svo' else 'pgg') for r in rows if r['response_order']}


def t1_preamble(rows):
    return T1_WELCOME + T1_INTRO


def t1_situation(task, k):
    """The screens of decision situation k (1 or 2) before its first decision, with the part heading."""
    if task == 'svo':
        return [f'Teil {k}', T1_SVO_INTRO.format(ORDINAL[k])] + t1_fixed(T1_SVO)
    return [f'Teil {k}', T1_PGG_INTRO.format(' erneut' if k == 2 else '')] + t1_fixed(T1_PGG)


def t1_before(event, previous, rows):
    if previous is None or previous['game'] != event['game']:
        return t1_situation(t1_order(rows)[event['game']], int(event['game']))
    if event['stage'] == 'conditional_contribution' and previous['stage'] == 'contribution':
        return t1_fixed(T1_PART_B)
    return []


t1_before.round_heading = 'Teil {}'


def t1_question(row):
    if row['stage'] == 'svo':
        k = int(row['question_id'].rsplit('_', 1)[1])
        return f"{k}. Optionen ({SVO_ROWS[0]} / {SVO_ROWS[1]}): {', '.join(SVO_ITEMS[k - 1])}."
    if row['stage'] == 'contribution':
        return T1_CONTRIBUTION
    return f"{row['question_id'].rsplit('_', 1)[1]} Cent"


T1_SENTENCES = {'svo': lambda r: f"Sie wählen {shared.mark(r['response'])}.",
                'contribution': lambda r: f"Ihre Antwort: {shared.mark(r['response'])} Cent.",
                'conditional_contribution': lambda r: f"Ihre Antwort: {shared.mark(r['response'])} Cent."}


def t1_validate(rows):
    game = [r for r in rows if r['response_order']]
    by_game = {}
    for r in game:
        by_game.setdefault(r['game'], []).append(r['stage'])
    expected = {'svo': ['svo'] * 15, 'pgg': ['contribution'] + ['conditional_contribution'] * 21}
    order = t1_order(rows)
    if sorted(by_game) != ['1', '2'] or sorted(order.values()) != ['pgg', 'svo']:
        raise ValueError('Two decision situations, numbered 1 and 2')
    for g, stages in by_game.items():
        if stages != expected[order[g]]:
            raise ValueError(f'Decision situation {g}: {stages}')
    for r in game:
        if r['stage'] == 'svo':
            if r['response'] not in SVO_ITEMS[int(r['question_id'].rsplit('_', 1)[1]) - 1]:
                raise ValueError('SVO choice not among the item options')
        elif int(r['response']) % 10 or not 0 <= int(r['response']) <= 400:
            raise ValueError('Contributions from 0 to 400 cents in steps of 10')


def t1_source():
    with T1_DATA.open(encoding='utf-8', newline='') as stream:
        return {f"ON_{int(r['row']):04d}": r for r in csv.DictReader(stream)}


T1_SOURCE = t1_source()
with (HERE / 'original_data' / 'T2_lab_data.csv').open(encoding='utf-8', newline='') as _stream:
    LAB_RECORDS = {f"NG_{int(r['row']):03d}" for r in csv.DictReader(_stream) if r['last_page'] == 'Endpage'}
# The lab record of the same person, where the personal code matched and that person has a lab record.
LAB_ID = {pid: f"NG_{int(r['lab_row']):03d}" for pid, r in T1_SOURCE.items()
          if r['lab_row'] and f"NG_{int(r['lab_row']):03d}" in LAB_RECORDS}
PAID = {'SVO': 'SVO Slider Measure', 'Conditional_Cooperation': 'public goods game'}
ONLINE_ID = {lab: online for online, lab in LAB_ID.items()}


def t1_fields(rows):
    comprehension = {r['question_id']: {'question': T1_COMPREHENSION[r['question_id']],
                                        'answers': [a for a in r['response'].split(' | ') if a],
                                        'correct': T1_CORRECT[r['question_id']]}
                     for r in rows if r['stage'] == 'comprehension'}
    return {'comprehension': comprehension,
            'seriousness_check': [shared.item(r) for r in rows if r['stage'] == 'questionnaire']}


def t1_metadata(rows):
    order = t1_order(rows)
    pgg_first = order['1'] == 'pgg'
    source = T1_SOURCE[rows[0]['participant_id']]
    return {'session_designation': 'online part (T1) of a two-part study; the lab part (T2) is in exp1 (NG_ records)',
            'lab_part_participant_id': LAB_ID.get(rows[0]['participant_id']),
            'block_order': source['task_order'].replace('hex', 'HEXACO').replace('rec', 'reciprocity scale')
                           .replace('sm', 'public goods game').replace('svo', 'SVO').replace(',', ', '),
            'paid_decision_situation': PAID[source['Auszahlung']],
            'text_contents': 'welcome, overview, then the two decision situations in the order shown: the SVO Slider '
                             'Measure (15 allocations) and the public goods game (Teil A: contribution; Teil B: '
                             'contribution for each average contribution of the others, 0 to 400 cents)',
            'language': 'de', 'incentive_type': 'real (one of the two decision situations paid; cents)',
            'supervised_targets': '15 SVO allocations, the contribution, 21 conditional contributions',
            'screens_source': 'screenshots of the original online study sent by Dorothee Mischkowski (7 December 2026)',
            'inferred_text': (['"Es folgt nun die zweite der beiden Entscheidungssituationen." (the screenshot shows '
                               '"erste", taken with the SVO first)',
                               '"Im nun folgenden Teil der Studie bitten wir Sie, einige Entscheidungen zu treffen." '
                               'without "erneut" (the screenshot was taken with the public goods game second)']
                              if pgg_first else []),
            'omissions': ['consent, data protection and personal-code pages',
                          'the HEXACO personality inventory and the reciprocity scale, their introduction pages '
                          '(answers not included)',
                          'the SVO example slider picture (its allocation, 45/50, is in the text above it)',
                          'the line announcing the scenario pictures, and the pictures',
                          'the comprehension questions, up to three tries (field comprehension)',
                          'the seriousness check (field seriousness_check), the debriefing and the free-text comment'],
            'headings_note': '"Teil 1" and "Teil 2" mark the two decision situations; "Teil A" and "Teil B" are the '
                             'screens\' own names for the two steps of the public goods game',
            'worded_by_us': ['each SVO slider written "1. Optionen (Sie erhalten / Die andere Person erhält): '
                             '595/595, ..." with the item number added',
                             '"Sie wählen <<595/532>>." for each SVO slider',
                             '"Ihre Antwort: <<400>> Cent." after the contribution field',
                             'each strategy-method field as its label ("80 Cent") and "Ihre Antwort: <<80>> Cent."'],
            'corrected_on_screen': [f'{old} -> {new}' for old, new in T1_FIXES],
            'data_redistribution_permission': 'OSF project sx5b2 (public); screenshots sent by the first author for '
                                              'inclusion (7 December 2026)'}


STUDY_T1 = shared.Study(experiment=EXPERIMENT, preamble=t1_preamble, before=t1_before, sentences=T1_SENTENCES,
                        question=t1_question, question_sep={'svo': ' ', 'contribution': '\n\n',
                                                            'conditional_contribution': '\n'},
                        validate=t1_validate, fields=t1_fields, metadata=t1_metadata)


def build_records():
    return (shared.build(HERE / 'processed_data' / 'exp1.csv', lambda rows: STUDY)
            + shared.build(HERE / 'processed_data' / 'exp2.csv', lambda rows: STUDY_T1))


def generate():
    return shared.write_zip(HERE, build_records())
