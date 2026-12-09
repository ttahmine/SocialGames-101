"""Shared reduction of a raw Qualtrics SPSS export (.sav) to a de-identified extract, for studies whose raw files
were shared privately and are not committed. Used by each folder's original_data/prepare_source.py. Needs pyreadstat.

What is removed (every row is kept):
- respondent identifiers and contact fields: IPAddress, ResponseId, Recipient*, ExternalReference, and the old
  Qualtrics V1-V6 (ResponseID, ResponseSet, Name, ExternalDataReference, Email, IPAddress);
- location: LocationLatitude, LocationLongitude, LocationAccuracy;
- clock times: StartDate, EndDate, RecordedDate (old exports: V8, V9). Old exports get duration_in_seconds = V9 - V8;
- free text: every string column whose answers are not all numbers, single characters or the Qualtrics click states
  On/Off (comments, descriptions of imagined people, name initials), and any column a study lists in `extra_drop`.
  A study can keep free-text columns that are part of its design (`keep_text`, e.g. a listing task shown before the
  decision); it must check those answers itself.

Kept answers are written as their SPSS value labels; unlabelled numbers as written (integers without a decimal
point). source_row is the row number in the SPSS file, counting from 1.
"""
import csv
import hashlib
import json
import math
import re

IDENTIFIERS = {'IPAddress', 'ResponseId', 'RecipientLastName', 'RecipientFirstName', 'RecipientEmail',
               'ExternalReference', 'LocationLatitude', 'LocationLongitude', 'LocationAccuracy',
               'StartDate', 'EndDate', 'RecordedDate', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V8', 'V9'}
KEEP_STRINGS = {'DistributionChannel', 'UserLanguage'}
NUMBER = re.compile(r'^\s*-?\$?(\d+([.,]\d*)?|[.,]\d+)\s*(\$|dollars?)?\s*$', re.I)
CLICK = {'On', 'Off'}


def _blank(v):
    return v is None or (isinstance(v, float) and math.isnan(v)) or (isinstance(v, str) and not v.strip())


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reduce(sav_path, extra_drop=(), keep_text=()):
    """Return (fields, rows, labels, removed) for the de-identified extract of one .sav file."""
    import pyreadstat
    frame, meta = pyreadstat.read_sav(str(sav_path))
    columns = list(meta.column_names)
    removed = {}
    for c in columns:
        label = (meta.column_names_to_labels.get(c) or '').strip()
        if c in IDENTIFIERS or c in extra_drop:
            removed[c] = label
        elif meta.readstat_variable_types.get(c) == 'string' and c not in KEEP_STRINGS and c not in keep_text:
            answers = [v for v in frame[c] if not _blank(v)]
            if not all(NUMBER.match(v) or v.strip() in CLICK or len(v.strip()) == 1 for v in answers):
                removed[c] = label
    kept = [c for c in columns if c not in removed]
    old_export = 'V8' in columns and 'V9' in columns

    def value(column, v):
        if _blank(v):
            return ''
        if isinstance(v, str):
            return v.strip()
        labels = meta.variable_value_labels.get(column, {})
        if v in labels:
            return labels[v]
        return str(int(v)) if float(v).is_integer() else str(float(v))

    fields = ['source_row'] + (['duration_in_seconds'] if old_export else []) + kept
    rows = []
    for i, (_, r) in enumerate(frame.iterrows(), 1):
        row = {'source_row': str(i), **{c: value(c, r[c]) for c in kept}}
        if old_export:
            start, end = r['V8'], r['V9']
            row['duration_in_seconds'] = '' if _blank(start) or _blank(end) else str(int((end - start).total_seconds()))
        rows.append(row)
    labels = {c: {'label': meta.column_names_to_labels.get(c) or '',
                  **({'values': {str(int(k)) if float(k).is_integer() else str(k): v
                                 for k, v in meta.variable_value_labels[c].items()}}
                     if c in meta.variable_value_labels else {})}
              for c in kept}
    return fields, rows, labels, removed


def write(sav_path, out_dir, name, extra_drop=(), keep_text=()):
    fields, rows, labels, removed = reduce(sav_path, extra_drop, keep_text)
    with (out_dir / f'{name}_source.csv').open('w', encoding='utf-8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    (out_dir / f'{name}_question_labels.json').write_text(
        json.dumps(labels, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    return {'rows': len(rows), 'kept': len(fields), 'removed': removed, 'raw_sha256': sha256(sav_path)}
