"""Verify the source files, write processed_data/exp1.csv (one row per recorded answer, in the order the participant
answered) and check the generated records against the sources.

Sources (original_data/, see its README): the Unipark raw data of the five countries (identifying columns removed),
the Unipark survey exports (.gpx) for the wording, and the authors' analysis file for cross-checks.
The order of pages comes from Unipark's page_history; response times from its per-page time stamps (rts<page>,
seconds since the start of the survey). Standard library only.
"""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile
import survey
from survey import COUNTRIES, LANGUAGE, pages
import generate_prompts as G
from generate_prompts import FIELDS, generate

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SHA256 = {
    'raw_reduced/rawdata_Chile.csv': 'b8fc38f5d8976ca4352b442291bed7710641d43624e133d6dc4ec8eab2eea57e',
    'raw_reduced/rawdata_Colombia.csv': 'a60d8bc6d2ff79ad9e6252e00eff34cf9dd8ab8e82549d10ed40fd5188e68f3e',
    'raw_reduced/rawdata_Peru.csv': 'a589682eab92f49fee195abdbdfe19bc4793b80cc868a95f85b25903a0565013',
    'raw_reduced/rawdata_USA.csv': 'e06f705b9e400df470306ac75065fdab8c3da638496b59aaac2cb7dac4d5ae49',
    'raw_reduced/rawdata_Venezuela.csv': '394c62e61fcdc902af294794908c087f99445b42c9dba62105238074b86c4a17',
}
PREFIX = 'FDG'
# Variable-name suffix -> country, as used in the raw data.
SUFFIX = {'Chile': 'Chile', 'Colom': 'Colombia', 'Colombia': 'Colombia', 'Peru': 'Peru', 'Vene': 'Venezuela',
          'Venezuela': 'Venezuela', 'USA': 'USA', 'Brazil': 'Brazil', 'Ecuador': 'Ecuador'}
# Page titles of the closeness ratings -> country rated.
OSIO = {'OSIO_USA': 'USA', 'OSIO_Chilenos': 'Chile', 'OSIO_Colombianos': 'Colombia', 'OSIO_Peruanos': 'Peru',
        'OSIO_Venezolanos': 'Venezuela'}
# The six primary items of the SVO Slider Measure (Murphy, Ackermann & Handgraaf, 2011): (you, other) per option.
SVO_ITEMS = [
    [(85, 85), (85, 76), (85, 68), (85, 59), (85, 50), (85, 41), (85, 33), (85, 24), (85, 15)],
    [(85, 15), (87, 19), (89, 24), (91, 28), (93, 33), (94, 37), (96, 41), (98, 46), (100, 50)],
    [(50, 100), (54, 98), (59, 96), (63, 94), (68, 93), (72, 91), (76, 89), (81, 87), (85, 85)],
    [(50, 100), (54, 89), (59, 79), (63, 68), (68, 58), (72, 47), (76, 36), (81, 26), (85, 15)],
    [(100, 50), (94, 56), (88, 63), (81, 69), (75, 75), (69, 81), (63, 88), (56, 94), (50, 100)],
    [(100, 50), (98, 54), (96, 59), (94, 63), (93, 68), (91, 72), (89, 76), (87, 81), (85, 85)],
]
GENDER = {'1': 'male', '2': 'female'}
EDUCATION = {'1': 'primary', '2': 'secondary', '3': 'university'}
# Monthly income brackets as printed (print versions); the Venezuela version prints "(in CLP)".
INCOME = {
    'USA': ['<250 $', '251-500 $', '501-1000 $', '1001-1500 $', '1501-2000 $', '2001-3000 $', '>3001 $'],
    'Chile': ['<192.500 CLP', '192.501-385.000 CLP', '385.001-770.000 CLP', '770.001-1.155.000 CLP',
              '1.155.001-1.540.000 CLP', '1.540.001-2.310.000 CLP', '>2.310.001 CLP'],
    'Peru': ['<880 PEN', '881-1.750 PEN', '1.751-3.500 PEN', '3.501-5.250 PEN', '5.251-7.000 PEN',
             '7.001-10.500 PEN', '>10.501 PEN'],
    'Colombia': ['<850.000 COP', '850.001-1.700.000 COP', '1.700.001-3.400.000 COP', '3.400.001-5.100.000 COP',
                 '5.100.001-6.800.000 COP', '6.800.001-10.200.000 COP', '>10.200.001 COP'],
    'Venezuela': ['<170.000', '170.001-350.000', '350.001-690.000', '690.001-1.040.000', '1.040.001-1.384.000',
                  '1.384.001-1.730.000', '>1.730.001'],
}
NOT_SHOWN = ('-77', '-66', '')


def read(country):
    with (ORIGINAL / 'raw_reduced' / f'rawdata_{country}.csv').open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def verify_sources():
    for name, digest in SHA256.items():
        assert hashlib.sha256((ORIGINAL / name).read_bytes()).hexdigest() == digest, name
    for country in COUNTRIES:
        items = [p for p in pages(country).values() if p.title == 'SVO_Items']
        assert items, country
        for page in items:
            shown = [[tuple(int(n) for n in re.findall(r'<th>(\d+)</th>', c)) for c in q['categories']]
                     for q in page.questions]
            assert shown == SVO_ITEMS, country


