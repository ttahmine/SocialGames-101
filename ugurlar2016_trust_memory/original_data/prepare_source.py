"""Write <study>_source.csv and <study>_question_labels.json from the raw Qualtrics SPSS exports that Pınar Uğurlar
shared in Google Drive (folder "Data_AI_Tahmineh" and its subfolders PA_Trust_TO6_26092018, SelfRecall_25092018 and
PU_ACP_TrustStudy8_20_12). The raw files hold IP addresses and free text and are not committed.
Usage: python prepare_source.py <folder with the raw .sav files> [study ...]
The reduction is described in scripts/deidentify_spss.py; the SHA-256 of each raw file is checked first.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import deidentify_spss  # noqa: E402

# study: (raw file name in Drive, SHA-256 of the raw file, extra columns to remove)
STUDIES = {
    'trust_project_2_2': ('PU_TrustProject2_2_270917.sav',
        'e9b37db4e77346d8a4283b2385068a44b98e6e028c4ef714ff0d33158c652cb5', ()),
    'trust_project_2_3': ('TrustProject2_3_21.02.2018_February 23, 2018_15.03_CORRECTED.sav',
        'e54942547ff899e7789cc9ea216c706afd36f5c7cda8bf72309910b087b21841', ()),
    'self_recall': ('Self%26Recall_25092018_September+28%2C+2018_02.05.sav',
        'a7e4127fab6788080b43669cb40a5aa182c4199e2824cfd755b23cf5712f07fa', ()),
    'trust_to6': ('PA_TRUST_TO6_26092018_September+28%2C+2018_02.14.sav',
        'fb828cc1de58e545a2377aa006eeff11efcb58b7a565c123970828acb96892c5', ()),
    'dw_1': ('PU_DW_1_090720_July+9,+2020_11.05.sav',
        'ca4795af8ab5edb53d62c3e6ed3dbf84d8bdff9512734fae0b5e706737ea434d', ()),
}

if __name__ == '__main__':
    raw = Path(sys.argv[1])
    for study in sys.argv[2:] or STUDIES:
        name, digest, extra = STUDIES[study]
        if digest:
            assert deidentify_spss.sha256(raw / name) == digest, f'{name}: not the file the extract was made from'
        print(study, deidentify_spss.write(raw / name, HERE, study, extra))
