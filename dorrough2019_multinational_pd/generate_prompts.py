"""Dorrough & Glöckner: the multinational prisoner's dilemma (give-some game) with partners from different
countries, as analysed in Dorrough & Glöckner (2019) (OSF ruj39). Only the three countries whose survey is shared
are included: the USA (sample 1, also in Dorrough & Glöckner 2016, OSF phgbs), Australia and Austria (sample 2).
The shared rules and the record format are in scripts/render_prompts.py. Standard library only; never trains a
model.

All wording is read from the text layer of the three Unipark print versions (original_data/questionnaires/*.txt,
extracted from the PDFs next to them): English for the USA and Australia, German for Austria. Only the response
sentence ("You transfer ... pennies.", "You transfer ... cent.", "Sie transferieren ... Cent.") is worded by us.

ORDER ASSUMED. The first decision, with a randomly chosen person (from another country, in sample 2), comes
before the country decisions in all three surveys. The six country decisions were shown in random order, which the
shared data do not record; the text uses the order of the print version.
"""
from functools import lru_cache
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
QUESTIONNAIRES = HERE / 'original_data' / 'questionnaires'
FIELDS = standard_fields(['participant_id', 'participant_type', 'session_status', 'role', 'game', 'stage',
                          'response_order', 'partner_type', 'question_id', 'question', 'response_set', 'response',
                          'age', 'gender'])
TEXT_STAGES = ('transfer',)
SHOWN_STAGES = ('expectation',)

# experiment file -> (experiment, country, language, survey text, data file, givefrom code)
EXPERIMENTS = {'exp1.csv': 'dorrough2019_multinational_pd_usa', 'exp2.csv': 'dorrough2019_multinational_pd_australia',
               'exp3.csv': 'dorrough2019_multinational_pd_austria'}
SURVEYS = {
    'USA': dict(file='usa.txt', language='en', data='subsample2_clean.csv', code=6,
                start='In the following part of the survey', end='In the following part of the study you will',
                game_start='On the following screens', unit='pennies'),
    'Australia': dict(file='australia.txt', language='en', data='subsample1_clean.csv', code=11,
                      start='In the following part of the study we', end='In the following part of the study you will',
                      game_start='On the following screens', unit='cent'),
    'Austria': dict(file='austria.txt', language='de', data='subsample1_clean.csv', code=10,
                    start='Im folgenden Teil der Studie', end='Im Folgenden werden wir Ihnen vier',
                    game_start='Auf den folgenden Seiten', unit='Cent'),
}
# Partner codes in the data (Gender_revision.do): 1 Mexico, 2 Japan, 3 Germany, 4 Israel, 5 India, 6 USA,
# 7 Venezuela, 8 Russia, 9 Chile, 10 Austria, 11 Australia, 12 England, 13 the randomly chosen person.
CODES = {1: 'Mexico', 2: 'Japan', 3: 'Germany', 4: 'Israel', 5: 'India', 6: 'USA', 7: 'Venezuela', 8: 'Russia',
         9: 'Chile', 10: 'Austria', 11: 'Australia', 12: 'England', 13: 'random'}
# How each survey names the partner countries in its sentences.
NAMES = {
    'USA': {'Mexico': 'Mexico', 'Japan': 'Japan', 'Israel': 'Israel', 'Germany': 'Germany', 'USA': 'the USA',
            'India': 'India'},
    'Australia': {c: c for c in ('Austria', 'Venezuela', 'Chile', 'Australia', 'England', 'Russia')},
    'Austria': {'Austria': 'Österreich', 'Venezuela': 'Venezuela', 'Chile': 'Chile', 'Australia': 'Australien',
                'England': 'England', 'Russia': 'Russland'},
}
# Text-layer artifacts of the PDF that participants did not see (a space inside a word).
ARTIFACTS = {'The am ount': 'The amount'}
NOISE = re.compile(r'(Seite \d|Druckversion|\d+/\d+/\d+http|\d von 9|\d+(\.\d+)*\s{2,}|\d+(\.\d+)*$|.*print_survey'
                   r'|0 1 02 03 04|Verständnisfragen$)')   # print headers, page numbers, slider scales, block names


@lru_cache(maxsize=None)
def survey_lines(country):
    text = (QUESTIONNAIRES / SURVEYS[country]['file']).read_text(encoding='utf-8')
    for wrong, right in ARTIFACTS.items():
        text = text.replace(wrong, right)
    return [line.strip() for line in text.split('\n') if line.strip() and not NOISE.match(line.strip())]


# Paragraphs that follow a full-width line in the print (the line-length rule below cannot see these breaks).
PARAGRAPH_STARTS = ('For each decision Person A', 'Für jede Entscheidung erhalten')


def paragraphs(lines):
    """Rejoin the print's wrapped lines: a line shorter than the print width ends a paragraph; the payment formula
    (the lines after '... as follows:' / '... wie folgt:', up to the '= ...' line) stays one paragraph, one line
    per term."""
    out, current, formula = [], [], False
    for line in lines:
        if formula:
            out[-1] += '\n' + line
            formula = not line.startswith('=')
            continue
        if line.startswith(PARAGRAPH_STARTS) and current:
            out.append(' '.join(current))
            current = []
        current.append(line)
        if len(line) < 120:
            out.append(' '.join(current))
            current = []
            formula = line.endswith(('follows:', 'wie folgt:'))
    if current:
        out.append(' '.join(current))
    return out


