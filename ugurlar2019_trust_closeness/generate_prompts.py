"""Uğurlar & Posten, DFG trust studies (2019-2020): the study-specific part of the prompts. The shared rules and the
record format are in scripts/render_prompts.py. Standard library only; never trains a model.

The text is rebuilt from each study's Qualtrics survey (original_data/materials/*.qsf) with
scripts/qualtrics_flow.py: the screens the participant's condition showed, in flow order, HTML and images removed.
Three things are not the survey's own text, and every record lists them in metadata:

- ORDER ASSUMED. The return decisions (one page per amount in ACP_DFG_7 and ACP_DFG_12) were shown in random order
  (Qualtrics block randomizers), and the exports have no display-order columns. The text uses the order the survey
  file lists the blocks in, which is the order of the amounts. ACP_DFG_16 has a fixed order (one form).
- "[initials]" stands for the initials the participant typed for the imagined person (#1 or #100 on their list),
  which later screens repeat. The initials are not kept, because they could identify a person.
- The response sentences ("You would send back ... dollars.") are ours; ACP_DFG_7's five similarities or
  differences, typed by the participant, are not kept either ("[your five answers]").
"""
from functools import lru_cache
import json
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.wording import second_person_en
from scripts import qualtrics_flow as Q
from scripts import qualtrics_docx as D
from scripts.render_prompts import item, mark, questionnaire_text

HERE = Path(__file__).resolve().parent
MATERIALS = HERE / 'original_data' / 'materials'
FIELDS = standard_fields(['participant_id', 'session_status', 'duration', 'treatment', 'role', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'age', 'gender', 'education'])
INITIALS = '[initials]'
YOUR_ANSWER = '[your answer]'
# ACP_DFG_1 and 2 (Word exports only): the partner of each block of return decisions, in the export's order.
PARTNERS_1 = {'immediate kin': 'immediate kin', 'close friend': 'close friend', 'extended kin': 'extended kin',
              'acquaintance': 'acquaintance', 'in-group': 'person from my state',
              'out-group': 'person from another state'}
PARTNERS_2 = {'immediate': 'immediate kin', 'immeadiate': 'immediate kin', 'extended': 'extended kin',
              'close': 'close friend', 'acq': 'acquaintance', 'ingroup': 'person from my state',
              'outgroup': 'person from another state'}
DOCX_TAGS = ['game_description', 'close_initial', 'Closeness manipulati', 'Device', 'Navigate', 'Edu', 'Gender',
             'Age', 'Native', 'Open', 'consent', *PARTNERS_1, 'immeadiate_2',
             *[f'{p}_{k}' for p in ('immediate', 'extended', 'close', 'acq', 'ingroup', 'outgroup') for k in range(1, 7)]]
FIVE_ANSWERS = '[your five answers]'
GAME_STAGES = ('return', 'practice send', 'practice return', 'svo')
# ACP_DFG_5: the six SVO Slider Measure items (Murphy, Ackermann & Handgraaf, 2011), shown as pictures; the nine
# options of each, (you, the other), read from the pictures in the Word export (regions 1-9, left to right).
SVO_ITEMS = {
    'SVO_one': [(85, 85), (85, 76), (85, 68), (85, 59), (85, 50), (85, 41), (85, 33), (85, 24), (85, 15)],
    'SVO_two': [(85, 15), (87, 19), (89, 24), (91, 28), (93, 33), (94, 37), (96, 41), (98, 46), (100, 50)],
    'SVO_three': [(50, 100), (54, 98), (59, 96), (63, 94), (68, 93), (72, 91), (76, 89), (81, 87), (85, 85)],
    'SVO_four': [(50, 100), (54, 89), (59, 79), (63, 68), (68, 58), (72, 47), (76, 36), (81, 26), (85, 15)],
    'SVO_five': [(100, 50), (94, 56), (88, 63), (81, 69), (75, 75), (69, 81), (63, 88), (56, 94), (50, 100)],
    'SVO_six': [(100, 50), (98, 54), (96, 59), (94, 63), (93, 68), (91, 72), (89, 76), (87, 81), (85, 85)],
}
SVO_OPTIONS = 'Options (you - [initials]): '

