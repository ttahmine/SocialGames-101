"""Write <study>_source.csv and <study>_question_labels.json from the authors' SPSS files
(<study>_de-identified.sav, OSF duvrc: Data/Study 1, Study 2a, Study 4 and Study 2b/Punisher data). Needs pyreadstat. preprocess_data.py
reruns this conversion as a check when pyreadstat is installed. Usage: python convert_spss.py [study1|study2a|study4|study2b_punisher]

Answers are written as their SPSS value labels (as in the Qualtrics exports of Studies 2b and 3: "30 pennies",
"Strong trust"); unlabelled numbers as written (integers without a decimal point); cond as its code (1 trust, -1 distrust, 0 control).
source_row is the row number in the SPSS file, counting from 1.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDIES = ('study1', 'study2a', 'study4', 'study2b_punisher')
RAW_CODES = ('cond',)


def convert(study='study1'):
    import pyreadstat
    frame, meta = pyreadstat.read_sav(str(HERE / f'{study}_de-identified.sav'))

    def value(column, v):
        if v is None or (isinstance(v, float) and math.isnan(v)):
            return ''
        labels = {} if column in RAW_CODES else meta.variable_value_labels.get(column, {})
        if v in labels:
            return labels[v]
        return str(int(v)) if float(v).is_integer() else str(float(v))

    fields = ['source_row'] + list(meta.column_names)
    rows = [{'source_row': str(i), **{c: value(c, r[c]) for c in meta.column_names}}
            for i, (_, r) in enumerate(frame.iterrows(), 1)]
    labels = {c: meta.column_names_to_labels[c] for c in meta.column_names if meta.column_names_to_labels.get(c)}
    return fields, rows, labels


def write(study):
    fields, rows, labels = convert(study)
    with (HERE / f'{study}_source.csv').open('w', encoding='utf-8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n'); w.writeheader(); w.writerows(rows)
    (HERE / f'{study}_question_labels.json').write_text(json.dumps(labels, indent=1, ensure_ascii=False) + '\n',
                                                      encoding='utf-8')


if __name__ == '__main__':
    import sys
    for name in sys.argv[1:] or STUDIES:
        assert name in STUDIES, name
        write(name)
