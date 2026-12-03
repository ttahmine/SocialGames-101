"""Write CODEBOOK.csv for a study folder whose data are still at the source-extract stage (no processed_data yet).
One row per column of each original_data/<study>_source.csv: the study, the column, a role, the question label and
the answer labels, taken from original_data/<study>_question_labels.json.

The role is assigned from the column's question label (rules below) and is a guide for the later conversion, not a
verified coding: game_decision, practice_example, comprehension, recall, expectation, perceived_trust,
manipulation_check, allocation_task, word_task, condition, consent, background, timing, session, computed (a variable the authors
added, with no question label) or questionnaire.
Usage: python scripts/source_codebook.py <study folder> [column=role ...]
"""
import csv
import json
import re
import sys
from pathlib import Path

SESSION = {'source_row', 'Status', 'Progress', 'Duration__in_seconds_', 'duration_in_seconds', 'Finished',
           'DistributionChannel', 'UserLanguage', 'V7', 'V10'}
BACKGROUND = {'Device', 'Navigate', 'Edu', 'Education', 'Gender', 'gender', 'Age', 'age', 'Native'}
CONDITIONS = {'exp', 'game', 'close', 'close.0', 'closeness', 'trust', 'order', 'group', 'cond'}
RULES = [  # (role, pattern on the label), first match wins
    ('timing', r'^Timing'),
    ('word_task', r'^Q\d+ - (Yes|No) \d+: '),
    ('consent', r'CONSENT TO PARTICIPATE|Çalışma(nın amacı| Hakkında)'),
    ('practice_example', r'^Please fill out, if you are Participant'),
    ('recall', r'I have sent'),
    ('game_decision', r'Among \d+ .*(send|\[QID)|I will send back|in return, I will complete|How much would you send'
                      r'|I would send|kaç lira göndermek|SVO_|randomly paired with another person|Region #'),
    ('perceived_trust', r'trusts me'),
    ('expectation', r'will send to you in reality|would send me|aktarmasını beklersiniz|aktarmalarını beklersiniz'),
    ('comprehension', r'anla(yıp|dığınızı)'),
    ('allocation_task', r'^\s*Option [A-F]\b|RULE|Which option is correct|minimum amount for "Me"|Which option does'),
    ('manipulation_check', r'feel close|are you close|close to'),
]


def role(column, label):
    if column in SESSION:
        return 'session'
    if column in BACKGROUND:
        return 'background'
    if column in CONDITIONS:
        return 'condition'
    if column.startswith('distant_SVO_intro'):  # the worked example before the SVO items (ACP_DFG_5 survey)
        return 'practice_example'
    if column.startswith('SVO_'):
        return 'game_decision'
    if not label or label == column:
        return 'computed'
    for name, pattern in RULES:
        if re.search(pattern, label):
            return name
    return 'questionnaire'


def build(folder, overrides=None):
    overrides = overrides or {}
    rows = []
    for labels_path in sorted((folder / 'original_data').glob('*_question_labels.json')):
        study = labels_path.name[:-len('_question_labels.json')]
        labels = json.loads(labels_path.read_text(encoding='utf-8'))
        with (folder / 'original_data' / f'{study}_source.csv').open(encoding='utf-8') as stream:
            columns = next(csv.reader(stream))
        for column in columns:
            entry = labels.get(column, {'label': ''})
            label = ' '.join(entry['label'].split())
            values = '; '.join(f'{k}={" ".join(v.split())}' for k, v in entry.get('values', {}).items())
            rows.append({'study': study, 'column': column,
                         'role': overrides.get(f'{study}:{column}') or role(column, label),
                         'question': label, 'answer_labels': values})
    with (folder / 'CODEBOOK.csv').open('w', encoding='utf-8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=['study', 'column', 'role', 'question', 'answer_labels'],
                           lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return rows


if __name__ == '__main__':
    target = Path(sys.argv[1])
    extra = dict(arg.split('=', 1) for arg in sys.argv[2:])
    built = build(target, extra)
    counts = {}
    for r in built:
        counts.setdefault(r['study'], {}).setdefault(r['role'], 0)
        counts[r['study']][r['role']] += 1
    for study, c in counts.items():
        print(study, dict(sorted(c.items())))
