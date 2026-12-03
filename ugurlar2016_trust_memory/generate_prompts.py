"""Uğurlar, Posten & Zürn, trust games with close and distant partners (2017-2020): the study-specific part of the
prompts. The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never
trains a model.

Six of the eight studies have a trust game (the participant is Participant A and sends part of an endowment):
trust_project_2_2, trust_project_2_3, self_recall, trust_to6 and dw_1.

The text is read from the Word exports of the Qualtrics surveys (original_data/materials/*.docx; no .qsf exists):
the screens the participant's condition showed, in survey order. Three things are not the survey's own text, and
every record lists them in metadata:

- ORDER ASSUMED. Each participant answered 8 of 15 trust-game rounds (one good per round), drawn and ordered by a
  Qualtrics block randomizer, and the exports have no display-order columns. Which rounds were shown is known (the
  answered columns); the text puts them in the order the survey lists the blocks. In self_recall the close and the
  distant part were also counterbalanced without a record of the order; the text assumes the close part came first.
  dw_1 records that order (`order`).
- "[initials]" stands for the initials the participant typed for the imagined person, which later screens repeat
  (trust_to7: "[nickname]" for the nickname of the future self, "[your five answers]" for the five similarities or
  differences). These answers are not kept, because they could identify a person.
- The lead word "Options:" and the response sentence "You choose ...", and the SVO items' options, which were
  pictures.
"""
from functools import lru_cache
import csv
import json
from pathlib import Path
import re
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.wording import fix_counts, second_person_en
from scripts import qualtrics_docx as D
from scripts.render_prompts import item, mark, questionnaire_text

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
MATERIALS = ORIGINAL / 'materials'
FIELDS = standard_fields(['participant_id', 'session_status', 'duration', 'treatment', 'role', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'age', 'gender', 'education'])
INITIALS = '[initials]'
NICKNAME = '[nickname]'
FIVE_ANSWERS = '[your five answers]'
GAME_STAGES = ('send', 'svo')
PIPED = re.compile(r'\$\{[^}]*?/ChoiceTextEntryValue\}|\$\{q://QID\d+/ChoiceTextEntryValue\}|'
                   r'\[QID\d+-ChoiceTextEntryValue\]')
OPTION = re.compile(r'^(.*?)\s*\((\d+)\)\s*$')
ENTRY = re.compile(r'^_{5,}$')
# The SVO Slider Measure (Murphy, Ackermann & Handgraaf, 2011): six items shown as pictures, in a fixed order (one
# block, not randomized); the options (you, the other) as read from the pictures in the Word exports (regions 1-9).
SVO_ITEMS = {
    'Q723': [(85, 85), (85, 76), (85, 68), (85, 59), (85, 50), (85, 41), (85, 33), (85, 24), (85, 15)],
    'Q725': [(85, 15), (87, 19), (89, 24), (91, 28), (93, 33), (94, 37), (96, 41), (98, 46), (100, 50)],
    'Q727': [(50, 100), (54, 98), (59, 96), (63, 94), (68, 93), (72, 91), (76, 89), (81, 87), (85, 85)],
    'Q729': [(50, 100), (54, 89), (59, 79), (63, 68), (68, 58), (72, 47), (76, 36), (81, 26), (85, 15)],
    'Q731': [(100, 50), (94, 56), (88, 63), (81, 69), (75, 75), (69, 81), (63, 88), (56, 94), (50, 100)],
    'Q733': [(100, 50), (98, 54), (96, 59), (94, 63), (93, 68), (91, 72), (89, 76), (87, 81), (85, 85)],
}
SVO_OPTIONS = 'Options (you - the other): '

DESCRIPTION = 'Trust Game Description'
CLOSE = ['Closeness', 'Trust Game Intro Close', 'TG_Close_']
DISTANT = ['Distance', 'Trust Game Intro Distant', 'TG_Distant_']
SVO = ['SVO intro', 'SVO Sliders']


def two_parts(first, second, end):
    return [DESCRIPTION, *first, 'New Pair', *second, end, *SVO]