def history(raw, country):
    """Page ids in the order seen; a page logged twice in a row (reload) counts once."""
    ids = raw['page_history'].split(',')
    ids = [p for i, p in enumerate(ids) if i == 0 or p != ids[i - 1]]
    known = pages(country)
    assert all(p in known for p in ids), raw['lfdn']
    return ids


def response_times(raw, ids):
    """Seconds spent on each page: its time stamp minus the last earlier stamp. None for a page seen twice."""
    seen = Counter(ids)
    out, previous = {}, None
    for p in ids:
        stamp = raw.get(f'rts{p}', '')
        if stamp not in ('', '0', '-77') and seen[p] == 1 and previous is not None:
            out[p] = int(stamp) - previous
        if stamp not in ('', '0', '-77'):
            previous = int(stamp)
    return out


def country_of(var):
    return SUFFIX[var.rsplit('_', 1)[1]]


def background(raw, country):
    return {'age': raw['age'], 'gender': GENDER[raw['gender']], 'education': EDUCATION[raw['education']],
            'income': INCOME[country][int(raw['income']) - 1], 'country_of_residence': country}


def question_text(page):
    return '\n\n'.join(page.text())


def build_rows(raw, country, pid):
    ids = history(raw, country)
    titles = [pages(country)[p].title for p in ids]
    first_dg = any(t.startswith('order2') for t in titles)
    assert first_dg != any(t.startswith('order1') for t in titles)
    factors = ['dictator_first' if first_dg else 'closeness_first']
    if country != 'USA':
        factors.append('with_usa' if any(t.endswith('condition2') for t in titles) else 'latin_america_only')
    base = {'participant_id': pid, 'participant_type': f'type_1={country}',
            'session_status': 'complete' if raw['dispcode'] in ('31', '32') else 'left_before_end_screen',
            'duration': raw['duration'], 'treatment': '; '.join(f'factor_{i}={f}' for i, f in enumerate(factors, 1)),
            **background(raw, country)}
    rts = response_times(raw, ids)
    rows, order, game, attempts = [], 0, 1, Counter()
    done = set()

    def add(**values):
        rows.append({**{f: '' for f in FIELDS}, **base, **values})

    for p in ids:
        if p in done:          # a page revisited with the back button: its recorded answer is the last one given
            continue
        done.add(p)
        page = pages(country)[p]
        title = page.title
        if title == 'Demographics':
            for q in page.questions:
                (var, _), *_ = q['items']
                if var in ('nationality', 'spend_most'):
                    options = [c.strip() for c in q['categories']]
                    assert raw[var] == '1', (pid, var)    # every participant in the sample chose their own country
                    add(stage='nationality', question_id=var, question='\n'.join(q['text']),
                        response_set=' | '.join(options), response=options[int(raw[var]) - 1])
        elif title == 'SVO_Items':
            heading = page.blocks[0][0]
            for k, q in enumerate(page.questions, 1):
                value = raw[f'SVO_{k}']
                you, other = SVO_ITEMS[k - 1][int(value) - 1]
                add(game='1', stage='svo', response_order=str(order), question_id=f'SVO_{k}',
                    question=f'{heading}\n\n{k}.', response_set=' | '.join(f'{a}/{b}' for a, b in SVO_ITEMS[k - 1]),
                    response=f'{you}/{other}')
                order += 1
        elif title in OSIO:
            (var,) = page.variables
            add(stage='closeness', partner_type=f'type_1={OSIO[title]}', question_id=var,
                question=question_text(page), response_set='1 | 2 | 3 | 4 | 5 | 6 | 7', response=raw[var])
        elif title.startswith('control_question') or (title.startswith('control_filter') and page.variables):
            k = re.search(r'test(\d)', page.variables[0]).group(1)
            attempts[k] += 1
            if k == '3':
                chosen = [SUFFIX[v.rsplit('_', 1)[1]] for v in page.variables if raw[v] == '1']
                response, options = ', '.join(chosen), ' | '.join(SUFFIX[v.rsplit('_', 1)[1]] for v in page.variables)
            else:
                (var,) = page.variables
                response, options = raw[var], 'whole number (points)'
            assert response not in NOT_SHOWN, (pid, title)
            add(stage='comprehension' if attempts[k] == 1 else 'comprehension_retry',
                question_id=f'test{k}_attempt{attempts[k]}', question=question_text(page), response_set=options,
                response=response)
        elif title.startswith('DG_') and title != 'DG_instructions':
            (var,) = page.variables
            assert raw[var] not in NOT_SHOWN and 0 <= int(raw[var]) <= 100, (pid, var)
            game += 1
            add(game=str(game), stage='dictator', response_order=str(order), partner_type=f'type_1={country_of(var)}',
                question_id=var, question=question_text(page), response_set='0-100 points', response=raw[var],
                rt=str(rts[p] * 1000) if p in rts and rts[p] > 0 else '')
            order += 1
        elif title == 'Matrix_controlitems':
            lead = page.questions[0]['text'][0]
            for q in page.questions:
                for var, label in q['items']:
                    add(stage='questionnaire', question_id=var,
                        question=f'{lead} {label} {country_of(var) if not var.endswith("None") else "None"}',
                        response_set='checked | not checked', response='checked' if raw[var] == '1' else 'not checked')
    assert order == 10 and game == 5, pid
    return rows


