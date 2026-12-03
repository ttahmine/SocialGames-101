"""Dorrough, Bick, Bring, Brockers, Butz & Schneider (2022), Study 4 (OSF zagkd): the trustors' part of an
incentivized trust game. The shared rules and the record format are in scripts/render_prompts.py. Standard
library only; never trains a model.

Participants (a German online panel) answered the survey in German. Every paragraph of the text is read from the
trustors' Qualtrics survey (original_data/qualtrics/Survey_Part_2_Trustors.qsf), HTML removed, except the
response sentence "Sie transferieren ... Taler." (worded by us) and two values the shared data do not hold:

- ORDER ASSUMED. The ten trustees (Person B1-B10) were shown in random order (Qualtrics block randomizer, all 10
  blocks, evenly presented); the order is not in the shared data. The text uses the order B1, B2, ..., B10.
- The word for each trustee's caring level ("Caring Level B<k> Name") came into the survey from outside and was
  dropped from the clean data. The text uses the words the same survey sets for the caring levels of Persons A-J
  (1 überhaupt nicht, 2 ein wenig, 3 etwas, 4 sehr, 5 äußerst).
"""
from functools import lru_cache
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
from scripts.render_prompts import item, mark

HERE = Path(__file__).resolve().parent
SURVEY = HERE / 'original_data' / 'qualtrics' / 'Survey_Part_2_Trustors.qsf'
EXPERIMENT = 'dorrough2022_trust_game_study4'
EXPERIMENTS = {'exp1.csv': EXPERIMENT}
FIELDS = standard_fields(['participant_id', 'session_status', 'role', 'game', 'stage', 'response_order',
                          'partner_type', 'question_id', 'question', 'response_set', 'response', 'age', 'gender'])
TEXT_STAGES = ('transfer',)
SHOWN_STAGES = ('expectation',)
TRUSTEES = 10
# Questions on each trustee's page (QIDs of the info text, the transfer and the belief), Person B1-B10.
TRUSTEE_QIDS = [('QID13', 'QID12', 'QID14')] + [(f'QID{56 + 3 * i}', f'QID{57 + 3 * i}', f'QID{58 + 3 * i}')
                                                 for i in range(9)]
INSTRUCTIONS, INFO = 'QID5', 'QID11'
STANCE = {'1': 'legal', '2': 'illegal'}   # trustee_stance, as recoded in Analyses_Study4.do from StanceB<k>
CARING_FLOW_FIELD = 'Caring Level A Name'  # the survey's own words for caring levels 1-5 (Persons A-J)


def to_paragraphs(markup):
    """Qualtrics HTML -> paragraphs: tags removed, line breaks inside a paragraph joined, spaces collapsed."""
    markup = re.sub(r'(?i)<br\s*/?>\s*(<br\s*/?>)', '\n\n', markup)
    markup = re.sub(r'(?i)</div>|</p>', '\n\n', markup)
    text = html.unescape(re.sub(r'<[^>]+>', '', markup)).replace('\xa0', ' ')
    return [' '.join(p.split()) for p in re.split(r'\n\s*\n', text) if p.strip()]


@lru_cache(maxsize=None)
def survey():
    data = json.loads(SURVEY.read_text(encoding='utf-8'))
    questions = {e['PrimaryAttribute']: e['Payload'] for e in data['SurveyElements'] if e['Element'] == 'SQ'}
    flow = next(e for e in data['SurveyElements'] if e['Element'] == 'FL')['Payload']
    return questions, flow


def question_text(qid):
    return to_paragraphs(survey()[0][qid]['QuestionText'])


@lru_cache(maxsize=None)
def caring_words():
    """{level: word} from the survey flow's branches that set 'Caring Level A Name' for levels 1-5."""
    words = {}

    def walk(nodes):
        for node in nodes:
            if node['Type'] == 'Branch':
                cond = node['BranchLogic']['0']['0']
                for sub in node.get('Flow', []):
                    for data in sub.get('EmbeddedData', []) if sub['Type'] == 'EmbeddedData' else []:
                        if data['Field'] == CARING_FLOW_FIELD and cond.get('LeftOperand') == 'Caring Level A':
                            words[cond['RightOperand']] = data['Value']
            walk(node.get('Flow', []))
    walk(survey()[1]['Flow'])
    assert sorted(words) == ['1', '2', '3', '4', '5'], words
    return words


