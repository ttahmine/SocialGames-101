"""Fiedler, Hellmann, Dorrough & Glöckner (2018): the study-specific part of the prompts. The shared rules and the
record format are in scripts/render_prompts.py. Standard library only; never trains a model.

Participants answered an online survey (Unipark) in their own language: English in the USA, Spanish in Chile,
Colombia, Peru and Venezuela. The text is in that language and uses the wording of the participant's own survey
version, read from original_data/unipark/IF_<country>.gpx (survey.py). Only the option lists of the SVO items, the
response sentences and the response-time sentence are worded by us (listed in metadata).
"""
from pathlib import Path
import sys
REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, REPOSITORY_ROOT)
from scripts.schema_utils import standard_fields
from scripts import render_prompts as shared
from scripts.render_prompts import item, mark, questionnaire_text
from survey import LANGUAGE, pages

HERE = Path(__file__).resolve().parent
EXPERIMENT = 'fiedler2018_dictator_svo'
FIELDS = standard_fields(['participant_id', 'participant_type', 'session_status', 'duration', 'treatment', 'game',
                          'stage', 'response_order', 'partner_type', 'question_id', 'question', 'response_set',
                          'response', 'rt', 'age', 'gender', 'education', 'income', 'country_of_residence'])
GAME_STAGES = ('svo', 'dictator')
CHECK_STAGES = ('comprehension', 'comprehension_retry', 'closeness', 'questionnaire')

WORDS = {
    'en': {'options': 'Options (you receive / the other person receives): ', 'choose': 'You choose {}.',
           'answer': '{question} Options: {options}. You chose {answer}.',
           'transfer': 'You transfer {} points.', 'transfer1': 'You transfer {} point.', 'rt': 'in {} seconds', 'rt1': 'in 1 second'},
    'es': {'options': 'Opciones (usted recibe / la otra persona recibe): ', 'choose': 'Usted elige {}.',
           'answer': '{question} Opciones: {options}. Usted eligió {answer}.',
           'transfer': 'Usted transfiere {} puntos.', 'transfer1': 'Usted transfiere {} punto.', 'rt': 'en {} segundos', 'rt1': 'en 1 segundo'},
}


def country(rows):
    return rows[0]['participant_type'].split('=', 1)[1]


def language(rows):
    return LANGUAGE[country(rows)]


def rt_words(ms, lang):
    """The source records whole seconds, so the phrase gives whole seconds."""
    seconds = ms // 1000
    return WORDS[lang]['rt1'] if seconds == 1 else WORDS[lang]['rt'].format(seconds)


def page_titled(rows, title):
    return [p for p in pages(country(rows)).values() if p.title == title]


def instructions_for(rows, dictator_row):
    """The DG instructions page of the participant's block: the last one before their first decision page."""
    ordered = list(pages(country(rows)).values())
    position = next(i for i, p in enumerate(ordered) if dictator_row['question_id'] in p.variables)
    return next(p for p in reversed(ordered[:position]) if p.title == 'DG_instructions')


def nationality(rows):
    """The two screening questions that establish the participant's own country (their group), with their answers,
    unmarked (rule 3 exception, as for the group-assigning preference questions in dorrough2023_multcat_pd)."""
    template = WORDS[language(rows)]['answer']
    return [template.format(question=r['question'], options='; '.join(r['response_set'].split(' | ')),
                            answer=r['response']) for r in rows if r['stage'] == 'nationality']


# Page-navigation paragraph of the DG instructions page, left out of the text (listed in omissions): it announces
# the comprehension questions on the next page, which are fields, not text.
NAVIGATION = ('On the following page you will be presented with three comprehension questions.\nFor each question '
              'you will have three chances to answer the question correctly.',
              'En la siguiente página encontrará tres preguntas de comprensión. Tiene tres intentos para dar la '
              'respuesta correcta a cada pregunta.')


def before(event, previous, rows):
    if event['stage'] == 'svo' and previous is None:
        (intro,) = page_titled(rows, 'SVO')
        (items,) = page_titled(rows, 'SVO_Items')
        return intro.text() + [items.blocks[0][0]]
    if event['stage'] == 'dictator' and previous['stage'] == 'svo':
        text = instructions_for(rows, event).text()
        assert sum(t in NAVIGATION for t in text) == 1
        return [t for t in text if t not in NAVIGATION]
    return []


def question(row):
    if row['stage'] == 'svo':
        lang = LANGUAGE[row['participant_type'].split('=', 1)[1]]
        number = row['question_id'].split('_')[1]
        return f"{number}. {WORDS[lang]['options']}{row['response_set'].replace(' | ', ', ')}."
    return row['question']


