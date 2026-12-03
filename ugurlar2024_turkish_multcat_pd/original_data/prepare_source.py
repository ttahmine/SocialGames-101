"""Write cseb3_turkish_source.csv and cseb3_turkish_question_labels.json from the raw Qualtrics SPSS export that
Pınar Uğurlar shared in Google Drive (folder "Data_AI_Tahmineh/Bernie/Replication in Turkish - Minimal GP- Two social
categories"). The raw file holds IP addresses and free text and is not committed.
Usage: python prepare_source.py <folder with the raw .sav file>
The reduction is described in scripts/deidentify_spss.py; the SHA-256 of the raw file is checked first. The numeric
column `id` (a code per participant, meaning not documented) is removed as well.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import deidentify_spss  # noqa: E402

STUDIES = {'cseb3_turkish': ('CSEB_3_280920 - Turkish_June 26, 2024_09.41.sav',
        '70d59eed7f2b9ed5a267950efd564f6600a11bf673e579126b99a663ade976cd', ('id',))}

if __name__ == '__main__':
    raw = Path(sys.argv[1])
    for study in sys.argv[2:] or STUDIES:
        name, digest, extra = STUDIES[study]
        if digest:
            assert deidentify_spss.sha256(raw / name) == digest, f'{name}: not the file the extract was made from'
        print(study, deidentify_spss.write(raw / name, HERE, study, extra))
