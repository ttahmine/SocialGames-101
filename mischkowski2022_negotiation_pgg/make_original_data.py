"""Write original_data/ from the authors' files. Run once by hand; standard library only:

    python mischkowski2022_negotiation_pgg/make_original_data.py <OSF sx5b2 folder> <unpacked T2 oTree project>

The OSF project sx5b2 (component ryq9k, "2cq6t_Data") holds the lab data (T2_total_raw.csv), the negotiation
proposals (chat_long.csv) and the authors' analysis sample (comcom_final_processed_data.csv). Dorothee Mischkowski
sent the German oTree project of the lab part by e-mail on 4 December 2026 ("ComCom_study 1_T2.otreezip").

De-identified here: the self-generated personal codes (month, mother's first name, place and day of birth) and
the oTree participant codes and labels are dropped; they are used only to flag the authors' analysis sample.
Session codes become S01, S02, ... Free-text answers (reasons for not negotiating, comments), time stamps of the
pages and the demo sessions are not copied. Of the oTree project, only the screens and page logic of the lab part
are copied (no consent forms, debriefing or lab id lists).

The online part (T1) is written by a second call:

    python mischkowski2022_negotiation_pgg/make_original_data.py --t1 <OSF sx5b2 folder>

It reads component zar3h ("Data": T1_rawdata.csv) and the T2 raw data of component ryq9k for matching the two parts
by the self-made personal code, and writes T1_online_data.csv: the main session (label T1_18102022_Final) only,
everyone who reached the debriefing. Dropped: personal codes, oTree codes, time stamps, comments, the HEXACO and
reciprocity items (questionnaires are not part of the records). lab_row is the person's row in T2_total_raw.csv when
the code matches exactly one person in each part. Dorothee Mischkowski sent screenshots of both parts on 7 December
2026 (ComCom_Study1_Screenshots T1.pdf / T2.pdf); they are copied to original_data/ unchanged.
"""
import csv
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / 'original_data'
GAMES = ('cc_game', 'ic_game')
DROP = ('filler_motives', 'time_end')
KEEP_ENDE = ('effort', 'attention', 'use_data', 'study_completed')
SCREENS = {'Beginn': ['Begruessung.html', 'Ueberleitung.html', 'Pgg_instructions.html', 'Pgg_scenario1.html',
                      'Pgg_scenario2.html', 'Pgg_scenario3.html', '__init__.py'],
           'cc_game': None, 'ic_game': None, 'Ende': ['Seriousness_check.html', '__init__.py']}


def read(path):
    with open(path, encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def write(path, fields, rows):
    with open(path, 'w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main(osf, otree):
    data = Path(osf) / 'ryq9k_CommonCommitment_Negotiation processes' / '2cq6t_Data'
    raw = read(data / 'T2_total_raw.csv')
    final = {r['participant.personal_code'] for r in read(data / 'comcom_final_processed_data.csv')}
    columns = [c for c in raw[0] if c.split('.')[0] in GAMES and not c.endswith(DROP)]
    columns += [f'Ende.1.player.{c}' for c in KEEP_ENDE]
    sessions, rows = {}, []
    for line, src in enumerate(raw, 1):
        if src['session.is_demo'] != '0' or not src['participant.treatment']:
            continue
        session = sessions.setdefault(src['session.code'], f'S{len(sessions) + 1:02d}')
        row = {'row': line, 'session': session, 'id_in_session': src['participant.id_in_session'],
               'treatment': src['participant.treatment'], 'last_page': src['participant._current_page_name'],
               'in_authors_sample': int(src['participant.personal_code'] in final)}
        row.update({c: src[c] for c in columns})
        rows.append(row)
    write(OUT / 'T2_lab_data.csv', list(rows[0]), rows)
    kept = {(src['session.code'], r['treatment']) for src, r in zip([raw[r['row'] - 1] for r in rows], rows)}
    chat = []
    for line, src in enumerate(read(data / 'chat_long.csv'), 1):
        if (src['session.code'], src['treatment']) in kept:
            chat.append({'line': line, 'session': sessions[src['session.code']], 'treatment': src['treatment'],
                         'group': src['group.id_in_subsession'], 'id_in_group': src['player.id_in_group'],
                         'time': src['time'], 'proposal': src['message']})
    write(OUT / 'proposals.csv', list(chat[0]), chat)
    for app, names in SCREENS.items():
        target = OUT / 'otree_T2' / app
        target.mkdir(parents=True, exist_ok=True)
        for path in sorted((Path(otree) / app).iterdir()):
            if path.is_file() and (names is None and path.suffix in ('.html', '.py') or names and path.name in names):
                shutil.copyfile(path, target / path.name)


T1_MAIN_SESSION = 'T1_18102022_Final'
T1_ITEMS = (['contribution'] + [f'cond_coop_{k}' for k in range(0, 401, 20)]
            + [f'compr_check_{t}_{q}' for t in ('1st', '2nd', '3rd') for q in (1, 2)] + ['compr_check_pass']
            + [f'svo_choice_{k}' for k in range(1, 16)] + ['svo_tot_ego', 'svo_tot_alter'])


def code(value):
    return value.strip().upper()


def main_t1(osf):
    import ast
    from collections import Counter
    raw = read(Path(osf) / 'zar3h_Data' / 'T1_rawdata.csv')
    t2 = read(Path(osf) / 'ryq9k_CommonCommitment_Negotiation processes' / '2cq6t_Data' / 'T2_total_raw.csv')
    lab = [(line, code(src['participant.personal_code'])) for line, src in enumerate(t2, 1)
           if src['session.is_demo'] == '0' and src['participant.treatment']]
    kept = [(line, src) for line, src in enumerate(raw, 1)
            if src['session.label'] == T1_MAIN_SESSION and src['session.is_demo'] == '0'
            and src['participant._current_page_name'] in ('Debriefing', 'Finish')]
    online_codes = Counter(code(src['participant.personal_code']) for _, src in kept)
    lab_codes = Counter(c for _, c in lab)
    lab_row = {c: line for line, c in lab if lab_codes[c] == 1}
    rows = []
    for line, src in kept:
        rounds = ast.literal_eval(src['participant.task_rounds'])
        c = code(src['participant.personal_code'])
        row = {'row': line, 'lab_row': lab_row.get(c, '') if online_codes[c] == 1 else '',
               'task_order': ','.join(sorted(rounds, key=rounds.get))}
        for item in T1_ITEMS:
            task = 'svo' if item.startswith('svo') else 'sm'
            row[item] = src[f'komplett.{rounds[task]}.player.{item}']
        for item in ('effort', 'attention', 'use_data', 'Auszahlung'):
            row[item] = src[f'ende.1.player.{item}']
        rows.append(row)
    write(OUT / 'T1_online_data.csv', list(rows[0]), rows)


if __name__ == '__main__':
    if sys.argv[1] == '--t1':
        main_t1(sys.argv[2])
    else:
        main(sys.argv[1], sys.argv[2])