# Per study: survey, embedded data from the treatment, and the answered questions that are game responses.
# 'game' and 'practice' map a survey question (export tag) to its stage; 'forms' lists form questions whose
# fields are separate data columns (<tag>_<choice>); every other question is a single column named by its tag.
STUDIES = {
    'acp_dfg_1': dict(
        exp='exp1.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_1', prefix='DFG1', rounds=True,
        docx='ACP_DFG_1_632019.docx', unit='dollars', verb='send back', embedded=lambda t: {},
        practice={'Q231': 'practice send', 'Q232': 'practice return'}, game=PARTNERS_1,
        order_note='the six partner blocks (immediate kin, close friend, extended kin, acquaintance, a person from '
                   'your state, a person from another state) were shown in random order and the export has no '
                   'display-order columns; the text uses the order of the survey export'),
    'acp_dfg_2': dict(
        exp='exp2.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_2', prefix='DFG2', rounds='end',
        docx='ACP_DFG_2_22042019.docx', unit='dollars', verb='send back', embedded=lambda t: {},
        practice={'Q231': 'practice send', 'Q232': 'practice return'}, game=PARTNERS_2,
        order_note='the 36 return pages (six partners, Participant A sends $1-$6) were shown in random order and '
                   'the export has no display-order columns; the text uses the order of the survey export (by '
                   'partner; within immediate kin, $2-$6 then $1, as the export lists them)'),
    'acp_dfg_5': dict(
        exp='exp3.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_5', prefix='DFG5',
        qsf='ACP_DFG_5_11142019.qsf',
        embedded=lambda t: {'close': {'close': '1', 'distant': '2'}[t.split(', ')[0]],
                            'trust': {'accepts': '1', 'refuses': '2', 'no answer shown': '3'}[t.split(', ')[1]]},
        practice={}, game={tag: 'svo' for tag in SVO_ITEMS},
        order_note='the six SVO items were shown in random order and the export has no display-order columns; the '
                   'text uses the standard item order 1-6'),
    'acp_dfg_7': dict(
        exp='exp4.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_7', prefix='DFG7',
        qsf='ACP_DFG_7_031219.qsf', unit='dollars', verb='send back',
        embedded=lambda t: {'closeness': {'control': '1', 'close': '2', 'distant': '3'}[t]},
        practice={'Q231': 'practice send', 'Q232': 'practice return'},
        game={f'outgroup_{k}': 'return' for k in range(1, 7)},
        order_note='the six return pages (Participant A sends $1-$6) were shown in random order and the export '
                   'has no display-order columns; the text uses $1, $2, ..., $6'),
    'acp_dfg_12': dict(
        exp='exp5.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_12', prefix='DFG12',
        qsf='ACP_DFG_12_020320.qsf',
        embedded=lambda t: {'close': {'close': '1', 'distant': '2'}[t.split(', ')[0]],
                            'game': {'time': '1', 'money': '2'}[t.split(', ')[1]]},
        practice={'Q118': 'practice send', 'Q122': 'practice return', 'Q139': 'practice send',
                  'Q143': 'practice return'},
        game={**{f'time_{k}': 'return' for k in range(6)}, **{f'money_{k}': 'return' for k in range(6)}},
        order_note='the six return pages (Participant A sends or helps 0-5) were shown in random order and the '
                   'export has no display-order columns; the text uses 0, 1, ..., 5'),
    'acp_dfg_16': dict(
        exp='exp6.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_16', prefix='DFG16',
        qsf='ACP_DFG_16_180620.qsf', unit='dollars', verb='send back',
        embedded=lambda t: {'close': {'close': '1', 'distant': '2'}[t]},
        practice={}, game={'QID493': 'return'},
        order_note='fixed order: the six returns are one form, in the order of the amounts'),
}
STAGE_BY_EXP = {spec['exp']: name for name, spec in STUDIES.items()}


def unit(study, treatment):
    if study == 'acp_dfg_12':
        return ('blocks', 'complete') if treatment.endswith('time') else ('dollars', 'send back')
    return STUDIES[study]['unit'], STUDIES[study]['verb']


def partner_of(study, tag):
    """The partner of a return decision in ACP_DFG_1 and 2 (None for the other studies)."""
    if study == 'acp_dfg_1':
        return PARTNERS_1.get(tag)
    if study == 'acp_dfg_2':
        base, _, number = tag.rpartition('_')
        return PARTNERS_2.get(base) if number.isdigit() and len(number) == 1 else None
    return None


