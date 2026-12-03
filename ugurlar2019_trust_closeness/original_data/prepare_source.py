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
    'acp_dfg_1': ('ACP_DFG_1_6.3.2019_March+8,+2019_02.09.sav',
        '749ce35d225dfca0b572fe0d33f6ec3ff8174b081eb262a80c7908f9cb37820f', ()),
    'acp_dfg_2': ('ACP_DFG_2_22.04.2019_April+23,+2019_08.16.sav',
        'b45dd5dd2912c285b8af025092e74bf9521a6f2ffea8fce634987ff4ce572d42', ()),
    'acp_dfg_5': ('ACP_DFG_5_11142019_November+18,+2019_02.44.sav',
        '00ab698f4fab7e3b77e16996b40dcfeabff87549db91d4c14af3166d1171fdfc', ()),
    'acp_dfg_7': ('ACP_DFG_7_031219_December+5,+2019_05.45 (1).sav',
        'c7b9fd4de8441eeaacb9f6b3ee83110b0ad55249ed6cdd70e0aba43df1577b21', ()),
    'acp_dfg_12': ('ACP_DFG_12_020320_March+3,+2020_02.21.sav',
        'fcb8182ee4c93d6bb2e0be7870f6dead35bb62cd6e8c536a56855ca70d6ed388', ()),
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