# Per study: Word export, the blocks the participant's condition showed (in order; 'TG_Close_' stands for every
# trust-game block of that partner, in the export's order), the partner of each part, and the order note.
STUDIES = {
    'trust_project_2_2': dict(
        exp='exp1.csv', prefix='TP22', docx='PU_TrustProject2_2_270917.docx',
        blocks=lambda t: [DESCRIPTION, *(CLOSE if t == 'close' else DISTANT)],
        order_note='8 of the 15 rounds were drawn and shown in random order and the export has no display-order '
                   'columns; the text uses the order of the survey export'),
    'trust_project_2_3': dict(
        exp='exp2.csv', prefix='TP23', docx='TrustProject2_3_21022018.docx',
        blocks=lambda t: [DESCRIPTION, *CLOSE],
        order_note='8 of the 15 rounds were drawn and shown in random order and the export has no display-order '
                   'columns; the text uses the order of the survey export'),
    'self_recall': dict(
        exp='exp3.csv', prefix='SR', docx='SelfRecall_25092018.docx',
        blocks=lambda t: two_parts(CLOSE, DISTANT, 'Closeness Condition first'),
        order_note='the close and the distant part were shown in random order (counterbalanced) without a record of '
                   'which came first, and within each part 8 of the 15 rounds were drawn and shown in random order '
                   'without display-order columns; the text puts the close part first and uses the order of the '
                   'survey export within each part. The six SVO items have a fixed order'),
    'trust_to6': dict(
        exp='exp4.csv', prefix='TO6', docx='PA_TRUST_TO6_26092018.docx',
        blocks=lambda t: ['Distant Other', DESCRIPTION, 'Trust Game Intro Close', 'TG_Close_'],
        partner={'TG_Close_': 'someone from daily life'},
        order_note='8 of the 15 rounds were drawn and shown in random order and the export has no display-order '
                   'columns; the text uses the order of the survey export'),
    # trust_to7 (the partner is the participant's own future self) is not included: it is not a game with another
    # person (tahmineh, 2026-12-01).
    'dw_1': dict(
        exp='exp5.csv', prefix='DW1', docx='PU_DW_1_090720.docx', skip={'Q616'},
        blocks=lambda t: (two_parts(CLOSE, DISTANT, 'Closeness Condition first') if t == 'close first' else
                          two_parts(DISTANT, CLOSE, 'Distant Condition First')),
        order_note='the order of the close and the distant part is recorded (treatment); within each part 8 of the '
                   '15 rounds were drawn and shown in random order and the export has no display-order columns, so '
                   'the text uses the order of the survey export. The six SVO items have a fixed order'),
}
for _name, _spec in STUDIES.items():
    _spec['experiment'] = f'ugurlar2016_trust_memory_{_name}'
    _spec.setdefault('partner', {'TG_Close_': 'close', 'TG_Distant_': 'distant'})
    _spec.setdefault('skip', set())
    _spec.setdefault('stand_in', INITIALS)
    _spec.setdefault('entry_stand_ins', {})


def paragraphs(body, stand_in=INITIALS):
    """A question's text from the Word export: blank lines separate paragraphs; a single line break (the export's
    hard wrap) is joined; piped initials become [initials] (or the study's stand-in)."""
    body = PIPED.sub(stand_in, body)
    return [' '.join(p.split()) for p in re.split(r'\n\s*\n', body) if p.strip()]


@lru_cache(maxsize=None)
def survey(study):
    """[(block name, [question])] from the Word export; a question is {'tag', 'body', 'options', 'entry'}.
    Timing questions are left out."""
    result, block, question = [], None, None
    for raw in D.word_paragraphs(MATERIALS / STUDIES[study]['docx']):
        text = raw.strip()
        if text.startswith('Start of Block: '):
            block = (text[len('Start of Block: '):].strip(), [])
            result.append(block)
            question = None
            continue
        if block is None or not text or text.startswith('End of Block') or text == 'Page Break':
            continue
        if question is not None and ENTRY.match(text):
            question['entry'] = True
            continue
        option = OPTION.match(text)
        if question is not None and option and '\n' not in text:
            question['options'].append(' '.join(option.group(1).split()))
            continue
        tag, _, body = text.partition(' ') if ' ' in text.split('\n')[0] else text.partition('\n')
        question = {'tag': tag, 'body': body, 'options': [], 'entry': False}
        block[1].append(question)
    for _, questions in result:
        questions[:] = [q for q in questions if q['body'].strip() != 'Timing']
    return result


def display_tags(study):
    """Tags of the text-only screens (no options, no entry field); the export stores a placeholder for them."""
    return {q['tag'] for _, qs in survey(study) for q in qs if not q['options'] and not q['entry']}


def source_roles(study):
    with (ORIGINAL / 'source_codebook.csv').open(encoding='utf-8', newline='') as stream:
        return [r for r in csv.DictReader(stream) if r['study'] == study]


@lru_cache(maxsize=None)
def labels(study):
    return json.loads((ORIGINAL / f'{study}_question_labels.json').read_text(encoding='utf-8'))


def normalized(text):
    return ' '.join(PIPED.sub(INITIALS, text.replace('\xa0', ' ')).replace(' :', ':').split())


