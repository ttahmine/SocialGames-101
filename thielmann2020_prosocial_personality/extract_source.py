"""Write original_data/ppp_t6_source.csv, the de-identified wave-6 extract, from the full PPP file the data owner
shared (one row per person, 4,585 rows x 968 columns, waves T1-T6 as column suffixes). Not part of the repository:

    python thielmann2020_prosocial_personality/extract_source.py <path to the full PPP csv>

Two extracts, with only the columns the conversion uses: ppp_t6_source.csv, the people who took part in wave 6
(`game` recorded), and ppp_t5_svo_source.csv, the people the authors kept in wave 5 (include_t5 = 1) with their
SVO Slider answers.
The panel pseudonym (`pseudo`) is left out; `source_row` is the person's 1-based data row in the full file.
Personality scales and the other waves are not copied. Standard library only.
"""
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'original_data' / 'ppp_t6_source.csv'
OUT_T5 = HERE / 'original_data' / 'ppp_t5_svo_source.csv'
COLUMNS_T5 = ['include_t5', 'sex_t5', 'age_t5', 'education'] + [f'svo{k}' for k in range(1, 7)] + \
    [f'svo{k}_{who}' for k in range(1, 7) for who in ('me', 'other')]
COLUMNS = ['include_t6', 'sex_t6', 'age_t6', 'education', 'game',
           'pgg_contrib', 'pgg_compr', 'pgg_compr_n',
           'tg1_trust', 'tg1_compr', 'tg1_compr_n',
           'tg2_ret_0.50', 'tg2_ret_1.00', 'tg2_ret_1.50', 'tg2_ret_2.00', 'tg2_ret_2.50', 'tg2_ret_3.00',
           'tg2_compr', 'tg2_compr_n',
           'sg1_give', 'sg1_compr', 'sg1_compr_n',
           'sg2_mao', 'sg2_compr', 'sg2_compr_n',
           'vd_volu', 'vd_compr', 'vd_compr_n',
           'comprehension_game', 'mindgame', 'mindgame_number']


def extract(full):
    with Path(full).open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 4585 and 'pseudo' in rows[0], 'not the full PPP file'
    counts = []
    for out, columns, keep in ((OUT, COLUMNS, lambda r: r['game'] != 'NA'),
                               (OUT_T5, COLUMNS_T5, lambda r: r['include_t5'] == '1')):
        kept = [dict(source_row=str(i), **{c: r[c] for c in columns}) for i, r in enumerate(rows, 1) if keep(r)]
        with out.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=['source_row'] + columns, lineterminator='\n')
            writer.writeheader()
            writer.writerows(kept)
        counts.append(len(kept))
    return counts


if __name__ == '__main__':
    print(extract(sys.argv[1]), 'rows written to', OUT, OUT_T5)