def preprocess():
    verify_sources()
    out, n = [], 0
    for country in COUNTRIES:
        sample = [r for r in read(country) if r['live_None'] != '-77']    # the authors' sample (MERGING .do, line 23)
        for raw in sorted(sample, key=lambda r: int(r['lfdn'])):
            n += 1
            out += build_rows(raw, country, f'{PREFIX}_{n:03d}')
    path = HERE / 'processed_data' / 'exp1.csv'
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, FIELDS, lineterminator='\n')
        writer.writeheader()
        writer.writerows(out)
    return out


def authors_sessions():
    """The authors' analysis file: per (country, subject) the partner sequence, transfers and response times."""
    names = {'1': 'Chile', '2': 'Peru', '3': 'Colombia', '4': 'Venezuela', '5': 'USA'}
    with (ORIGINAL / 'analysis' / 'IngroupFavoritism_LatinAmerica.csv').open(encoding='utf-8', newline='') as s:
        rows = list(csv.DictReader(s))
    by = defaultdict(list)
    for r in rows:
        by[(r['country'], r['subject'])].append(r)
    out = Counter()
    for (c, _), rs in by.items():
        rs.sort(key=lambda r: int(r['periode']))
        out[(names[c], tuple(names[r['receiverCountry']] for r in rs), tuple(str(int(float(r['DG']))) for r in rs))] += 1
    return out, by


def validate(rows):
    if not __debug__:
        raise RuntimeError('Assertions required')
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    records = [json.loads(l) for l in zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
               .decode().splitlines()]
    by_pid = defaultdict(list)
    for r in rows:
        by_pid[r['participant_id']].append(r)
    assert [r['participant_id'] for r in records] == list(by_pid)
    # The partner order (first visit of each decision page) and the transfers agree with the authors' analysis file.
    authors, _ = authors_sessions()
    mine = Counter()
    for pid, rs in by_pid.items():
        dg = [r for r in rs if r['stage'] == 'dictator']
        mine[(rs[0]['participant_type'][7:], tuple(r['partner_type'][7:] for r in dg), tuple(r['response'] for r in dg))] += 1
    agree = sum((mine & authors).values())
    assert len(by_pid) == agree == 915, agree
    lengths, rts = [], 0
    for rec in records:
        rs, text = by_pid[rec['participant_id']], rec['text']
        game = [r for r in rs if r['response_order'] != '']
        marked = re.findall(r'<<([^<>]+)>>', text)
        assert marked == [r['response'] for r in game]
        # Own country first, as in the authors' design (stage 1 = own country).
        dg = [r for r in rs if r['stage'] == 'dictator']
        assert dg[0]['partner_type'] == rs[0]['participant_type']
        country = rs[0]['participant_type'][7:]
        lang = LANGUAGE[country]
        assert rec['metadata']['language'] == lang
        for r in dg:
            q = r['question']
            assert G.shared.tidy(q) in text, (rec['participant_id'], q[:40])
            if r['rt']:
                rts += 1
                assert G.rt_words(int(r['rt']), lang) in text
        assert text.index(G.shared.tidy(dg[0]['question'])) > text.index(marked[5])
        assert rec['participant_id'] not in text and 'factor_' not in text
        # Comprehension questions, closeness ratings and contact questions stay out of the text (fields).
        for r in rs:
            if r['stage'] in G.CHECK_STAGES:
                assert r['question'].split('\n\n')[-1] not in text, (rec['participant_id'], r['question_id'])
        assert len(rec['comprehension']) == sum(r['stage'].startswith('comprehension') for r in rs)
        lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < 32768
    return {'status': 'passed', 'participants': len(records), 'rows': len(rows),
            'rows_by_stage': dict(Counter(r['stage'] for r in rows)),
            'by_country': dict(Counter(r['metadata']['participant_type'] for r in records)),
            'by_treatment': dict(Counter(r['metadata']['treatment'] for r in records)),
            'partner_order_matches_authors': agree, 'dictator_rts_in_text': rts,
            'marked_spans': sum(r['metadata']['marked_responses'] for r in records),
            'token_upper_bound_max': max(lengths) + 1, 'archive_reproduces_byte_identical': True}


if __name__ == '__main__':
    rows = preprocess()
    records = generate()
    print(f'Verified source files and SVO options; wrote {len(rows)} rows and {len(records)} records.')
    result = validate(rows)
    result['jsonl_sha256'] = hashlib.sha256(
        zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')).hexdigest()
    print(json.dumps(result, indent=2, ensure_ascii=False))
