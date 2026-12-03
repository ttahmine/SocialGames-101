"""Reduce the Experiment 2 merged raw file (OSF 3qp7t, Race4Power_Datensatz.csv) to the game columns.

The original also holds the online questionnaire (personality scales, lotteries, digit ratios, job). Those are not
used here; age and gender come from the authors' clean file. Run once on the OSF download:
    python reduce_raw.py <path to Race4Power_Datensatz.csv>
"""
import csv
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / 'original_data' / 'exp2' / 'raw' / 'Race4Power_Datensatz_game.csv'
ORIGINAL_SHA256 = 'cb2614be9bb1b0f11cb9a78541067cd0e330c0566fcdfd4538d514fcc677aa50'   # Race4Power_Datensatz.csv as downloaded
KEEP = re.compile(r'^(Session|Condition|group|role|VPN|(contribution|position|rolle|StrongP|totalWin|'
                  r'totalPunishReceived|punishToB[1-4])\[\d+\])$')


def reduce(path):
    data = Path(path).read_bytes()
    rows = list(csv.reader(data.decode('latin-1').splitlines()))
    keep = [i for i, name in enumerate(rows[0]) if KEEP.match(name)]
    with OUT.open('w', newline='', encoding='utf-8') as f:
        csv.writer(f, lineterminator='\n').writerows([[row[i] for i in keep] for row in rows])
    return hashlib.sha256(data).hexdigest()


if __name__ == '__main__':
    print(reduce(sys.argv[1]))
