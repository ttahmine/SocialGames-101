"""Verify the source files and write processed_data/exp1.csv (part 1: SVO slider) and exp2.csv (part 2: prisoner's
dilemma with a female and a male partner, then the third-party game), one row per recorded answer in the order the
participant answered, and check the generated records against the sources.

Sources (original_data/, see its README): the Unipark raw data of both parts (identifying columns removed, the panel
ID replaced by link_id), the Unipark survey exports (.gpx) for the wording in all ten language versions, and the
authors' merged analysis file for cross-checks. The order of pages comes from Unipark's page_history; a page shown
again straight away (an entry rejected by a check, e.g. third-party entries not adding up to 50) counts once.
Standard library only.
"""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
import zipfile
from gender_survey import LANGUAGE, NATIONS, survey
import generate_prompts as G
from generate_prompts import FIELDS1, FIELDS2, generate

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'
SHA256 = {
    'raw_reduced/Data_T1.csv': 'b927eec62d066e2bbf8d602ebbb41c5a068399379a09aed3dd0b944ba7154790',
    'raw_reduced/Data_T2.csv': 'f3f84a515b684987687361805a062eeb4803f2b3d74ee4dc6bed18afdda448f8',
    'unipark/Part1_final.gpx': '589e495260fda2e90fac92ba90db6bee3fb82950dfee94794c824e3dc4eb27f7',
    'unipark/Part2_final.gpx': 'b983bbcf6773299be798b940af165ee5f2c2047f6a36c27f336247894b1e027a',
    'analysis/Data_clean.csv': '4ec92485cb6972ba9f178210e0b1c33deafc5ed1a4412df379071b6e5d67b6f1',
}
PREFIX = 'DGG'
NOT_SHOWN = ('-77', '-66', '-99', '')
SEX = {'1': 'female', '2': 'male', '3': 'other'}
# Pages (part 2) that hold the game decisions.
PD_PAGES = {'2574772': 'female', '2574780': 'male'}
ROLE_C_PAGES = {'2736342': 'male', '2716290': 'female'}             # gender of Person D
ROLE_E_PAGES = {'2716278': ('male', 'male'), '2716291': ('male', 'female'),        # male participants: (C, D)
                '2716293': ('female', 'female'), '2716281': ('female', 'male')}    # female participants
