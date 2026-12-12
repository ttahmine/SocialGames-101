"""Uğurlar & Posten, DFG trust studies (2019-2020): the study-specific part of the prompts for ACP_DFG_16, the one
study of this project whose decision order is known. The shared rules and the record format are in
scripts/render_prompts.py. Standard library only; never trains a model.

The text is rebuilt from the study's Qualtrics survey (original_data/materials/ACP_DFG_16_180620.qsf) with
scripts/qualtrics_flow.py: the screens the participant's condition showed, in flow order, HTML and images removed.
The survey flow has no active randomizer, so the decisions are in the order of the survey (one form). Two things are
not the survey's own text, and every record lists them in metadata:

- "[initials]" stands for the initials the participant typed for the imagined person (#1 or #100 on their list),
  which later screens repeat. The initials are not kept, because they could identify a person.
- The response sentences ("You would send back ... dollars.") are ours.

The other five studies of the project (ACP_DFG_1, 2, 5, 7 and 12) showed their decisions in random order, which was
not recorded and cannot be recovered, so they are left out of SocialGames-101.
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
from scripts.render_prompts import item, mark, questionnaire_text

HERE = Path(__file__).resolve().parent
MATERIALS = HERE / 'original_data' / 'materials'
FIELDS = standard_fields(['participant_id', 'session_status', 'duration', 'treatment', 'role', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'age', 'gender', 'education'])
INITIALS = '[initials]'
GAME_STAGES = ('return',)
# Per study: survey, embedded data from the treatment, and the answered questions that are game responses.
# 'game' and 'practice' map a survey question (export tag) to its stage; 'forms' lists form questions whose
# fields are separate data columns (<tag>_<choice>); every other question is a single column named by its tag.
STUDIES = {
    'acp_dfg_16': dict(
        exp='exp6.csv', experiment='ugurlar2019_trust_closeness_acp_dfg_16', prefix='DFG16',
        qsf='ACP_DFG_16_180620.qsf', unit='dollars', verb='send back',
        embedded=lambda t: {'close': {'close': '1', 'distant': '2'}[t]},
        practice={}, game={'QID493': 'return'},
        order_note='FIXED: the survey flow has no active randomizer; the six returns are one form, '
                   'in the order of the amounts'),
}
STAGE_BY_EXP = {spec['exp']: name for name, spec in STUDIES.items()}


def unit(study, treatment):
    return STUDIES[study]['unit'], STUDIES[study]['verb']


@lru_cache(maxsize=None)
def plan(study, treatment):
    """What the participant saw, in order: ('text', paragraph) and ('slot', column, stage, question) items."""
    spec = STUDIES[study]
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
        elif stage:
            items.append(('slot', tag, stage, '\n\n'.join(paragraphs)))
        elif tag in ('Q99', 'Close', 'Distant'):
            # The initials the participant typed (not kept); the prompt is the question's own text, if any.
            items += [('text', p) for p in paragraphs] + [('text', INITIALS)]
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
        noun, verb = unit(study, row.get('treatment', ''))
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
            raise ValueError('Game responses follow the survey order')

    def fields(rows):
        others = [r for r in rows if r['response_order'] == '']
        return {'questionnaire': [dict(item(r), stage=r['stage'], question_id=r['question_id']) for r in others],
                'questionnaire_text': questionnaire_text(
                    [(r['question'], r['response_set'], r['response']) for r in others],
                    'After the decisions, the participant answered (in survey order):')}

    def metadata(rows):
        return {'session_designation': 'full session' if rows[0]['session_status'] == 'complete'
                else 'incomplete session',
                'language': 'en', 'incentive_type': 'hypothetical', 'role': 'Participant B (trustee)',
                'economic_choices': sum(1 for r in rows if r['stage'] == 'return'),
                'supervised_targets': 'the return decisions (strategy method)',
                'decision_order': spec['order_note'],
                'stand_ins': [f'"{INITIALS}" for the initials the participant typed for the imagined person (not '
                              'kept, because they could identify someone)'],
                'wording_source': 'Qualtrics survey file (.qsf)',
                'worded_by_us': ['the answer labels in the second person (on screen in the first person, e.g. "If '
                                 'Participant A sends $1 to me, I will send back" -> "If Participant A sends $1 to you, '
                                 'you will send back"), and typos corrected (scripts/wording.py)',
                                 'the response sentences ("You would send back ... dollars.")'],
                'omissions': ['the consent page', 'pictures (dividing lines between the example screens)',
                              'answers to rating, expectation and background questions: in the fields '
                              '"questionnaire" and "questionnaire_text"'],
                'data_redistribution_permission': 'unpublished study shared by the author; licence not yet agreed'}

    return shared.Study(experiment=spec['experiment'], sentences={s: sentence(study) for s in GAME_STAGES},
                        preamble=preamble, validate=validate, before=before,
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