@lru_cache(maxsize=None)
def trust_columns(study):
    """{(block, tag): data column} for the trust-game questions. The export renamed the questions, so the k-th
    trust-game question of the survey is matched to the k-th "Among ..." column of the data, and the wording and
    options are checked to agree."""
    questions = [(name, q) for name, qs in survey(study) for q in qs if name.startswith(('TG_Close_', 'TG_Distant_'))]
    columns = [r['column'] for r in source_roles(study) if r['question'].startswith('Among ')]
    assert len(questions) == len(columns), (study, len(questions), len(columns))
    out = {}
    for (name, q), column in zip(questions, columns):
        label = labels(study)[column]
        assert normalized(q['body']) == normalized(label['label']), (study, name, q['body'], label['label'])
        assert q['options'] == [v.strip() for v in label['values'].values()], (study, column)
        out[(name, q['tag'])] = column
    return out


def svo_columns(study, tag):
    """The nine region columns of an SVO item, region 1 to 9."""
    columns = [c for c in labels(study) if c.startswith(f'{tag}_')]
    columns.sort(key=lambda c: int(c.rsplit('_', 1)[1]))
    assert len(columns) == 9, (study, tag, columns)
    return columns


def expand(study, name):
    if name.endswith('_'):
        return [b for b, _ in survey(study) if b.startswith(name)]
    return [name]


@lru_cache(maxsize=None)
def plan(study, treatment):
    """What the participant saw, in order: ('text', paragraph) and ('slot', column, stage, question, partner,
    options) items. Recall questions, ratings and questionnaires are left out (fields beside the text)."""
    spec = STUDIES[study]
    blocks = dict(survey(study))
    items = []
    for group in spec['blocks'](treatment):
        for name in expand(study, group):
            for q in blocks[name]:
                if q['tag'] in spec['skip']:
                    continue
                if (name, q['tag']) in trust_columns(study):
                    partner = next(v for k, v in spec['partner'].items() if name.startswith(k))
                    items.append(('slot', trust_columns(study)[(name, q['tag'])], 'send',
                                  '\n\n'.join(paragraphs(q['body'], spec['stand_in'])), partner,
                                  ' | '.join(q['options'])))
                elif q['tag'] in SVO_ITEMS:
                    number = list(SVO_ITEMS).index(q['tag']) + 1
                    options = ' | '.join(f'{a}-{b}' for a, b in SVO_ITEMS[q['tag']])
                    items.append(('slot', q['tag'], 'svo', f'{number}. {SVO_OPTIONS}{options}', '', options))
                else:
                    # Text screens, the prompts for the initials, and the SVO example (its click is not a decision).
                    items += [('text', p) for p in paragraphs(q['body'], spec['stand_in'])]
                    if q['entry']:
                        items.append(('text', spec['entry_stand_ins'].get(q['tag'], spec['stand_in'])))
    return items


def slots(study, treatment):
    return [i for i in plan(study, treatment) if i[0] == 'slot']


def shown_before(study, treatment, answered):
    """{column: paragraphs shown since the previous answered slot}; the first answered slot's are the preamble.
    Rounds a participant was not given are skipped (8 of 15 per partner)."""
    out, pending = {}, []
    for entry in plan(study, treatment):
        if entry[0] == 'text':
            pending.append(entry[1])
        elif entry[1] in answered:
            out[entry[1]] = pending
            pending = []
    return out


def sentence(row):
    if not row['response']:
        return 'You choose nothing.'
    if row['stage'] == 'svo':
        return f"You choose {mark(row['response'])}."
    return (f"Options: {fix_counts(row['response_set'].replace(' | ', '; '))}. "
            f"You choose {mark(fix_counts(row['response']))}.")


# Rule 5 (structure): the task title "Task 1: Economic Decision" is printed as "Part 1".
HEADINGS = [(r'Task (\d): Economic Decision', r'Part \1')]