ROLE_D_PAGE = '2716277'
# Part 1 blocks shown in random order (rnd_pg_2557818): SVO, risk lotteries, ratings of men and women.
BLOCKS = {'2661441': 'svo', '2558959': 'risk', '2570231': 'ratings'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sources():
    for name, digest in SHA256.items():
        assert sha(ORIGINAL / name) == digest, name


def read(part):
    with (ORIGINAL / 'raw_reduced' / f'Data_{part}.csv').open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def history(raw):
    """Pages in the order seen, a page reloaded straight away counted once; then first visits only."""
    pages = [p for p in raw['page_history'].split(',') if p]
    collapsed = [p for i, p in enumerate(pages) if i == 0 or p != pages[i - 1]]
    seen, out = set(), []
    for p in collapsed:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out, collapsed


def category(page, var, code, lang):
    """The label of answer code `code` of variable `var` on `page`, in language `lang`."""
    for q in page.questions:
        if var in [name for name, _, _ in q['items']]:
            cats = [(rc, c, label) for rc, c, label in q['categories']]
            n = len(q['items'])
            # Matrix questions repeat the categories once per item; take the block of this item.
            if n > 1 and len(cats) % n == 0 and len(cats) > n:
                k = [name for name, _, _ in q['items']].index(var)
                size = len(cats) // n
                cats = cats[k * size:(k + 1) * size]
            for rc, c, label in cats:
                if c == code:
                    return page.category_text(rc, label, lang)
    raise KeyError((page.title, var, code))


def categories(page, var, lang):
    for q in page.questions:
        names = [name for name, _, _ in q['items']]
        if var in names:
            cats = q['categories']
            if len(names) > 1 and len(cats) % len(names) == 0 and len(cats) > len(names):
                size = len(cats) // len(names)
                k = names.index(var)
                cats = cats[k * size:(k + 1) * size]
            return [page.category_text(rc, label, lang) for rc, _, label in cats]
    raise KeyError((page.title, var))


def item_label(page, var, lang):
    for q in page.questions:
        for name, v_id, text in q['items']:
            if name == var:
                return page.item_text(v_id, text, lang)
    raise KeyError((page.title, var))


def page_of(part, var):
    for p in survey(part).pages.values():
        if var in p.variables:
            return p
    raise KeyError(var)


def first_complete(rows, reached):
    """One row per panel member: the first participation (lowest lfdn) that reached the games (addendum to the
    preregistration: 'we will only keep the first complete participation')."""
    out = {}
    for r in sorted(rows, key=lambda r: int(r['lfdn'])):
        if reached(r) and r['link_id'] not in out:
            out[r['link_id']] = r
    return out


def column(var):
    """The Swedish SVO items have internal names v_214-v_219 but are exported as SVO1_Swe-SVO6_Swe."""
    m = re.fullmatch(r'v_(21[4-9])', var)
    return f'SVO{int(m.group(1)) - 213}_Swe' if m else var


def background(raw, nation):
    # Age was typed in; a few entries are not a whole number (e.g. '70l') and are left blank.
    return {'age': raw['Age'] if re.fullmatch(r'[0-9]{1,3}', raw['Age']) else '', 'gender': SEX.get(raw['Sex'], ''),
            'country_of_residence': NATIONS[nation]}


def status(raw):
    return 'complete' if raw['dispcode'] in ('31', '32') else 'left_before_end_screen'


def build_part1(raw, pid):
    nation = int(raw['nation'])
    lang = nation
    first, _ = history(raw)
    blocks = [BLOCKS[p] for p in first if p in BLOCKS]
    base = {'participant_id': pid, 'participant_type': f'type_1={NATIONS[nation]}', 'session_status': status(raw),
            'duration': raw['duration'], 'treatment': 'factor_1=' + '_'.join(blocks), **background(raw, nation)}
    rows = []

    def add(**values):
        rows.append({**{f: '' for f in FIELDS1}, **base, **values})

    order = 0
    for pid_page in first:
        page = survey(1).pages.get(pid_page)
        if page is None:
            continue
        if page.title.startswith('SVO_Items'):
            heading = page.question_text(page.questions[0], lang)[0]
            for k, q in enumerate(page.questions, 1):
                (var, _, _), = q['items']
                code = raw[column(var)]
                assert code not in NOT_SHOWN, (pid, var)
                options = categories(page, var, lang)
                add(game='1', stage='svo', response_order=str(order), question_id=f'SVO{k}',
                    question=f'{heading}\n\n{k}.', response_set=' | '.join(options),
                    response=category(page, var, code, lang))
                order += 1
        elif page.title == 'Risk_Aversion':
            for k in range(1, 11):
                code = raw[f'risk{k}']
                add(stage='risk', question_id=f'risk{k}', question=item_label(page, f'risk{k}', lang),
                    response_set=' | '.join(o.replace('\n', ' ') for o in categories(page, f'risk{k}', lang)),
                    response=category(page, f'risk{k}', code, lang).replace('\n', ' '))
        elif page.title in ('Men', 'Women'):
            for var in page.variables:
                add(stage='questionnaire', question_id=var, partner_type='type_1=' + {'Men': 'male', 'Women': 'female'}[page.title],
                    question=page.question_text([q for q in page.questions if var in [n for n, _, _ in q['items']]][0], lang)[0],
                    response_set='0-100 (slider)', response=raw[var])
        elif page.title == 'World Value Survey Trust':
            add(stage='questionnaire', question_id='General_Trust', question=page.question_text(page.questions[0], lang)[0],
                response_set=' | '.join(categories(page, 'General_Trust', lang)),
                response=category(page, 'General_Trust', raw['General_Trust'], lang))
    assert order == 6, pid
    return rows


def role_of(first):
    pages = set(first)
    if pages & set(ROLE_E_PAGES):
        return 'E'
    if pages & set(ROLE_C_PAGES):
        return 'C'
    if ROLE_D_PAGE in pages:
        return 'D'
    return ''


def build_part2(raw, pid):
    nation = int(raw['nation'])
    lang = nation
    first, collapsed = history(raw)
    role = role_of(first)
    base = {'participant_id': pid, 'participant_type': f'type_1={NATIONS[nation]}', 'session_status': status(raw),
            'duration': raw['duration'], 'treatment': f'factor_1=role_{role}' if role else '',
            **background(raw, nation)}
    rows = []

    def add(**values):
        rows.append({**{f: '' for f in FIELDS2}, **base, **values})

    s = survey(2)
    order, game = 0, 0
    for p in first:
        page = s.pages.get(p)
        if page is None:      # a page no longer in the exported survey (e.g. 3156964, an end page)
            continue
        if page.title in ('Q1', 'Q2', 'Q3', 'Q4', 'Q5') and page.variables:
            (var,) = page.variables
            if raw[var] in NOT_SHOWN:
                continue
            add(stage='comprehension', question_id=var, question=page.text(lang)[-1],   # the question; the rules above it repeat the instructions
               
                response_set=' | '.join(categories(page, var, lang)), response=category(page, var, raw[var], lang))
        elif p in PD_PAGES:
            gender = PD_PAGES[p]
            paragraphs = page.text(lang)
            assert len(paragraphs) == 3, (pid, lang, paragraphs)
            game += 1
            t, e = f'transfer_to_{gender}', f'expect_from_{gender}'
            add(game=str(game), stage='pd', role='A', response_order=str(order), partner_type=f'type_1={gender}',
                question_id=t, question='\n\n'.join(paragraphs[:2]), response_set=' | '.join(categories(page, t, lang)),
                response=category(page, t, raw[t], lang))
            order += 1
            add(game=str(game), stage='expectation', role='A', partner_type=f'type_1={gender}', question_id=e,
                question=paragraphs[2], response_set=' | '.join(categories(page, e, lang)),
                response=category(page, e, raw[e], lang))
        elif page.title == 'Entitlement':
            for var in page.variables:
                gender = 'male' if var.endswith('male') and not var.endswith('female') else 'female'
                add(stage='questionnaire', question_id=var, partner_type=f'type_1={gender}',
                    question=page.question_text([q for q in page.questions if var in [n for n, _, _ in q['items']]][0], lang)[0],
                    response_set=' | '.join(categories(page, var, lang)), response=category(page, var, raw[var], lang))
        elif p in ROLE_C_PAGES:
            (var,) = page.variables
            game += 1
            label = category(page, var, raw[var], lang)
            amount = re.search(r'\d+', label).group(0)
            add(game=str(game), stage='allocation', role='C', response_order=str(order),
                partner_type=f'type_1={ROLE_C_PAGES[p]}', question_id=var, question='\n\n'.join(page.text(lang)),
                response_set=' | '.join(categories(page, var, lang)), response=amount)
            order += 1
        elif p in ROLE_E_PAGES:
            c, d = ROLE_E_PAGES[p]
            game += 1
            paragraphs = page.text(lang)
            assert len(paragraphs) == 4, (pid, lang, paragraphs)
            for k, (situation, q) in enumerate(zip(('unfair', 'fair'), page.questions)):
                names = [n for n, _, _ in q['items']]
                values = [raw[n] for n in names]
                assert all(v not in NOT_SHOWN for v in values) and sum(map(int, values)) == 50, (pid, names, values)
                assert [n.rsplit('_', 1)[1] for n in names] == ['keep', 'compensate', 'punish'], names
                add(game=str(game), stage='third_party', role='E', response_order=str(order),
                    partner_type=f'partner_1_type_1={c}; partner_2_type_1={d}', question_id=f'{names[0][:-5]}',
                    question='\n\n'.join(paragraphs[2 * k:2 * k + 2]),
                    response_set='; '.join(f'item_{i}: ' + item_label(page, n, lang) for i, n in enumerate(names, 1))
                    + ' (0-50, adding up to 50)',
                    response='; '.join(f'item_{i}={v}' for i, v in enumerate(values, 1)))
                order += 1
        elif page.title == 'Control question':
            continue
    if raw['general_risk'] not in NOT_SHOWN:
        # The general risk item (Falk et al., 2018) was added after the export; its wording is not in the .gpx.
        add(stage='questionnaire', question_id='general_risk',
            question='general risk willingness (Falk et al., 2018; wording not in the survey export)',
            response_set='0 (not at all willing) - 10 (very willing)', response=str(int(raw['general_risk']) - 1))
    assert [r['stage'] for r in rows if r['response_order']][:2] == ['pd', 'pd'], pid
    return rows


def preprocess():
    verify_sources()
    t1 = first_complete(read('T1'), lambda r: r['SVO1_USA'] not in NOT_SHOWN or any(
        r[f'SVO1_{s}'] not in NOT_SHOWN for s in ('Rus', 'Jap', 'Span', 'Chin', 'Ind', 'Swe')))
    t2 = first_complete(read('T2'), lambda r: r['transfer_to_female'] not in NOT_SHOWN)
    # Participant numbers: country (Unipark language id), then panel member order of first appearance.
    links = sorted(set(t1) | set(t2), key=lambda k: (int((t2.get(k) or t1.get(k))['nation']), int(k)))
    ids = {k: f'{PREFIX}_{i:04d}' for i, k in enumerate(links, 1)}
    out1, out2 = [], []
    for k in links:
        if k in t1:
            out1 += build_part1(t1[k], ids[k])
        if k in t2:
            out2 += build_part2(t2[k], ids[k])
    for name, fields, out in (('exp1', FIELDS1, out1), ('exp2', FIELDS2, out2)):
        with (HERE / 'processed_data' / f'{name}.csv').open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fields, lineterminator='\n')
            writer.writeheader()
            writer.writerows(out)
    return out1, out2


