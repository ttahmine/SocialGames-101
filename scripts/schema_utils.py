"""Shared serialization conventions; no participant-facing wording is changed here."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def standard_fields(fields):
    with (ROOT / 'CODEBOOK.csv').open(encoding='utf-8', newline='') as stream:
        shared = [r['Field'] for r in csv.DictReader(stream)]
    if len(fields) != len(set(fields)) or set(fields) - set(shared):
        raise ValueError('Duplicate or nonstandard output fields')
    return [field for field in shared if field in fields]


def numbered(values, kind='type'):
    """'type_1=a; type_2=b; ...': every multi-valued field numbers its labels from 1 (see README.md, "How to contribute")."""
    return '; '.join(f'{kind}_{i}={value}' for i, value in enumerate(values, 1))


def type_value(label):
    """Lossless encoding of the included studies' source category labels as numbered dimensions.
    Minimal groups: type_1 colour, type_2 texture (Dorrough only), last type shape.
    Profiles: type_1 ethnicity or religion, type_2 politics. Each study codebook names the dimensions."""
    if not label:
        return ''
    if ' and ' in label:
        identity, politics = label.split(' and ')
        if identity not in ('black', 'white', 'Christian', 'atheist') or politics not in ('liberal', 'conservative'):
            raise ValueError(f'Unknown source category: {label}')
        return numbered([identity, politics])
    parts = label.split()
    if parts[0] not in ('Green', 'Blue') or parts[-1] not in ('Triangles', 'Squares'):
        raise ValueError(f'Unknown source category: {label}')
    if len(parts) == 3 and parts[1] not in ('Dot', 'Line') or len(parts) not in (2, 3):
        raise ValueError(f'Unknown source category: {label}')
    return numbered(parts[:-1] + [parts[-1][:-1]])


def type_label(value):
    """Recover the original label for verbatim prompts and category-keyed questionnaire fields."""
    if not value:
        return ''
    pairs = dict(part.split('=', 1) for part in value.split('; '))
    values = [pairs[f'type_{i}'] for i in range(1, len(pairs) + 1)]
    if values[0] in ('Green', 'Blue'):
        label = ' '.join(values[:-1] + [values[-1] + 's'])
    else:
        label = ' and '.join(values)
    if type_value(label) != value:
        raise ValueError(f'Noncanonical category: {value}')
    return label
