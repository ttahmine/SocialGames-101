"""Write <study>_source.csv and <study>_question_labels.json from the raw Qualtrics SPSS exports that Pınar Uğurlar
shared in Google Drive (folder "Data_AI_Tahmineh/ACP_DFG Studies"). The raw files hold IP addresses and free text and are
not committed. Usage: python prepare_source.py <folder with the raw .sav files> [study ...]
The reduction is described in scripts/deidentify_spss.py; the SHA-256 of each raw file is checked first.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import deidentify_spss  # noqa: E402

# study: (raw file name in Drive, SHA-256 of the raw file, extra columns to remove)
STUDIES = {
    'acp_dfg_16': ('ACP_DFG_16_180620_June+29,+2020_06.15.sav',
        '21b4073801d10beacf81f73b8df42e81c649bd4c7859cdacf320fc417d44f606', ()),
}

if __name__ == '__main__':
    raw = Path(sys.argv[1])
    for study in sys.argv[2:] or STUDIES:
        name, digest, extra = STUDIES[study]
        if digest:
            assert deidentify_spss.sha256(raw / name) == digest, f'{name}: not the file the extract was made from'
        print(study, deidentify_spss.write(raw / name, HERE, study, extra))
