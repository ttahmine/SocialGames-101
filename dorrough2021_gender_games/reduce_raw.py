"""One-off: turn the two raw Unipark exports from OSF (52euz: Data_T1.csv, Data_T2.csv) into the shared copies in
original_data/raw_reduced/. Run once by the maintainer on the original downloads; preprocess_data.py starts from the
reduced copies and checks their SHA-256.

- The panel ID (p_0001) links the two parts. It is replaced by link_id, a number given to each distinct panel ID in
  order of first appearance (part 1 file order, then part 2). The mapping is not kept.
- Removed: identifying or free-text columns (the self-made participant codes, browser and device data, IP-derived
  location, session ids, time stamps, and the free-text occupation, feedback and workplace answers).

Usage: python3 reduce_raw.py <folder with Data_T1.csv and Data_T2.csv>
"""
import csv
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'original_data' / 'raw_reduced'
REMOVE = {'external_lfdn', 'p_0001', 'dupl1_code', 'subject_code', 'browser', 'referer', 'device_type',
          'participant_browser', 'participant_browser_version', 'participant_os', 'participant_device',
          'participant_brand', 'participant_model', 'participant_isbot', 'participant_continent',
          'participant_country', 'participant_region', 'participant_city', 'participant_latitude',
          'participant_longitude', 'session_id', 'ats', 'datetime', 'date_of_last_access', 'date_of_first_mail',
          'occupation', 'feedback', 'kind_of_office'}


def main(source):
    links = {}
    OUT.mkdir(parents=True, exist_ok=True)
    for part in ('T1', 'T2'):
        path = Path(source) / f'Data_{part}.csv'
        print(path.name, hashlib.sha256(path.read_bytes()).hexdigest())
        with path.open(encoding='utf-8-sig', newline='') as stream:
            rows = list(csv.DictReader(stream, delimiter=';'))
        fields = ['link_id'] + [f for f in rows[0] if f not in REMOVE]
        with (OUT / f'Data_{part}.csv').open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fields, delimiter=';', lineterminator='\n', extrasaction='ignore')
            writer.writeheader()
            for row in rows:
                row['link_id'] = links.setdefault(row['p_0001'], len(links) + 1)
                writer.writerow(row)


if __name__ == '__main__':
    main(sys.argv[1])