def trustee_page(k, stance, caring):
    """Person B<k>'s information as shown: the survey text with the piped values filled in (stance 'legal' or
    'illegal', caring level '1'-'5')."""
    (paragraph,) = question_text(TRUSTEE_QIDS[k - 1][0])
    filled = (paragraph.replace(f'${{e://Field/Stance%20B{k}}}', stance)
              .replace(f'${{e://Field/Caring%20Level%20B{k}%20Name}}', caring_words()[caring])
              .replace(f'${{e://Field/Caring%20Level%20B{k}}}', caring))
    assert '${' not in filled, filled
    return filled


def transfer_question(k):
    (text,) = question_text(TRUSTEE_QIDS[k - 1][1])
    return text


def belief_question(k):
    (text,) = question_text(TRUSTEE_QIDS[k - 1][2])
    return text


def partner_number(row):
    return int(row['question_id'].rsplit('_B', 1)[1])


def preamble(rows):
    return question_text(INSTRUCTIONS) + question_text(INFO)


def before(event, previous, rows):
    stance, caring = (dict(p.split('=') for p in event['partner_type'].split('; '))[f'type_{i}'] for i in (1, 2))
    return [trustee_page(partner_number(event), stance, caring)]


def after(event, rows):
    k = partner_number(event)
    (belief,) = [r for r in rows if r['stage'] == 'expectation' and partner_number(r) == k]
    return [f"{belief['question']} Sie erwarten {shared.guess(belief)} Taler."]


def in_prompt_text(row):
    return row['stage'] in TEXT_STAGES


def validate(rows):
    game = [r for r in rows if r['response_order'] != '']
    if [partner_number(r) for r in game] != list(range(1, TRUSTEES + 1)):
        raise ValueError('Ten transfers, to Person B1-B10 in the assumed order')


def fields(rows):
    return {'expectations': [dict(item(r, int(r['response'])), partner=f'B{partner_number(r)}')
                             for r in rows if r['stage'] == 'expectation'],
            'ratings': [dict(item(r, int(r['response'])), item=r['question_id']) for r in rows
                        if r['stage'] == 'rating']}


OMISSIONS = [
    'consent and the welcome page of part 2',
    'the first section of part 2: ten people (Person A-J), each with a stance on one social issue and how '
    'important the issue is to them, each rated on six statements; shown in two random-order sets of five '
    '(the ratings are in the field "ratings"; their order is not recorded either)',
    'the four comprehension questions on the trust game (a wrong answer could not be submitted; the answers are '
    'not in the shared data)',
    'the "Instruktionen erneut anzeigen" button on the comprehension page, which reopened a summary of the '
    'instructions',
    'the questionnaires after the trust game (attitude stability and ambivalence ratings of fictitious people, '
    'the participant\'s own attitudes): not in the shared data',
    'part 1 of the study, about a week earlier (the participant\'s own stance on and caring about the ten issues, '
    'age and gender)',
]


def metadata(rows):
    return {'session_designation': 'part 2 of 2 (part 1, not included, about a week earlier)',
            'text_contents': 'trust game instructions (role A, the trustor) and ten transfers to Person B1-B10, '
                             'each after the trustee\'s stance on and caring about installing wind turbines in '
                             'the North Sea, each followed by the expected back-transfer (marked as a guess)',
            'language': 'de', 'incentive_type': 'real', 'economic_choices': TRUSTEES,
            'supervised_targets': 'ten transfers (0-3 Taler) and ten expected back-transfers (guesses)',
            'decision_order': 'ORDER ASSUMED: the ten trustee pages were shown in random order and the order is '
                              'not in the shared data; the text uses Person B1-B10 in turn',
            'assumed_text': ['the word for each trustee\'s caring level (e.g. "sehr" in "Person B1 ist also das '
                             'Thema ... sehr wichtig"): the value came into the survey from outside and is not in '
                             'the shared data; the text uses the survey\'s own words for caring levels 1-5 of '
                             'Persons A-J'],
            'worded_by_us': ['the transfer sentence "Sie transferieren ... Taler." and the expectation sentence "Sie '
                             'erwarten ... Taler."'],
            'omissions': list(OMISSIONS),
            'data_redistribution_permission': 'OSF project zagkd is licensed CC BY 4.0'}


STUDY = shared.Study(experiment=EXPERIMENT, preamble=preamble, before=before, after=after,
                     sentences={'transfer': lambda r: f"Sie transferieren {mark(r['response'])} Taler."},
                     validate=validate, fields=fields, metadata=metadata, shown_stages=SHOWN_STAGES)


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', lambda rows: STUDY)


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    generate()
