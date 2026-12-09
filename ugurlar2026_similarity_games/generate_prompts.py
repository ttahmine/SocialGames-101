"""Uğurlar: similarity vs. dissimilarity listing before a hypothetical trust game or take game (2026): the
study-specific part of the prompts. The shared rules and the record format are in scripts/render_prompts.py.
Standard library only; never trains a model.

Two unpublished online studies on Prolific (USA, English), run on 20 November 2026, with the same design: after the
game instructions, each participant lists five ways in which they and Player B might be similar (condition
similarity) or might differ (dissimilarity), then makes one decision. Experiment 1 (exp1): trust game, as Player A
(the sender). Experiment 2 (exp2): take game (simultaneous, prisoner's-dilemma-like). The screen texts are read from
the Qualtrics Word exports in original_data/materials/ (no .qsf was shared) and checked against the question labels
of the data.
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts import qualtrics_docx as D

HERE = Path(__file__).resolve().parent
MATERIALS = HERE / 'original_data' / 'materials'
FIELDS = standard_fields(['participant_id', 'session_status', 'duration', 'treatment', 'role', 'game', 'stage',
                          'response_order', 'question_id', 'question', 'response_set', 'response', 'rt', 'age',
                          'gender', 'country_of_residence'])
TAGS = ('consent_info consent no_consent Q27 instructions_intro tg_instructions take_instructions sim_list dis_list '
        'tg_send take_decision rating_similar rating_dissimilar age gender nationality residence attention_check '
        'attention_self comments debriefing end tg_instr_timing take_instr_timing sim_list_timing dis_list_timing '
        'tg_send_timing take_decision_timing end_timing').split()


def screens(docx):
    """{export tag: paragraphs as on the screen} from the Word export."""
    return {q['tag']: q for _, questions in D.blocks(MATERIALS / docx, TAGS) for q in questions}


# Errors on the trust game's instruction page, corrected in the text (rule 5) and listed in metadata.
TRUST_FIXES = [
    ('If Player A send $4, they keep $6 and Person B receives $12.',
     'If Player A sends $4, they keep $6 and Player B receives $12.'),
    ('If PlayerB then returns $5, Player A end up with $6 + $5 = $11 and Person B ends up with $12 − $5 = $7.',
     'If Player B then returns $5, Player A ends up with $6 + $5 = $11 and Player B ends up with $12 − $5 = $7.'),
]

EXPERIMENTS = {
    'exp1': dict(experiment='ugurlar2026_similarity_games_trust', docx='PU_SimilarityTrust_20112026.docx',
                 prefix='ST', source='similarity_trust', instructions='tg_instructions', decision='tg_send',
                 timer='tg_send_timing_Page_Submit', role='trustor', stage='transfer', fixes=TRUST_FIXES,
                 sentence='You send {} dollars to Player B.', game='trust game, as Player A (the sender)',
                 target='dollars sent to Player B (0-10)'),
    'exp2': dict(experiment='ugurlar2026_similarity_games_take', docx='PU_TakeSimilarity_20112026.docx',
                 prefix='TS', source='take_similarity', instructions='take_instructions', decision='take_decision',
                 timer='take_decision_timing_Page_Submit', role='player A', stage='take', fixes=[],
                 sentence='You take {} dollars from Player B.', game='take game (both players decide at once)',
                 target='dollars taken from Player B (0-10)'),
}
for _spec in EXPERIMENTS.values():
    _spec['screens'] = screens(_spec['docx'])

LISTING = {'similarity': 'sim_list', 'dissimilarity': 'dis_list'}
RATINGS = ('rating_similar', 'rating_dissimilar')


# Grammar error in the consent page's first paragraph, corrected in the text (rule 5) and listed in metadata.
OVERVIEW_FIX = ('how they give resource allocation decisions', 'how they make resource allocation decisions')


def overview(spec):
    """The first paragraph of the consent page's general information: what the session holds, and that the task
    is hypothetical. The rest of the consent page (eligibility, withdrawal, data storage, contacts) is left out."""
    info = spec['screens']['consent_info']['paragraphs']
    assert info[0] == 'General information:' and info[1].startswith('This study explores'), info[:2]
    assert info[1].count(OVERVIEW_FIX[0]) == 1
    return [info[0], info[1].replace(*OVERVIEW_FIX)]


def instructions(spec):
    lines = list(spec['screens'][spec['instructions']]['paragraphs'])
    for old, new in spec['fixes']:
        assert lines.count(old) == 1, old
        lines[lines.index(old)] = new
    return ['\n\n'.join(lines)]


def listing_screen(spec, condition):
    return spec['screens'][LISTING[condition]]['paragraphs']


def decision_question(spec):
    """The decision page without its answer options ($0 to $10; the instructions give the range)."""
    lines = spec['screens'][spec['decision']]['paragraphs']
    options = [line for line in lines if line.startswith('$')]
    assert options == [f'${k} ({k})' for k in range(11)], options
    return '\n\n'.join(line for line in lines if not line.startswith('$'))


def listed(rows):
    return [r for r in rows if r['stage'] == 'listing']


def preamble_for(spec):
    def preamble(rows):
        condition = rows[0]['treatment']
        answers = [f"{k}. {r['response'] if r['response'] else '(left blank)'}" for k, r in enumerate(listed(rows), 1)]
        return overview(spec) + instructions(spec) + ['\n\n'.join(listing_screen(spec, condition)), '\n'.join(answers)]
    return preamble


def validate(rows):
    game = [r for r in rows if r['response_order']]
    if len(game) != 1 or len(listed(rows)) != 5 or rows[0]['treatment'] not in LISTING:
        raise ValueError('One decision after five listing answers')
    if any('<' in r['response'] or '>' in r['response'] for r in listed(rows)):
        raise ValueError('A listing answer would be read as a marker')


def fields(rows):
    numbers = lambda r: int(r['response']) if r['response'] else None
    return {'listing': {'question': listed(rows)[0]['question'],
                        'answers': [r['response'] or None for r in listed(rows)]},
            'ratings': {r['question_id']: shared.item(r, numbers(r)) for r in rows if r['stage'] == 'rating'},
            'questionnaire': [shared.item(r) for r in rows if r['stage'] in ('nationality', 'attention')],
            'questionnaire_text': shared.questionnaire_text(
                [(r['question'], r['response_set'], r['response']) for r in rows
                 if r['stage'] in ('rating', 'nationality', 'attention')])}


def metadata_for(spec):
    def metadata(rows):
        return {
            'session_designation': 'full session',
            'text_contents': 'the general information on the consent page, the game instructions, the listing task '
                             'with the participant\'s five answers (unmarked), and the decision',
            'language': 'en', 'incentive_type': 'hypothetical (participants were told; flat Prolific payment of £1)',
            'game': spec['game'], 'economic_choices': 1, 'supervised_targets': spec['target'],
            'decision_order': 'one decision; nothing is randomized before it',
            'omissions': [
                'the rest of the consent page (eligibility, withdrawal, data storage, contacts) and the consent '
                'declaration (everyone included consented)',
                'page navigation: "Please carefully inspect the instructions on the next page about a resource '
                'allocation task."',
                'the answer options $0 to $10 under the decision (the instructions give the range)',
                'after the decision, two ratings of how similar and how dissimilar the participant feels to Player B, '
                'shown in random order (the order is not in the export): in the field "ratings", not in the text',
                'nationality, an attention check and a self-report of attention: in the field "questionnaire"; age, '
                'gender and country of residence: in the background fields',
                'the free-text comments and the text of "Other" nationalities (removed from the data)',
                'the debriefing page'],
            'worded_by_us': ['"(left blank)" for an empty listing line',
                             f'the response sentence "{spec["sentence"].format("...")}" and its response time '
                             '(the decision page\'s Page Submit timer)'],
            'corrected_in_text': [f'"{old}" -> "{new}"' for old, new in [OVERVIEW_FIX] + spec['fixes']],
            'data_redistribution_permission': 'unpublished study shared by the author (Pınar Uğurlar, 8 December '
                                              '2026); the consent form allows sharing anonymized data openly'}
    return metadata


def rt_sentence(spec):
    def sentence(row):
        return spec['sentence'].format(shared.mark(row['response']))
    return sentence


def study_for(spec):
    study = shared.Study(experiment=spec['experiment'], preamble=preamble_for(spec),
                         sentences={spec['stage']: rt_sentence(spec)}, question_sep={spec['stage']: '\n\n'},
                         validate=validate, fields=fields, metadata=metadata_for(spec), shown_stages=('listing',))
    return lambda rows: study


def build_records(name=None):
    names = [name] if name else list(EXPERIMENTS)
    return [record for n in names
            for record in shared.build(HERE / 'processed_data' / f'{n}.csv', study_for(EXPERIMENTS[n]))]


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    print(f'Generated {len(generate())} records.')