def sentence(kind):
    def build(row):
        lang = LANGUAGE[row['participant_type'].split('=', 1)[1]]
        singular = kind == 'transfer' and row['response'] == '1'
        return WORDS[lang][kind + '1' if singular else kind].format(mark(row['response']))
    return build


def validate(rows):
    for f in ('participant_type', 'treatment', 'session_status'):
        if len({r[f] for r in rows}) != 1:
            raise ValueError(f'{f} must be constant within a participant')
    game = [r for r in rows if r['response_order'] != '']
    if [r['stage'] for r in game] != ['svo'] * 6 + ['dictator'] * 4:
        raise ValueError('Six SVO items, then four dictator decisions')


def fields(rows):
    def pick(stage):
        return [r for r in rows if r['stage'] in stage]
    first_dg = next(i for i, r in enumerate(rows) if r['stage'] == 'dictator')
    closeness = [dict(item(r, int(r['response'])), country=r['partner_type'].split('=', 1)[1],
                      before_dictator=i < first_dg)
                 for i, r in enumerate(rows) if r['stage'] == 'closeness']
    checks = [dict(item(r), attempt=int(r['question_id'][-1])) for r in pick(('comprehension', 'comprehension_retry'))]
    contact = [item(r) for r in pick(('questionnaire',))]
    return {'closeness': closeness, 'comprehension': checks, 'contact': contact,
            'questionnaire_text': questionnaire_text(
                [(r['question'], r['response_set'], r['response']) for r in rows if r['stage'] in CHECK_STAGES],
                heading=None)}


OMISSIONS = [
    'the welcome page (study length, comprehension checks, fixed payment of 1 $ or the local equivalent, exchange '
    'rate, random selection of the paid decision); the exchange rate is repeated in the SVO instructions',
    'consent and the other demographic questions (in the background fields); the two nationality questions are in the '
    'text because they establish the participant\'s own country, the group the partners are compared with',
    'the example picture on the SVO page (an option giving 50 points to oneself and 40 to the other, described in '
    'the text) and the slider layout of the SVO items (options are listed in words)',
    'closeness ratings (pictures of overlapping circles, images not shared) and the symbol-memory distractor task '
    'between the closeness ratings and the dictator game: ratings in the field "closeness", the distractor not coded',
    'comprehension questions (up to three attempts each): in the field "comprehension", not in the text',
    'the sentence announcing the comprehension questions on the next page ("On the following page you will be '
    'presented with three comprehension questions ...")',
    'contact questions (family, travel, work, residence in the other countries): in the field "contact"',
    'blank "click to continue" pages and the final payment page (it names the paid task but no amounts)',
]


def metadata(rows):
    lang = language(rows)
    revisited = [r['question_id'] for r in rows if r['stage'] == 'dictator' and r['rt'] == '']
    out = {'session_designation': 'full session',
           'text_contents': 'nationality questions and answers, SVO instructions and six SVO items, dictator-game instructions and four '
                            'dictator decisions with response times',
           'language': lang, 'incentive_type': 'real', 'economic_choices': 10,
           'supervised_targets': 'game responses (six SVO choices, four dictator transfers)',
           'omissions': list(OMISSIONS),
           'worded_by_us': ['the option list of each SVO item and of the nationality questions', 'the response sentences',
                            'the response-time phrase (whole seconds, as recorded)'],
           'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}
    if revisited:
        out['response_time_missing'] = ('the participant went back to an earlier decision page, so its time cannot be '
                                        'attributed: ' + ', '.join(revisited))
    return out


def study(rows):
    lang = language(rows)
    return shared.Study(experiment=EXPERIMENT, preamble=nationality,
                        # Rule 5 (structure): "Part 1" (SVO) and "Part 2" (dictator game).
                        before=shared.with_parts(before, 'Parte {}' if lang == 'es' else 'Part {}'), shown_stages=('nationality',),
                        sentences={'svo': sentence('choose'), 'dictator': sentence('transfer')},
                        question=question, question_sep={'svo': ' ', 'dictator': '\n\n'},
                        validate=validate, fields=fields, metadata=metadata,
                        rt_text=lambda ms: rt_words(ms, lang),
                        private_values=lambda rows: [])


def build_records():
    return shared.build(HERE / 'processed_data' / 'exp1.csv', study)


def generate():
    return shared.write_zip(HERE, build_records())
