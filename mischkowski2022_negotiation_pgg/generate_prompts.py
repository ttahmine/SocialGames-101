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
    """A real-world amount as oTree prints EUR for LANGUAGE_CODE 'de' (assumed format, see README)."""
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
            'session_designation': 'lab part (T2) of a two-part study; the online part (T1) is not included',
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
                             'euro amounts written "8,00 €" (oTree\'s EUR format for German, assumed)']
                            + (['"Dieser Wert ist Ihr Mindestbeitrag (in Cent):" for the screen\'s "Dieser Wert ist '
                                'mein Mindestbeitrag (in Cent):"'] if app == 'ic_game' else []),
            'corrected_on_screen': [f'{old} -> {new}' for old, new in FIXES],
            'data_redistribution_permission': 'OSF project sx5b2 (public); oTree screens sent by the first author '
                                              'for inclusion (4 December 2026)'}


STUDY = shared.Study(experiment=EXPERIMENT, preamble=preamble, before=before, sentences=SENTENCES,
                     question=question, question_sep={'participation': ' ', 'final_proposal': '\n\n',
                                                      'contribution': '\n\n', 'proposal': ' '},
                     feedback_text=feedback_text, validate=validate, fields=fields, metadata=metadata,
                     shown_stages=SHOWN)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', lambda rows: STUDY)


def generate():
    return shared.write_zip(HERE, build_records())