def make_study(study, rows):
    spec = STUDIES[study]
    treatment = rows[0].get('treatment', '')
    game = [r for r in rows if r['response_order'] != '']
    shown = shown_before(study, treatment, {r['question_id'] for r in game})

    def preamble(rows):
        return [second_person_en(p) for p in shown[game[0]['question_id']]]

    def before(event, previous, rows):
        return [] if previous is None else [second_person_en(p) for p in shown[event['question_id']]]

    def validate(rows):
        expected = [s[1] for s in slots(study, treatment)]
        got = [r['question_id'] for r in rows if r['response_order'] != '']
        if got != [c for c in expected if c in got]:
            raise ValueError('Game responses follow the (assumed) survey order')

    def fields(rows):
        others = [r for r in rows if r['response_order'] == '']
        return {'recall': [dict(item(r), question_id=r['question_id']) for r in others if r['stage'] == 'recall'],
                'questionnaire': [dict(item(r), stage=r['stage'], question_id=r['question_id']) for r in others
                                  if r['stage'] != 'recall'],
                'questionnaire_text': questionnaire_text(
                    [(r['question'], r['response_set'], r['response']) for r in others],
                    'Besides the decisions, the participant answered (in survey order):')}

    def metadata(rows):
        sends = sum(1 for r in rows if r['stage'] == 'send')
        return {'session_designation': 'full session' if rows[0]['session_status'] == 'complete'
                else 'incomplete session',
                'language': 'en', 'incentive_type': 'hypothetical', 'role': 'Participant A (trustor)',
                'economic_choices': sum(1 for r in rows if r['stage'] in GAME_STAGES),
                'supervised_targets': 'the amounts sent in the trust game (one of the listed amounts per round)' +
                                      (' and the six SVO choices' if any(r['stage'] == 'svo' for r in rows) else ''),
                'trust_game_rounds': sends,
                'decision_order': 'ORDER ASSUMED: ' + spec['order_note'],
                'stand_ins': ([f'"{NICKNAME}" for the nickname the participant typed for the future self, and '
                               f'"{FIVE_ANSWERS}" for the five similarities or differences they typed (not kept, '
                               'because they could identify someone)'] if study == 'trust_to7' else
                              [f'"{INITIALS}" for the initials the participant typed for the imagined person (not '
                               'kept, because they could identify someone)']),
                'wording_source': 'Word export of the Qualtrics survey (no .qsf available)',
                'worded_by_us': ['the lead word "Options:" before the listed amounts and the response sentence '
                                 '"You choose ..."'] +
                                ['the answer labels in the second person (on screen in the first person, e.g. "Among 10 '
                                 'apples, I send [initials]:" -> "Among 10 apples, you send [initials]:"), and typos '
                                 'corrected (scripts/wording.py)'] +
                                (['the SVO items, shown as pictures: "<n>. Options (you - the other): 85-85 | ..."']
                                 if study in ('self_recall', 'dw_1') else []),
                'omissions': OMISSIONS[study],
                'data_redistribution_permission': 'unpublished study shared by the author; licence not yet agreed'}

    return shared.Study(experiment=spec['experiment'], headings=HEADINGS, sentences={s: sentence for s in GAME_STAGES},
                        preamble=preamble, before=before, validate=validate, fields=fields, metadata=metadata,
                        question=lambda r: second_person_en(r['question']), answer_text=fix_counts,
                        question_sep={s: '\n\n' for s in GAME_STAGES})


COMMON_OMISSIONS = ['the consent page', 'pictures (the example screens of Participant A and B under the game '
                    'description)']
RECALL = ('the recall questions after the decisions ("I have sent [initials] ..... <goods>."): in the field '
          '"recall"')
OMISSIONS = {
    'trust_project_2_2': COMMON_OMISSIONS + [RECALL, 'the closeness rating, the difficulty rating and background '
                                             'questions: in the field "questionnaire"'],
    'trust_project_2_3': COMMON_OMISSIONS + [RECALL, 'the closeness rating, the difficulty rating, the '
                                             'self-construal scale and background questions: in the field '
                                             '"questionnaire"'],
    'self_recall': COMMON_OMISSIONS + [
        RECALL + ' (after each part, before "The second round will be with another Participant B.")',
        'between the trust games and the SVO items: the closeness and difficulty ratings, the self-concept clarity '
        'scale and the "me / not me" trait task (49 adjectives in random order): in the field "questionnaire"',
        'the processing-speed task and background questions after the SVO items: in the field "questionnaire"',
        'the SVO example (a picture with one option marked, which participants could click; not a decision)'],
    'trust_to6': COMMON_OMISSIONS + [
        'the me/other allocation task between the prompt for the initials and the trust game (a rule, SI or AL, '
        'then problems with a correct answer): in the field "questionnaire"',
        RECALL, 'the identity questionnaire, the closeness rating and background questions: in the field '
        '"questionnaire"'],
    'trust_to7': ['the consent page', RECALL.replace('[initials]', NICKNAME),
                  'the similarity rating of the future self, the self-concept clarity scale and background questions: '
                  'in the field "questionnaire"'],
    'dw_1': COMMON_OMISSIONS + [
        'the vowel-search question at the start of "New Pair": in the field "questionnaire"',
        'between the trust games and the SVO items: the closeness ratings and the self-concept clarity scale: in '
        'the field "questionnaire"',
        'the processing-speed task and background questions after the SVO items: in the field "questionnaire"',
        'the SVO example (a picture with one option marked, which participants could click; not a decision)'],
}


def in_prompt_text(row):
    return row['stage'] in GAME_STAGES


def build_records():
    records = []
    for name, spec in STUDIES.items():
        path = HERE / 'processed_data' / spec['exp']
        if path.exists():
            records += shared.build(path, lambda rows, name=name: make_study(name, rows))
    return records


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    print(f'Generated {len(generate())} records; training and publication remain disabled.')