def authors_pd():
    """The authors' merged file: one entry per participant with nation, sex, age and the four PD answers."""
    with (ORIGINAL / 'analysis' / 'Data_clean.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    by = defaultdict(dict)
    for r in rows:
        key = r['participant']
        by[key]['person'] = (int(float(r['nation'])), 'male' if r['male'] == '1' else 'female', int(float(r['age'])))
        side = 'male' if r['partner_male'] == '1' else 'female'
        by[key][side] = (int(float(r['transfer_to_'])), int(float(r['expect_from_'])))
    return Counter((v['person'], v['female'], v['male']) for v in by.values())


def validate(rows1, rows2):
    if not __debug__:
        raise RuntimeError('Assertions required')
    before = (HERE / 'prompts.jsonl.zip').read_bytes()
    generate()
    assert (HERE / 'prompts.jsonl.zip').read_bytes() == before, 'Archive does not reproduce'
    records = [json.loads(l) for l in zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')
               .decode().splitlines()]
    by = defaultdict(list)
    for r in rows1:
        by[('part1', r['participant_id'])].append(r)
    for r in rows2:
        by[('part2', r['participant_id'])].append(r)
    assert [(r['experiment'][-5:], r['participant_id']) for r in records] == list(by)
    # Every participant of the authors' merged file is found with the same nation, sex, age and PD answers.
    names = {v: k for k, v in NATIONS.items()}
    mine = Counter()
    for (part, pid), rs in by.items():
        if part != 'part2' or not rs[0]['age']:
            continue
        pd = {r['partner_type'][7:]: r for r in rs if r['stage'] == 'pd'}
        ex = {r['partner_type'][7:]: r for r in rs if r['stage'] == 'expectation'}
        mine[((names[rs[0]['participant_type'][7:]], rs[0]['gender'], int(rs[0]['age'])),
              *((int(pd[g]['response']), int(ex[g]['response'])) for g in ('female', 'male')))] += 1
    authors = authors_pd()
    agree = sum((mine & authors).values())
    assert agree == sum(authors.values()), (agree, sum(authors.values()))
    lengths, roles = [], Counter()
    for rec in records:
        rs, text = by[(rec['experiment'][-5:], rec['participant_id'])], rec['text']
        game = [r for r in rs if r['response_order'] != '']
        marked = re.findall(r'<<([^<>]+)>>', text)
        expected = []
        for r in game:
            expected += list((G.parts(r['response']) or {'': r['response']}).values())
            if r['stage'] == 'pd':   # the expected transfer from the same partner follows, marked as a guess
                (e,) = [x for x in rs if x['stage'] == 'expectation' and x['game'] == r['game']]
                expected.append(e['response'])
        assert marked == expected, rec['participant_id']
        assert sum(1 for m in rec['event_meta'] if m.get('guess')) == sum(1 for r in game if r['stage'] == 'pd')
        nation = next(k for k, v in NATIONS.items() if rs[0]['participant_type'] == f'type_1={v}')
        assert rec['metadata']['language'] == LANGUAGE[nation]
        for r in game:
            if r['stage'] != 'svo':
                # Rule 5: a paragraph printed earlier is not repeated, so each paragraph is somewhere in the text.
                assert all(p in text for p in r['question'].split('\n\n')), (rec['participant_id'], r['question_id'])
        if rec['experiment'].endswith('part2'):
            roles[rec['metadata'].get('treatment')] += 1
            for r in rs:
                if r['stage'] == 'expectation':
                    assert f"{r['question']} {G.your_answer(r, '<<' + r['response'] + '>>')}" in text
                if r['stage'] == 'third_party':
                    assert sum(int(v) for v in G.parts(r['response']).values()) == 50
            # PD decisions in the order shown; the expectation follows its decision.
            pds = [r for r in game if r['stage'] == 'pd']
            assert text.index(pds[0]['question']) < text.index(pds[1]['question'])
        for r in rs:
            if r['stage'] in ('comprehension', 'questionnaire', 'risk') and len(r['question']) > 40:
                assert r['question'] not in text, (rec['participant_id'], r['question_id'])
        assert rec['participant_id'] not in text and 'factor_' not in text and 'role_' not in text
        lengths.append(len(text.encode('utf-8')))
    assert max(lengths) + 1 < 32768
    return {'status': 'passed', 'records': len(records),
            'participants_part1': len({r['participant_id'] for r in rows1}),
            'participants_part2': len({r['participant_id'] for r in rows2}),
            'participants_both_parts': len({r['participant_id'] for r in rows1} & {r['participant_id'] for r in rows2}),
            'rows': len(rows1) + len(rows2),
            'rows_by_stage': dict(Counter(r['stage'] for r in rows1 + rows2)),
            'by_language': dict(Counter(r['metadata']['language'] for r in records)),
            'roles_part2': dict(roles),
            'authors_participants_matched': agree,
            'marked_spans': sum(r['metadata']['marked_responses'] for r in records),
            'token_upper_bound_max': max(lengths) + 1, 'archive_reproduces_byte_identical': True}


if __name__ == '__main__':
    rows1, rows2 = preprocess()
    records = generate()
    print(f'Verified source files; wrote {len(rows1) + len(rows2)} rows and {len(records)} records.')
    result = validate(rows1, rows2)
    result['jsonl_sha256'] = hashlib.sha256(
        zipfile.ZipFile(HERE / 'prompts.jsonl.zip').read('prompts.jsonl')).hexdigest()
    print(json.dumps(result, indent=2, ensure_ascii=False))