def partner_of_column(study, column):
    """The partner of a data column of a return decision (<tag>_<field>), or None."""
    tag = column.rsplit('_', 1)[0]
    if study == 'acp_dfg_1':
        tag = {'in_group': 'in-group', 'out_group': 'out-group'}.get(tag, tag.replace('_', ' '))
    return partner_of(study, tag)


def docx_plan(study):
    """ACP_DFG_1 and 2: the same items as plan(), read from the Word export (no .qsf is available)."""
    spec = STUDIES[study]
    items = []
    for block, questions in D.blocks(MATERIALS / spec['docx'], DOCX_TAGS):
        if block == 'Manipulation Check All':
            break
        for q in questions:
            tag = q['tag']
            stage = spec['practice'].get(tag) or ('return' if partner_of(study, tag) else None)
            if tag == 'consent' or not q['paragraphs']:
                continue
            if stage and q['items']:
                for choice, label in q['items'].items():
                    column = f"{tag.replace(' ', '_').replace('-', '_')}_{choice}"
                    items.append(('slot', column, stage, '\n\n'.join(q['paragraphs'] + [label])))
            elif stage:
                items.append(('slot', tag, stage, '\n\n'.join(q['paragraphs'])))
            else:
                items += [('text', p) for p in q['paragraphs']]
                if q['entry']:
                    items.append(('text', YOUR_ANSWER))   # a description the participant typed (not kept)
    return items


@lru_cache(maxsize=None)
def plan(study, treatment):
    """What the participant saw, in order: ('text', paragraph) and ('slot', column, stage, question) items."""
    spec = STUDIES[study]
    if 'docx' in spec:
        return docx_plan(study)
    items = []
    for screen in Q.screens(MATERIALS / spec['qsf'], spec['embedded'](treatment)):
        if screen['type'] in ('PageBreak', 'Timing', 'Meta') or screen.get('selector') == 'GRB':
            continue
        q, tag = screen['question'], screen['tag']
        stage = spec['game'].get(tag) or spec['practice'].get(tag)
        paragraphs = Q.to_paragraphs(q['QuestionText'], INITIALS)
        if screen['type'] == 'DB':
            items += [('text', p) for p in paragraphs]
        elif stage and screen['selector'] == 'FORM':
            for choice, value in Q.ordered_choices(q):
                question = '\n\n'.join(paragraphs + [Q.one_line(value['Display'], INITIALS)])
                items.append(('slot', f'{tag}_{choice}', stage, question))
        elif stage == 'svo':
            options = ' | '.join(f'{a}-{b}' for a, b in SVO_ITEMS[tag])
            items.append(('slot', tag, stage, f'{len([i for i in items if i[0] == "slot"]) + 1}. '
                          f'{SVO_OPTIONS}{options}'))
        elif stage:
            # A time_k question is one sentence broken over two lines; other questions keep their paragraphs.
            joiner = ' ' if tag.startswith('time_') else '\n\n'
            items.append(('slot', tag, stage, joiner.join(paragraphs)))
        elif tag in ('Q99', 'Close', 'Distant'):
            # The initials the participant typed (not kept); the prompt is the question's own text, if any.
            items += [('text', p) for p in paragraphs] + [('text', INITIALS)]
        elif screen['type'] == 'HotSpot':
            items += [('text', p) for p in paragraphs]   # the SVO example (its click is not a decision)
        elif tag in ('Q94', 'Q96'):
            items += [('text', p) for p in paragraphs] + [('text', FIVE_ANSWERS)]
        # Every other answered question (ratings, expectations, background) is a field beside the text.
    return items


def slots(study, treatment):
    return [i for i in plan(study, treatment) if i[0] == 'slot']


def before_map(study, treatment):
    """{column: paragraphs shown between the previous slot and this one}; the first slot's are the preamble."""
    out, pending = {}, []
    for entry in plan(study, treatment):
        if entry[0] == 'text':
            pending.append(entry[1])
        else:
            out[entry[1]] = pending
            pending = []
    return out


def sentence(study):
    def build(row):
        if row['stage'] == 'svo':
            return f"You choose {mark(row['response'])}."
        noun, verb = unit(study, row.get('treatment', ''))
        if row['stage'].startswith('practice'):
            return f"You enter {mark(row['response'])}." if row['response'] else 'You enter nothing.'
        if not row['response']:
            return 'You enter nothing.'
        return f"You would {verb} {mark(row['response'])} {noun}."
    return build