def block(country, start, end):
    joined = survey_lines(country)
    first = next(i for i, l in enumerate(joined) if l.startswith(start))
    last = next(i for i, l in enumerate(joined) if i > first and l.startswith(end))
    return joined[first:last]


@lru_cache(maxsize=None)
def instructions(country):
    s = SURVEYS[country]
    return paragraphs(block(country, s['start'], s['end']))


@lru_cache(maxsize=None)
def game_intro(country):
    s = SURVEYS[country]
    lines = survey_lines(country)
    first = next(i for i, l in enumerate(lines) if l.startswith(s['game_start']))
    return paragraphs(lines[first:first + 2])


@lru_cache(maxsize=None)
def partner_screens(country):
    """{partner: (intro, transfer question, expectation question)} as printed, and the print order."""
    lines = survey_lines(country)
    lang = SURVEYS[country]['language']
    intro_lead = 'You play the game with a randomly chosen person' if lang == 'en' else \
        'Sie spielen das Spiel mit einer zufällig ausgewählten Person'
    screens, order = {}, []
    for i, line in enumerate(lines):
        if line.startswith(intro_lead):
            (transfer,) = [l for l in lines[i + 1:i + 3] if l.startswith('a)')]
            (belief,) = [l for l in lines[i + 1:i + 4] if l.startswith('b)')]
            name = next((c for c, n in NAMES[country].items()
                         if line.endswith((f' from {n}.', f' aus {n}.'))), 'random')
            screens[name] = (line, transfer, belief)
            order.append(name)
    assert order[0] == 'random' and sorted(order[1:]) == sorted(NAMES[country]), order
    return screens, order


def country_of(rows):
    return rows[0]['participant_type'].split('=', 1)[1]


def preamble(rows):
    country = country_of(rows)
    return instructions(country) + game_intro(country)


def before(event, previous, rows):
    screens, _ = partner_screens(country_of(rows))
    return [screens[event['partner_type'].split('=', 1)[1]][0]]


def after(event, rows):
    """The expected transfer from this partner, marked as a guess."""
    (belief,) = [r for r in rows if r['stage'] == 'expectation' and r['game'] == event['game']]
    s = SURVEYS[country_of(rows)]
    return [f"{belief['question']} " + GUESS_SENTENCE[s['language']].format(value=shared.guess(belief), unit=s['unit'])]


def in_prompt_text(row):
    return row['stage'] in TEXT_STAGES


def validate(rows):
    _, order = partner_screens(country_of(rows))
    game = [r for r in rows if r['response_order'] != '']
    if [r['partner_type'].split('=', 1)[1] for r in game] != order:
        raise ValueError('Seven decisions in the assumed order')


def fields(rows):
    return {'expectations': [dict(shared.item(r, int(r['response'])), partner=r['partner_type'].split('=', 1)[1])
                             for r in rows if r['stage'] == 'expectation']}


def omissions(country):
    out = ['the welcome page and the demographic questions (age and gender are background fields)',
           'the four comprehension questions (up to three attempts each; a participant who failed could not take '
           'part; the answers are not in the shared data)',
           'the "Filler1-Fragen" page between each transfer and the expectation question (no content in the print)',
           'after the games: the preferred partner, an attention check, ratings of the self and of an average '
           'person from each country, and comments (not in the shared data)']
    if country == 'USA':
        out.insert(3, 'the question "How confident are you with your estimation?" after each expectation (in the '
                      'Dorrough & Glöckner 2016 data only, not in this file)')
    return out


def metadata(rows):
    country = country_of(rows)
    s = SURVEYS[country]
    return {'session_designation': 'full session',
            'text_contents': 'game instructions and seven prisoner\'s dilemma decisions (a randomly chosen person, '
                             'then a person from each of six countries), each followed by the expected transfer (marked as a guess)',
            'language': s['language'], 'incentive_type': 'real', 'economic_choices': 7,
            'supervised_targets': f"seven transfers and seven expected transfers (guesses), 0-100 {s['unit']} in steps of 10",
            'decision_order': 'ORDER ASSUMED: the six country decisions were shown in random order, not recorded; '
                              'the text uses the order of the print version. The decision with a randomly chosen '
                              'person comes first, as in the print.',
            'worded_by_us': ['the transfer sentence and the expectation sentence ("You expect <<...>> pennies.")'],
            'omissions': omissions(country),
            'data_redistribution_permission': 'not yet confirmed by the data owner; OSF project has no license'}


SENTENCE = {'en': 'You transfer {value} {unit}.', 'de': 'Sie transferieren {value} {unit}.'}
GUESS_SENTENCE = {'en': 'You expect {value} {unit}.', 'de': 'Sie erwarten {value} {unit}.'}


def study(experiment):
    def for_rows(rows):
        country = country_of(rows)
        s = SURVEYS[country]
        return shared.Study(experiment=experiment, preamble=preamble, before=before, after=after,
                            sentences={'transfer': lambda r: SENTENCE[s['language']].format(
                                value=mark(r['response']), unit=s['unit'])},
                            validate=validate, fields=fields, metadata=metadata, shown_stages=SHOWN_STAGES)
    return for_rows


def build_records():
    records = []
    for filename, experiment in EXPERIMENTS.items():
        records += shared.build(HERE / 'processed_data' / filename, study(experiment))
    return records


def generate():
    return shared.write_zip(HERE, build_records())


if __name__ == '__main__':
    generate()
