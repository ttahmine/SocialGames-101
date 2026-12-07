"""Write original_data/display_order.csv from the file Simon Columbus sent on 4 December 2026 (the authors' clean
merged data with Qualtrics' display-order columns). Standard library only. Run once by hand:

    python columbus2021_parochial_reciprocity/make_display_order.py "<path to Simon's Data Clean.csv>"

The recoded Prolific ids in that file are numbered differently from the OSF copy, so each row of
original_data/Data Clean.csv is found in it by the part-2 answers and part-1 SVO answers, comprehension checks,
progress and durations (44 columns), which match exactly one row for every OSF row. Only the five display-order
columns are kept; the time stamps and response ids in the sent file are not copied.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = ['FL_9_DO', 'SVO_DEM_DO', 'SVO_REP_DO', 'BELIEFS_DO', 'IPD-MD_DO']
PERSONALITY = ('H', 'A_', 'D_', 'E_', 'X_', 'C_', 'O_', 'Pers', 'PERS', 'MAC')


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def main(sent):
    osf, new = read(HERE / 'original_data' / 'Data Clean.csv'), read(sent)
    columns = [c for c in osf[0] if c in new[0] and c != 'PROLIFIC_PID' and not c.startswith(PERSONALITY)]
    assert len(columns) == 44, len(columns)
    index = {}
    for row in new:
        index.setdefault(tuple(row[c] for c in columns), []).append(row)
    with (HERE / 'original_data' / 'display_order.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['row'] + ORDER)
        for line, row in enumerate(osf, 1):
            found = index[tuple(row[c] for c in columns)]
            assert len(found) == 1, line
            writer.writerow([line] + [found[0][c] for c in ORDER])


if __name__ == '__main__':
    main(sys.argv[1])
