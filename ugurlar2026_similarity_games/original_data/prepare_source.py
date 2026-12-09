"""Write similarity_trust_source.csv, take_similarity_source.csv and their *_question_labels.json from the raw
Qualtrics SPSS exports (exported 23 November 2026) that Pınar Uğurlar sent by e-mail on 8 December 2026. The raw
files hold Prolific IDs and free-text comments and are not committed.
Usage: python prepare_source.py <folder with the raw .sav files>
The reduction is described in scripts/deidentify_spss.py; the SHA-256 of each raw file is checked first. Also removed:
the Prolific participant, study and session IDs. Before removing them, source row 1 of the take study was checked:
its Prolific ID is the unfilled link placeholder, so it was not a Prolific participant (a test run). Kept although
text: the assigned `condition` and the ten listing answers (sim_list_1-5,
dis_list_1-5), which are the study's manipulation and are shown in the records; they were checked for names, e-mail
addresses, links and other identifying details (none found).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import deidentify_spss  # noqa: E402

PROLIFIC = ('PROLIFIC_PID', 'STUDY_ID', 'SESSION_ID')
LISTS = tuple(f'{kind}_list_{k}' for kind in ('sim', 'dis') for k in range(1, 6))
CONDITION = ('condition',)   # similarity or dissimilarity: a text column, kept
STUDIES = {
    'similarity_trust': ('PU_SimilarityTrust_20.11.2026_November 23, 2026_07.26.sav',
                         '8d449e89a6fd4bc4c6fffa43187c72f1cc7b5f122ce3b4275885024afb16fd19'),
    'take_similarity': ('PU_TakeSimilarity_20.11.2026_November 23, 2026_07.26.sav',
                        '7318e3253107dbb63280464770c1f8dc5320b50a54574de6d986cae6b696ef25'),
}

if __name__ == '__main__':
    raw = Path(sys.argv[1])
    for study in sys.argv[2:] or STUDIES:
        name, digest = STUDIES[study]
        assert deidentify_spss.sha256(raw / name) == digest, f'{name}: not the file the extract was made from'
        print(study, deidentify_spss.write(raw / name, HERE, study, PROLIFIC, LISTS + CONDITION))