def make_study(study, rows):
    spec = STUDIES[study]
    treatment = rows[0].get('treatment', '')
    shown = before_map(study, treatment)
    first = next(r for r in rows if r['response_order'] != '')

    def preamble(rows):
        return [second_person_en(p) for p in shown[first['question_id']]]

    def before(event, previous, rows):
        return [] if previous is None else [second_person_en(p) for p in shown[event['question_id']]]

    def validate(rows):
        expected = [s[1] for s in slots(study, treatment)]
        got = [r['question_id'] for r in rows if r['response_order'] != '']
        if got != [c for c in expected if c in got]:
            raise ValueError('Game responses follow the (assumed) survey order')

    def fields(rows):
        others = [r for r in rows if r['response_order'] == '']
        return {'questionnaire': [dict(item(r), stage=r['stage'], question_id=r['question_id']) for r in others],
                'questionnaire_text': questionnaire_text(
                    [(r['question'], r['response_set'], r['response']) for r in others],
                    'After the decisions, the participant answered (in survey order):')}

    def metadata(rows):
        return {'session_designation': 'full session' if rows[0]['session_status'] == 'complete'
                else 'incomplete session',
                'language': 'en', 'incentive_type': 'hypothetical',
                'role': 'allocator (SVO Slider Measure)' if study == 'acp_dfg_5' else 'Participant B (trustee)',
                'economic_choices': sum(1 for r in rows if r['stage'] in ('return', 'svo')),
                'supervised_targets': 'the six SVO choices' if study == 'acp_dfg_5' else
                                      'the return decisions (strategy method); the worked example\'s entries are '
                                      'marked as practice',
                'decision_order': ('ORDER ASSUMED: ' if 'random' in spec['order_note'] else '') + spec['order_note'],
                'stand_ins': ([f'"{INITIALS}" for the initials the participant typed for the imagined person (not '
                               'kept, because they could identify someone)']
                              if study in ('acp_dfg_5', 'acp_dfg_12', 'acp_dfg_16')
                              else []) +
                             ([f'"{FIVE_ANSWERS}" for the five similarities or differences the participant typed '
                               '(not kept)'] if study == 'acp_dfg_7' else []) +
                             ([f'"{YOUR_ANSWER}" for the word or two the participant typed to describe each imagined '
                               'person (not kept)'] if 'docx' in spec else []),
                'wording_source': ('Word export of the Qualtrics survey (no .qsf available)' if 'docx' in spec
                                   else 'Qualtrics survey file (.qsf)'),
                'worded_by_us': ['the answer labels in the second person (on screen in the first person, e.g. "If '
                                 'Participant A sends $1 to me, I will send back" -> "If Participant A sends $1 to you, '
                                 'you will send back"), and typos corrected (scripts/wording.py)'] +
                                (['the SVO items, shown as pictures: "<n>. Options (you - [initials]): 85-85 | ..." '
                                  'and "You choose ..."'] if study == 'acp_dfg_5' else
                                 ['the response sentences ("You would send back ... dollars.", "You would '
                                  'complete ... blocks.", "You enter ...")']),
                'omissions': ['the consent page', 'pictures (dividing lines between the example screens, '
                              'similarity pictures)', 'the letter-search practice task (ACP_DFG_12, time condition)',
                              'answers to rating, expectation and background questions: in the fields '
                              '"questionnaire" and "questionnaire_text"'],
                'data_redistribution_permission': 'unpublished study shared by the author; licence not yet agreed'}

    return shared.Study(experiment=spec['experiment'], sentences={s: sentence(study) for s in GAME_STAGES},
                        preamble=preamble, validate=validate,
                        # Rule 5 (structure): "Each round Participant A will be a different person": one round per
                        # partner, where the study has several; the page-turn line is left out.
                        before=(shared.with_rounds(before, 'Round {}', ('return',), key=lambda r: r['partner_type'],
                                                   anchor='end' if spec['rounds'] == 'end' else 'Participant A: ')
                                if spec.get('rounds') else before),
                        # The screen titles repeated on every item page are printed once per block.
                        headings=[(r'Please continue to start the task\.', None),
                                  (r'(Participant A: .+)', r'\1'), (r'You are Participant B:', 'You are Participant B:')], fields=fields, metadata=metadata,
                        question=lambda r: second_person_en(r['question']),
                        question_sep={s: '\n\n' for s in GAME_STAGES})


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
