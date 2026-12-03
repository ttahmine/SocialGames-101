"""Columbus, Thielmann & Balliet: situational affordances and cooperation, Study 2: the study-specific part of the
prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never trains
a model.

Online study in German. A continuous prisoner's dilemma (each player has 10€ and may transfer any part to the other;
transfers are doubled), framed as a "Börsenspiel" (stock market game) or a "Gemeinschaftsspiel" (community game),
with a sentence that stresses conflict, no conflict, or neither (six between-subjects versions). Each person read the
game description, rated it, made one transfer, stated an interval belief about the other's transfer, and then made a
conditional transfer for each possible transfer of the other person (0€ to 10€, strategy method). All screen texts
are read from the authors' Qualtrics file (original_data/Qualtrics File.qsf) and converted from HTML to plain text.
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

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'columbus2019_situational_affordances'
FIELDS = standard_fields(['participant_id', 'session_status', 'treatment', 'role', 'game', 'stage', 'round',
                          'response_order', 'question_id', 'question', 'response_set', 'response', 'age', 'gender'])
SHOWN = ('belief',)
# treatment -> (description of the intro block, of the decision block, frame of the SIS and preference blocks)
TREATMENTS = {
    'stock_high': ('Stock Market - High Conflict', 'Decision - Stock Market - High Conflict', 'Stock Market'),
    'stock_low': ('Stock Market - Low Conflict', 'Decision - Stock Market - Low Conflict', 'Stock Market'),
    'stock_unframed': ('Stock Market - Unframed', 'Decision - Stock Market - Unframed', 'Stock Market'),
    'community_high': ('Community - High Conflict', 'Decision - Community - High Conflict', 'Community'),
    'community_low': ('Community - Low Conflict', 'Decision - Community - Low Conflict', 'Community'),
    'community_unframed': ('Community - Unframed', 'Decision - Community - Unframed', 'Community'),
}


def plain(markup):
    """Qualtrics HTML -> the text on the screen: block tags become line breaks, pictures are dropped."""
    text = re.sub(r'<img[^>]*>', '', markup)
    text = re.sub(r'<br\s*/?>|</div>|</p>|</li>', '\n', text)
    text = html.unescape(re.sub(r'<[^>]+>', '', text)).replace('\xa0', ' ')
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in text.split('\n')]
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()


def blocks():
    survey = json.loads((HERE / 'original_data' / 'Qualtrics File.qsf').read_text(encoding='utf-8'))
    elements = survey['SurveyElements']
    payloads = {e['PrimaryAttribute']: e['Payload'] for e in elements if e['Element'] == 'SQ'}
    found = {}
    raw = next(e for e in elements if e['Element'] == 'BL')['Payload']
    for block in (raw.values() if isinstance(raw, dict) else raw):
        found[block['Description']] = [payloads[q['QuestionID']] for q in block.get('BlockElements', [])
                                       if q['Type'] == 'Question']
    return found


BLOCKS = blocks()
INTRO = {t: plain(BLOCKS[intro][0]['QuestionText']) for t, (intro, _, _) in TREATMENTS.items()}
DECISION = {t: plain(BLOCKS[decision][0]['QuestionText']) for t, (_, decision, _) in TREATMENTS.items()}
SLIDER_LABEL = plain(next(iter(BLOCKS['Decision - Stock Market - High Conflict'][0]['Choices'].values()))['Display'])
BELIEF = re.sub(r'\s*Minimum:\s*€\s*Maximum:\s*€\s*Belohnung:\s*€\s*$', '',
                plain(BLOCKS['Default Question Block'][0]['QuestionText']))
PREFERENCES = {frame: plain(BLOCKS[f'Preferences - {frame}'][0]['QuestionText']) for frame in ('Stock Market',
                                                                                              'Community')}
PREFERENCE_LABELS = [plain(c['Display']) for c in BLOCKS['Preferences - Stock Market'][0]['Choices'].values()]


def frame(row):
    return TREATMENTS[row['treatment']][2]


def before(event, previous, rows):
    if event['stage'] == 'conditional' and previous is not None and previous['stage'] == 'transfer':
        belief = next(r for r in rows if r['stage'] == 'belief')
        return [BELIEF, f"Ihre Angabe: Minimum: {shared.guess(belief, 'bound_1')}€, "
                        f"Maximum: {shared.guess(belief, 'bound_2')}€.", PREFERENCES[frame(event)]]
    return []


def sentence(row):
    if row['stage'] == 'transfer':
        # The slider label is in the first person ("Ich überweise:"); the text uses the second person, as the
        # decision question does ("Wie viele Euro wollen Sie ... überweisen?").
        assert SLIDER_LABEL == 'Ich überweise:'
        return f"Sie überweisen: {shared.mark(row['response'])}€."
    return f"Sie überweisen: {shared.mark(row['response'])}€."


def validate(rows):
    stages = [r['stage'] for r in rows if r['response_order']]
    if stages != ['transfer'] + ['conditional'] * 11:
        raise ValueError('One transfer, then eleven conditional transfers')


def fields(rows):
    belief = next(r for r in rows if r['stage'] == 'belief')
    low, high = shared.parts(belief['response']).values()
    return {'belief_interval': {'question': BELIEF, 'minimum': int(low), 'maximum': int(high)}}


def metadata(rows):
    return {'session_designation': 'Study 2: the online cooperation game',
            'text_contents': 'the game description of the person\'s version, the transfer, the belief (both bounds '
                             'marked as guesses) and the eleven conditional transfers', 'language': 'de',
            'incentive_type': 'real for 2 in 50 participants', 'economic_choices': 12,
            'supervised_targets': 'the transfer, the two bounds of the belief (guesses) and the conditional transfers',
            'omissions': ['consent page', 'the six ratings of the game (Situational Interdependence Scale) after the '
                          'description', 'the Honesty-Humility items and demographics at the end',
                          'the interactive reward display of the belief page'],
            'worded_by_us': ['"Ihre Angabe: Minimum: <<...>>€, Maximum: <<...>>€." for the belief slider',
                             '"Sie überweisen: <<...>>€." for the transfer (the slider label reads "Ich '
                             'überweise:") and for each conditional slider'],
            'data_redistribution_permission': 'OSF project br8kf (public; no license stated)'}


def study(rows):
    return shared.Study(experiment=EXPERIMENT, preamble=shared.parts_preamble(lambda rows: [INTRO[rows[0]['treatment']]], 'Teil {}'),
                        # Rule 5 (structure): Teil 1 (one transfer), Teil 2 (the conditional transfers).
                        before=shared.with_parts(before, 'Teil {}', first_in_preamble=True, anchor='Sie werden nun das'),
                        sentences={'transfer': sentence, 'conditional': sentence},
                        question_sep={'transfer': '\n\n', 'conditional': ' '}, validate=validate, fields=fields,
                        metadata=metadata, shown_stages=SHOWN, private_values=lambda rows: [rows[0]['treatment']])


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study)


def generate():
    return shared.write_zip(HERE, build_records())
