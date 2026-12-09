"""Write original_data/display_order_study1.csv and display_order_study3.csv from the two raw Qualtrics exports
that Jasper Siol sent through Constanze Degenring on 8 December 2026 (Study1_raw_qualtrics.csv and
Study3_aliens_raw.csv). Standard library only. Run once by hand:

    python clemens2026_dictator_war/make_display_order.py "<Study1_raw_qualtrics.csv>" "<Study3_aliens_raw.csv>"

The exports are semicolon-separated, with an empty line after every line, two label lines under the header and
no participant number. Each OSF participant is found in them by their answers:
- Study 1: country, gender, age, own position and the six transfers; four pairs of people share these, and are
  told apart by their identity ratings. Every one of the 335 OSF participants matches exactly one export row.
- Study 3: age, political orientation, own nation, the two ratings of the attacking nation's actions and the four
  transfers. Every one of the 421 OSF participants matches exactly one export row.
Only the display-order columns (and, for Study 3, the condition fields and check answers that say which screens
were shown) are kept; time stamps and the other columns of the exports are not copied.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'original_data'


def raw(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        lines = [line for line in csv.reader(stream, delimiter=';') if line]
    header = lines[0]
    return [dict(zip(header, line)) for line in lines[3:] if not line[0].startswith('{')]


def osf(name):
    with (ORIGINAL / name).open(encoding='utf-8', newline='') as stream:
        source = list(csv.DictReader(stream))
    people = {}
    for row in source:
        person = people.setdefault(int(row['participant']), {'row': row, 'transfer': {}})
        person['transfer'][int(row['group'])] = row['transfer']
    return people


def number(label):
    """'1 - left' -> '1': some scale answers are exported with their label."""
    return label.split(' ')[0]


STUDY1_GAMES = ['Pro_Russian_1', 'Contra_Russian_1', 'Pro_German _1', 'Contra_German _1', 'Pro_Serbian_1',
                'Contra_Serbian_1']                       # = OSF groups 1-6
STUDY1_TIES = {'centra_Ger': 'identity_Centrality_1', 'centra_Ser': 'identity_Centrality_2',
               'centra_Eur': 'identity_Centrality_3', 'ident_Eur': 'Identity_Strength_3'}


def study1(path):
    rows = [r for r in raw(path) if r['DictatorGame_DO']]
    index = {}
    for r in rows:
        key = (r['Nationality'], r['Gender'], r['Age'], r['Opinion']) + tuple(r[c] for c in STUDY1_GAMES)
        index.setdefault(key, []).append(r)
    out = []
    for number_, person in sorted(osf('Prosociality_Study_1.csv').items()):
        o = person['row']
        key = (o['German'], o['gender'], o['age'], o['ownposition']) + tuple(person['transfer'][g] for g in range(1, 7))
        found = index[key]
        if len(found) > 1:
            found = [r for r in found
                     if all((r[c] or 'NA') == o[k] for k, c in STUDY1_TIES.items())]
        assert len(found) == 1, number_
        r = found[0]
        out.append({'participant': number_, 'DictatorGame_DO': r['DictatorGame_DO'], 'FL_13_DO': r['FL_13_DO'],
                    'UserLanguage': r['UserLanguage']})
    return out


STUDY3_GAMES = ['Pro_brown_1', 'Contra_brown_1', 'Pro_purple_1', 'Contra_purple_1']   # = OSF groups 1-4
STUDY3_KEEP = ['FL_90_DO', 'group_rep_nation', 'group_rep_nation_DO', 'group_rep_opinion', 'group_rep_opinion_DO',
               'own_nation', 'attacking_nation', 'attacked_nation', 'own_opinion']


def study3(path):
    index = {}
    for r in raw(path):
        key = (r['age'], number(r['pol_orient']), '1' if r['own_nation'] == 'Brown' else '0',
               number(r['mc_justified']), number(r['care'])) + tuple(r[c] for c in STUDY3_GAMES)
        index.setdefault(key, []).append(r)
    out = []
    for number_, person in sorted(osf('Prosociality_Study_3.csv').items()):
        o = person['row']
        key = (o['age'], o['pol_orient'], o['nation'], o['mc_justified'], o['care']) + tuple(
            person['transfer'][g] for g in range(1, 5))
        found = index[key]
        assert len(found) == 1, number_
        r = found[0]
        # The condition fields must agree with the OSF codes.
        assert o['justified'] == str(int(r['own_opinion'] == 'justified')), number_
        assert o['cond_attacking_nation'] == str(int(r['attacking_nation'] == 'Green')), number_
        out.append({'participant': number_, **{c: r[c] for c in STUDY3_KEEP}})
    return out


def write(name, rows):
    with (ORIGINAL / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main(first, third):
    one, three = study1(first), study3(third)
    assert len(one) == 335 and len(three) == 421
    write('display_order_study1.csv', one)
    write('display_order_study3.csv', three)
    print(f'Study 1: {len(one)} participants; Study 3: {len(three)} participants.')


if __name__ == '__main__':
    main(*sys.argv[1:3])
